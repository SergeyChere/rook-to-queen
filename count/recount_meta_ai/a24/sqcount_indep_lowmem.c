// Independent recomputation of A099152 (semi-queens) terms.
// Method: split diagonals into upper (d>=1), main (d=0), lower (d<=-1).
// F(R,C) = number of placements on upper diagonals occupying exactly rows R, cols C.
// a(n) = sum_{R,C} F(R,C) * [ F(Cbar,Rbar) + sum_{r not in R,C} F(Cbar\{r}, Rbar\{r}) ]
// F computed by DP over diagonals d=n-1..1, states aggregated in buckets (j,s),
// j=|R|=|C|, s=sum(C)-sum(R). Buckets stored on disk, sorted by key=R|(C<<n).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <sys/stat.h>
#include <dirent.h>
#include <unistd.h>
#include <errno.h>
#include <time.h>
#include <omp.h>

typedef struct { uint64_t key; uint64_t cnt; } Rec;

static int N;
static uint32_t MASKN;
static char BASE[512];

static double now_s(){ struct timespec ts; clock_gettime(CLOCK_MONOTONIC,&ts); return ts.tv_sec+ts.tv_nsec*1e-9; }
static void die(const char*m){ fprintf(stderr,"ERROR: %s (errno=%d %s)\n",m,errno,strerror(errno)); exit(1); }
// checked write: any short write / flush / close failure is fatal,
// so a full disk can never silently corrupt the count.
static void xwrite(FILE*f,const void*buf,size_t nrec){
  if(nrec&&fwrite(buf,sizeof(Rec),nrec,f)!=nrec) die("fwrite failed (disk full?)");
}
static void xclose_sync(FILE*f){
  if(fflush(f)!=0) die("fflush failed (disk full?)");
  if(fsync(fileno(f))!=0) die("fsync failed");
  if(fclose(f)!=0) die("fclose failed (disk full?)");
}
static void xclose(FILE*f){
  if(fflush(f)!=0) die("fflush failed (disk full?)");
  if(fclose(f)!=0) die("fclose failed (disk full?)");
}
static void* xmalloc(size_t sz){ void*p=malloc(sz?sz:16); if(!p) die("malloc"); return p; }

// ---------- feasibility pruning ----------
// After processing diagonals > d_remain (remaining upper diagonals are 1..d_remain),
// a state with j figures and shift sum s can still be completed iff exists final
// upper count j' and lower count m in {n-j', n-j'-1} such that achievable final
// shift sum interval intersects [m(m+1)/2, sum of largest m shifts from 1..n-1].
static int feasible(int j, int s, int d_remain){
  for(int jp=j; jp<=N && jp<=j+d_remain; jp++){
    int t=jp-j;
    int minadd=t*(t+1)/2;
    int maxadd=t*(2*d_remain-t+1)/2;
    for(int k=0;k<2;k++){
      int m=N-jp-k;
      if(m<0) continue;
      int lo=m*(m+1)/2;
      int hi=m*(2*N-m-1)/2;
      if(s+maxadd>=lo && s+minadd<=hi) return 1;
    }
  }
  return 0;
}

// ---------- radix sort Rec by key (key < 2^48) ----------
static void radix_sort(Rec*a, Rec*tmp, size_t n){
  if(n<2) return;
  int T=omp_get_max_threads();
  if(T>4)T=4;
  if(n<2000000) T=1;
  Rec*src=a,*dst=tmp;
  for(int pass=0;pass<3;pass++){
    int shift=pass*16;
    size_t *hist=xmalloc(sizeof(size_t)*T*65536);
    memset(hist,0,sizeof(size_t)*T*65536);
    #pragma omp parallel num_threads(T)
    {
      int tid=omp_get_thread_num();
      size_t lo=n*tid/T, hi=n*(tid+1)/T;
      size_t*h=hist+(size_t)tid*65536;
      for(size_t i=lo;i<hi;i++) h[(src[i].key>>shift)&0xFFFF]++;
    }
    size_t *off=xmalloc(sizeof(size_t)*T*65536);
    size_t run=0;
    for(int b=0;b<65536;b++)
      for(int t=0;t<T;t++){ off[(size_t)t*65536+b]=run; run+=hist[(size_t)t*65536+b]; }
    #pragma omp parallel num_threads(T)
    {
      int tid=omp_get_thread_num();
      size_t lo=n*tid/T, hi=n*(tid+1)/T;
      size_t*o=off+(size_t)tid*65536;
      for(size_t i=lo;i<hi;i++){ Rec r=src[i]; dst[o[(r.key>>shift)&0xFFFF]++]=r; }
    }
    free(hist); free(off);
    Rec*sw=src; src=dst; dst=sw;
  }
  // 3 passes: result in tmp; copy back
  memcpy(a,tmp,n*sizeof(Rec));
}

// merge duplicates in sorted array, in place; returns new length
static size_t merge_dup(Rec*a, size_t n){
  if(n==0) return 0;
  size_t w=0;
  for(size_t i=1;i<n;i++){
    if(a[i].key==a[w].key){
      uint64_t s=a[w].cnt+a[i].cnt;
      if(s<a[w].cnt) die("count overflow");
      a[w].cnt=s;
    } else a[++w]=a[i];
  }
  return w+1;
}

// ---------- bucket files ----------
static void bucket_path(char*buf,size_t sz,int layer,int j,int s){
  snprintf(buf,sz,"%s/layer_%d/b_%d_%d.bin",BASE,layer,j,s);
}
static long long file_records(const char*path){
  struct stat st; if(stat(path,&st)!=0) return -1;
  return st.st_size/(long long)sizeof(Rec);
}
static Rec* load_bucket(const char*path,size_t*nout){
  long long nr=file_records(path);
  if(nr<0){ *nout=0; return NULL; }
  Rec*a=xmalloc(nr*sizeof(Rec));
  FILE*f=fopen(path,"rb"); if(!f) die("fopen load");
  if(nr>0 && fread(a,sizeof(Rec),nr,f)!=(size_t)nr) die("fread");
  fclose(f); *nout=nr; return a;
}

// buffered writer
typedef struct{ FILE*f; Rec*buf; size_t len,cap; long long total; } Writer;
static void wr_open(Writer*w,const char*path){
  w->f=fopen(path,"wb"); if(!w->f) die("fopen write");
  w->cap=1<<18; w->buf=xmalloc(w->cap*sizeof(Rec)); w->len=0; w->total=0;
}
static void wr_push(Writer*w,Rec r){
  w->buf[w->len++]=r; w->total++;
  if(w->len==w->cap){ xwrite(w->f,w->buf,w->len); w->len=0; }
}
static void wr_close(Writer*w){
  if(w->len) xwrite(w->f,w->buf,w->len);
  xclose_sync(w->f); free(w->buf); // fsync before any done marker is written
}

// stream reader over a slice of a bucket file with key in [klo,khi)
typedef struct{ FILE*f; Rec*buf; size_t len,pos; long long remain; int done; Rec cur; int has; } Reader;
static void rd_open_slice(Reader*r,const char*path,uint64_t klo,uint64_t khi){
  r->f=NULL; r->has=0; r->done=1; r->buf=NULL; r->len=r->pos=0; r->remain=0;
  long long nr=file_records(path);
  if(nr<=0) return;
  FILE*f=fopen(path,"rb"); if(!f) die("fopen read");
  // binary search first key>=klo, and first key>=khi
  long long lo=0,hi=nr;
  while(lo<hi){ long long mid=(lo+hi)/2; Rec rec; fseeko(f,mid*sizeof(Rec),SEEK_SET);
    if(fread(&rec,sizeof(Rec),1,f)!=1) die("fread bs");
    if(rec.key<klo) lo=mid+1; else hi=mid; }
  long long start=lo; lo=start; hi=nr;
  while(lo<hi){ long long mid=(lo+hi)/2; Rec rec; fseeko(f,mid*sizeof(Rec),SEEK_SET);
    if(fread(&rec,sizeof(Rec),1,f)!=1) die("fread bs");
    if(rec.key<khi) lo=mid+1; else hi=mid; }
  long long end=lo;
  if(end<=start){ fclose(f); return; }
  fseeko(f,start*sizeof(Rec),SEEK_SET);
  r->f=f; r->remain=end-start; r->done=0;
  r->buf=xmalloc((1<<18)*sizeof(Rec)); r->len=r->pos=0;
}
static int rd_next(Reader*r,Rec*out){
  if(r->done) return 0;
  if(r->pos>=r->len){
    if(r->remain<=0){ r->done=1; fclose(r->f); free(r->buf); return 0; }
    size_t want=r->remain<(1<<18)?(size_t)r->remain:(1<<18);
    r->len=fread(r->buf,sizeof(Rec),want,r->f);
    if(r->len==0) die("fread stream");
    r->remain-=r->len; r->pos=0;
  }
  *out=r->buf[r->pos++];
  return 1;
}

// ---------- transition generation ----------
// Generate transitions from source bucket records (in memory chunk) for diagonal d.
// part: keep only transitions with (newkey>>part_shift)==part_val; part_shift<0 = all.
// Appends to dynamic array; returns 0 if cap exceeded.
typedef struct{ Rec*a; size_t len,cap,hardcap; int overflow; } Vec;
static void vec_push(Vec*v,Rec r){
  if(v->len>=v->hardcap){ v->overflow=1; return; }
  if(v->len==v->cap){ v->cap=v->cap?v->cap*2:1<<20; v->a=realloc(v->a,v->cap*sizeof(Rec)); if(!v->a) die("realloc"); }
  v->a[v->len++]=r;
}
static void gen_transitions(const Rec*src,size_t n,int d,int part_shift,uint64_t part_val,Vec*out){
  uint32_t rowmask=(d>=32)?0:((1u<<(N-d))-1); // r <= N-1-d
  for(size_t i=0;i<n;i++){
    uint64_t key=src[i].key;
    uint32_t R=(uint32_t)(key&MASKN);
    uint32_t C=(uint32_t)(key>>N);
    uint32_t avail=(~R)&(~(C>>d))&rowmask;
    while(avail){
      int r=__builtin_ctz(avail); avail&=avail-1;
      uint64_t nk=key|(1ull<<r)|(1ull<<(N+r+d));
      if(part_shift>=0 && (nk>>part_shift)!=part_val) continue;
      Rec rec={nk,src[i].cnt};
      vec_push(out,rec);
      if(out->overflow) return;
    }
  }
}

// merge sorted transitions (unique keys) with skip-bucket slice, write to Writer
static void merge_write(const Rec*tr,size_t ntr,Reader*skip,Writer*w){
  size_t i=0; Rec srec; int has=rd_next(skip,&srec);
  while(i<ntr||has){
    if(has&&(i>=ntr||srec.key<tr[i].key)){ wr_push(w,srec); has=rd_next(skip,&srec); }
    else if(i<ntr&&(!has||tr[i].key<srec.key)){ wr_push(w,tr[i]); i++; }
    else { // equal
      uint64_t s=tr[i].cnt+srec.cnt;
      if(s<tr[i].cnt) die("count overflow merge");
      Rec r={tr[i].key,s}; wr_push(w,r); i++; has=rd_next(skip,&srec);
    }
  }
}

#define TRANS_CAP 4000000ull   // low-memory build: 4M records = 64MB
#define SRC_LOAD_CAP 24000000ull

// k-way merge of sorted unique-key streams (temp files + skip bucket) into Writer.
// readers[] are opened Readers; heap over current records.
typedef struct{ Reader*rd; Rec cur; int has; } MStream;
static void kway_merge(MStream*ms,int nms,Writer*w){
  // simple binary heap of stream indices ordered by cur.key
  int *heap=xmalloc(sizeof(int)*(nms?nms:1)); int hn=0;
  for(int i=0;i<nms;i++){ ms[i].has=rd_next(ms[i].rd,&ms[i].cur); if(ms[i].has) heap[hn++]=i; }
  #define LESS(a,b) (ms[heap[a]].cur.key<ms[heap[b]].cur.key)
  for(int i=hn/2-1;i>=0;i--){ int x=i; for(;;){ int l=2*x+1,r=l+1,m=x;
    if(l<hn&&LESS(l,m))m=l; if(r<hn&&LESS(r,m))m=r; if(m==x)break;
    int t=heap[x];heap[x]=heap[m];heap[m]=t;x=m; } }
  while(hn>0){
    uint64_t key=ms[heap[0]].cur.key;
    unsigned __int128 sum=0;
    while(hn>0&&ms[heap[0]].cur.key==key){
      int idx=heap[0];
      sum+=ms[idx].cur.cnt;
      ms[idx].has=rd_next(ms[idx].rd,&ms[idx].cur);
      if(!ms[idx].has){ heap[0]=heap[--hn]; }
      // sift down
      int x=0; for(;;){ int l=2*x+1,r=l+1,m=x;
        if(l<hn&&LESS(l,m))m=l; if(r<hn&&LESS(r,m))m=r; if(m==x)break;
        int t=heap[x];heap[x]=heap[m];heap[m]=t;x=m; }
    }
    if(sum>UINT64_MAX) die("count overflow kway");
    Rec out={key,(uint64_t)sum}; wr_push(w,out);
  }
  free(heap);
  #undef LESS
}

// Build next-layer bucket (j,s) at diagonal d from cur layer.
// skip bucket = cur(j,s); take source = cur(j-1,s-d).
// Single scan of source; transitions flushed to sorted temp files at TRANS_CAP,
// then k-way merged with skip bucket. Bounded memory regardless of bucket size.
static long long build_bucket(int layer_cur,int d,int j,int s){
  char skip_path[640],src_path[640],out_path[640];
  bucket_path(skip_path,sizeof skip_path,layer_cur,j,s);
  bucket_path(out_path,sizeof out_path,layer_cur-1,j,s);
  long long nskip=file_records(skip_path); if(nskip<0)nskip=0;
  long long nsrc=0;
  if(j>0&&s-d>=0){ bucket_path(src_path,sizeof src_path,layer_cur,j-1,s-d); nsrc=file_records(src_path); if(nsrc<0)nsrc=0; }
  else src_path[0]=0;
  if(nskip==0&&nsrc==0) return 0;
  if(nsrc==0){
    Writer w; wr_open(&w,out_path);
    Reader r; rd_open_slice(&r,skip_path,0,UINT64_MAX); Rec rec;
    while(rd_next(&r,&rec)) wr_push(&w,rec);
    wr_close(&w); return w.total;
  }
  // generate transitions in flushes
  char (*tmp_paths)[640]=NULL; int ntmp=0,tmpcap=0;
  Vec v={0}; v.hardcap=TRANS_CAP+(2<<20);
  FILE*f=fopen(src_path,"rb"); if(!f) die("fopen src");
  size_t chunk=1<<18; Rec*buf=xmalloc(chunk*sizeof(Rec)); size_t got;
  Rec*tmp=xmalloc((TRANS_CAP+(2<<20))*sizeof(Rec));
  while((got=fread(buf,sizeof(Rec),chunk,f))>0){
    gen_transitions(buf,got,d,-1,0,&v);
    if(v.overflow) die("transition overflow in build_bucket (chunk too large)");
    if(v.len>=TRANS_CAP){
      radix_sort(v.a,tmp,v.len);
      size_t m=merge_dup(v.a,v.len);
      if(ntmp==tmpcap){ tmpcap=tmpcap?tmpcap*2:16; tmp_paths=realloc(tmp_paths,tmpcap*sizeof(*tmp_paths)); }
      snprintf(tmp_paths[ntmp],640,"%s/tmp_build_%d.bin",BASE,ntmp);
      FILE*tf=fopen(tmp_paths[ntmp],"wb"); if(!tf) die("fopen tmp");
      xwrite(tf,v.a,m); xclose(tf); ntmp++;
      v.len=0; v.overflow=0;
    }
  }
  fclose(f); free(buf);
  Writer w; wr_open(&w,out_path);
  if(ntmp==0){
    radix_sort(v.a,tmp,v.len);
    size_t m=merge_dup(v.a,v.len);
    Reader r; rd_open_slice(&r,skip_path,0,UINT64_MAX);
    merge_write(v.a,m,&r,&w);
  } else {
    // flush remainder as last temp file (if any), then k-way merge
    if(v.len>0){
      radix_sort(v.a,tmp,v.len);
      size_t m=merge_dup(v.a,v.len);
      if(ntmp==tmpcap){ tmpcap=tmpcap?tmpcap*2:16; tmp_paths=realloc(tmp_paths,tmpcap*sizeof(*tmp_paths)); }
      snprintf(tmp_paths[ntmp],640,"%s/tmp_build_%d.bin",BASE,ntmp);
      FILE*tf=fopen(tmp_paths[ntmp],"wb"); if(!tf) die("fopen tmp");
      xwrite(tf,v.a,m); xclose(tf); ntmp++;
    }
    int nms=ntmp+1;
    MStream*ms=xmalloc(sizeof(MStream)*nms);
    Reader*rds=xmalloc(sizeof(Reader)*nms);
    for(int i=0;i<ntmp;i++){ rd_open_slice(&rds[i],tmp_paths[i],0,UINT64_MAX); ms[i].rd=&rds[i]; }
    rd_open_slice(&rds[ntmp],skip_path,0,UINT64_MAX); ms[ntmp].rd=&rds[ntmp];
    kway_merge(ms,nms,&w);
    for(int i=0;i<ntmp;i++) remove(tmp_paths[i]);
    free(ms); free(rds);
  }
  wr_close(&w);
  free(v.a); free(tmp); free(tmp_paths);
  if(w.total==0) remove(out_path);
  return w.total;
}

// ---------- layer processing ----------
typedef struct{ int j,s; } JS;
static int cmp_js(const void*a,const void*b){
  const JS*x=a,*y=b; if(x->j!=y->j) return x->j-y->j; return x->s-y->s;
}
static void ensure_dir(const char*path){ mkdir(path,0777); }
static int layer_done(int layer){
  char p[640]; snprintf(p,sizeof p,"%s/layer_%d/DONE",BASE,layer);
  struct stat st; return stat(p,&st)==0;
}
static void mark_done(int layer){
  char p[640]; snprintf(p,sizeof p,"%s/layer_%d/DONE",BASE,layer);
  FILE*f=fopen(p,"w"); if(f){ fprintf(f,"done\n"); fclose(f);} 
}
static void delete_layer(int layer){
  char dir[640]; snprintf(dir,sizeof dir,"%s/layer_%d",BASE,layer);
  DIR*dp=opendir(dir); if(!dp) return;
  struct dirent*e; char p[768];
  while((e=readdir(dp))){ if(e->d_name[0]=='.') continue;
    snprintf(p,sizeof p,"%s/%s",dir,e->d_name); remove(p); }
  closedir(dp); rmdir(dir);
}

// list buckets in layer
static int list_buckets(int layer,JS**out){
  char dir[640]; snprintf(dir,sizeof dir,"%s/layer_%d",BASE,layer);
  DIR*dp=opendir(dir); if(!dp){ *out=NULL; return 0; }
  int cap=256,cnt=0; JS*a=xmalloc(cap*sizeof(JS));
  struct dirent*e;
  while((e=readdir(dp))){
    int j,s; if(sscanf(e->d_name,"b_%d_%d.bin",&j,&s)==2){
      if(cnt==cap){ cap*=2; a=realloc(a,cap*sizeof(JS)); }
      a[cnt].j=j; a[cnt].s=s; cnt++;
    }
  }
  closedir(dp); *out=a; return cnt;
}

static void process_layer(int d){ // cur layer_d -> layer_{d-1}, diagonal d
  double t0=now_s();
  char dir[640]; snprintf(dir,sizeof dir,"%s/layer_%d",BASE,d-1); ensure_dir(dir);
  JS*cur=NULL; int ncur=list_buckets(d,&cur);
  // target buckets: candidates from cur buckets still present, plus every
  // bucket already finished in an earlier run (done marker), whose parents
  // may already have been deleted.
  int cap=1024,cnt=0; JS*tg=xmalloc(cap*sizeof(JS));
  #define ADD_TG(J,S) do{ if(cnt==cap){cap*=2;tg=realloc(tg,cap*sizeof(JS));} tg[cnt].j=(J);tg[cnt].s=(S);cnt++; }while(0)
  for(int i=0;i<ncur;i++){
    JS cand[2]={{cur[i].j,cur[i].s},{cur[i].j+1,cur[i].s+d}};
    for(int k=0;k<2;k++) if(feasible(cand[k].j,cand[k].s,d-1)) ADD_TG(cand[k].j,cand[k].s);
  }
  { DIR*dp=opendir(dir);
    if(dp){ struct dirent*e; int j,sv;
      while((e=readdir(dp))) if(sscanf(e->d_name,"done_%d_%d",&j,&sv)==2) ADD_TG(j,sv);
      closedir(dp); } }
  qsort(tg,cnt,sizeof(JS),cmp_js);
  int uniq=0;
  for(int i=0;i<cnt;i++) if(i==0||tg[i].j!=tg[i-1].j||tg[i].s!=tg[i-1].s) tg[uniq++]=tg[i];
  cnt=uniq;
  // done state per target, verified against bucket file size on resume
  long long *tnb=xmalloc(sizeof(long long)*cnt);
  char *tdone=xmalloc(cnt);
  for(int i=0;i<cnt;i++){
    char mp[700]; snprintf(mp,sizeof mp,"%s/done_%d_%d",dir,tg[i].j,tg[i].s);
    long long nb=-1; FILE*mf=fopen(mp,"r");
    if(mf){ if(fscanf(mf,"%lld",&nb)!=1) nb=-1; fclose(mf); }
    if(nb>=0){
      char bp[700]; bucket_path(bp,sizeof bp,d-1,tg[i].j,tg[i].s);
      long long nr=file_records(bp); if(nr<0) nr=0;
      if(nr!=nb){ printf("  d=%d bucket j=%d s=%d marker=%lld file=%lld MISMATCH, rebuilding\n",d,tg[i].j,tg[i].s,nb,nr); fflush(stdout); nb=-1; }
    }
    tnb[i]=nb; tdone[i]=(nb>=0);
  }
  // remaining uses of each cur bucket: consumers (j,s) skip and (j+1,s+d) take,
  // counting only targets not yet done. Delete cur bucket file at zero uses,
  // so the two layers never fully coexist on disk.
  int *uses=xmalloc(sizeof(int)*(ncur?ncur:1));
  for(int i=0;i<ncur;i++){
    uses[i]=0;
    JS cons[2]={{cur[i].j,cur[i].s},{cur[i].j+1,cur[i].s+d}};
    for(int k=0;k<2;k++)
      for(int t=0;t<cnt;t++)
        if(tg[t].j==cons[k].j&&tg[t].s==cons[k].s&&!tdone[t]) uses[i]++;
  }
  for(int i=0;i<ncur;i++) if(uses[i]==0){
    char bp[700]; bucket_path(bp,sizeof bp,d,cur[i].j,cur[i].s); remove(bp);
  }
  long long total=0;
  for(int i=0;i<cnt;i++){
    if(!tdone[i]){
      double tb=now_s();
      long long nb=build_bucket(d,d,tg[i].j,tg[i].s); // bucket file fsynced inside
      char mp[700]; snprintf(mp,sizeof mp,"%s/done_%d_%d",dir,tg[i].j,tg[i].s);
      FILE*mf=fopen(mp,"w"); if(!mf) die("fopen marker");
      if(fprintf(mf,"%lld\n",nb)<0) die("write marker");
      xclose_sync(mf);
      tnb[i]=nb; tdone[i]=1;
      if(nb>2000000) printf("  d=%d bucket j=%d s=%d states=%lld %.1fs\n",d,tg[i].j,tg[i].s,nb,now_s()-tb),fflush(stdout);
      // this target consumed parents cur(j,s) and cur(j-1,s-d)
      JS par[2]={{tg[i].j,tg[i].s},{tg[i].j-1,tg[i].s-d}};
      for(int k=0;k<2;k++)
        for(int c=0;c<ncur;c++)
          if(cur[c].j==par[k].j&&cur[c].s==par[k].s&&uses[c]>0&&--uses[c]==0){
            char bp[700]; bucket_path(bp,sizeof bp,d,cur[c].j,cur[c].s); remove(bp);
          }
    }
    total+=tnb[i];
  }
  mark_done(d-1);
  printf("layer d=%d done: %d buckets, %lld states, %.1fs\n",d,cnt,total,now_s()-t0);
  fflush(stdout);
  free(cur); free(tg); free(tnb); free(tdone); free(uses);
  #undef ADD_TG
}

// ---------- final join ----------
// Queries generated in flushes, each flush radix-sorted to a temp file, then
// k-way merged and merge-joined against the target bucket in a single pass.
// Duplicate query keys handled directly (no pre-summing, no uint64 overflow).
static unsigned __int128 join_bucket(int j,int s){
  char apath[640]; bucket_path(apath,sizeof apath,0,j,s);
  long long na=file_records(apath); if(na<=0) return 0;
  unsigned __int128 total=0;
  Rec*tmp=xmalloc((TRANS_CAP+(2<<20))*sizeof(Rec));
  for(int part=0;part<2;part++){
    int tj=N-j-part;
    if(tj<0) continue;
    char tpath[640]; bucket_path(tpath,sizeof tpath,0,tj,s);
    long long nt=file_records(tpath); if(nt<=0) continue;
    // generate queries to sorted temp files
    char (*tmp_paths)[640]=NULL; int ntmp=0,tmpcap=0;
    Vec v={0}; v.hardcap=TRANS_CAP+(2<<20);
    FILE*f=fopen(apath,"rb"); if(!f) die("fopen A");
    size_t chunk=1<<18; Rec*buf=xmalloc(chunk*sizeof(Rec)); size_t got;
    while((got=fread(buf,sizeof(Rec),chunk,f))>0){
      for(size_t i=0;i<got;i++){
        uint32_t R=(uint32_t)(buf[i].key&MASKN);
        uint32_t C=(uint32_t)(buf[i].key>>N);
        uint32_t Rb=MASKN^R, Cb=MASKN^C;
        if(part==0){
          uint64_t qk=(uint64_t)Cb|((uint64_t)Rb<<N);
          Rec rec={qk,buf[i].cnt}; vec_push(&v,rec);
        } else {
          uint32_t avail=(~R)&(~C)&MASKN;
          while(avail){ int r=__builtin_ctz(avail); avail&=avail-1;
            uint64_t qk=(uint64_t)(Cb&~(1u<<r))|((uint64_t)(Rb&~(1u<<r))<<N);
            Rec rec={qk,buf[i].cnt}; vec_push(&v,rec);
          }
        }
      }
      if(v.overflow) die("query overflow in join_bucket (chunk too large)");
      if(v.len>=TRANS_CAP){
        radix_sort(v.a,tmp,v.len);
        if(ntmp==tmpcap){ tmpcap=tmpcap?tmpcap*2:16; tmp_paths=realloc(tmp_paths,tmpcap*sizeof(*tmp_paths)); }
        snprintf(tmp_paths[ntmp],640,"%s/tmp_join_%d.bin",BASE,ntmp);
        FILE*tf=fopen(tmp_paths[ntmp],"wb"); if(!tf) die("fopen tmp join");
        xwrite(tf,v.a,v.len); xclose(tf); ntmp++;
        v.len=0; v.overflow=0;
      }
    }
    fclose(f); free(buf);
    if(v.len>0||ntmp==0){
      radix_sort(v.a,tmp,v.len);
      if(ntmp==tmpcap){ tmpcap=tmpcap?tmpcap*2:16; tmp_paths=realloc(tmp_paths,tmpcap*sizeof(*tmp_paths)); }
      snprintf(tmp_paths[ntmp],640,"%s/tmp_join_%d.bin",BASE,ntmp);
      FILE*tf=fopen(tmp_paths[ntmp],"wb"); if(!tf) die("fopen tmp join");
      xwrite(tf,v.a,v.len); xclose(tf); ntmp++;
      v.len=0;
    }
    free(v.a);
    // k-way merge temp files, merge-join with target
    MStream*ms=xmalloc(sizeof(MStream)*ntmp);
    Reader*rds=xmalloc(sizeof(Reader)*ntmp);
    for(int i=0;i<ntmp;i++){ rd_open_slice(&rds[i],tmp_paths[i],0,UINT64_MAX); ms[i].rd=&rds[i]; }
    int *heap=xmalloc(sizeof(int)*ntmp); int hn=0;
    for(int i=0;i<ntmp;i++){ ms[i].has=rd_next(ms[i].rd,&ms[i].cur); if(ms[i].has) heap[hn++]=i; }
    #define JLESS(a,b) (ms[heap[a]].cur.key<ms[heap[b]].cur.key)
    for(int i=hn/2-1;i>=0;i--){ int x=i; for(;;){ int l=2*x+1,r=l+1,m=x;
      if(l<hn&&JLESS(l,m))m=l; if(r<hn&&JLESS(r,m))m=r; if(m==x)break;
      int t=heap[x];heap[x]=heap[m];heap[m]=t;x=m; } }
    Reader tr; rd_open_slice(&tr,tpath,0,UINT64_MAX);
    Rec trec; int thas=rd_next(&tr,&trec);
    while(hn>0&&thas){
      uint64_t qk=ms[heap[0]].cur.key;
      if(qk<trec.key){
        // pop all queries with this key, discard
        while(hn>0&&ms[heap[0]].cur.key==qk){
          int idx=heap[0];
          ms[idx].has=rd_next(ms[idx].rd,&ms[idx].cur);
          if(!ms[idx].has) heap[0]=heap[--hn];
          int x=0; for(;;){ int l=2*x+1,r=l+1,m=x;
            if(l<hn&&JLESS(l,m))m=l; if(r<hn&&JLESS(r,m))m=r; if(m==x)break;
            int t=heap[x];heap[x]=heap[m];heap[m]=t;x=m; }
        }
      } else if(trec.key<qk){
        thas=rd_next(&tr,&trec);
      } else {
        unsigned __int128 sumA=0;
        while(hn>0&&ms[heap[0]].cur.key==qk){
          int idx=heap[0];
          sumA+=ms[idx].cur.cnt;
          ms[idx].has=rd_next(ms[idx].rd,&ms[idx].cur);
          if(!ms[idx].has) heap[0]=heap[--hn];
          int x=0; for(;;){ int l=2*x+1,r=l+1,m=x;
            if(l<hn&&JLESS(l,m))m=l; if(r<hn&&JLESS(r,m))m=r; if(m==x)break;
            int t=heap[x];heap[x]=heap[m];heap[m]=t;x=m; }
        }
        total+=sumA*trec.cnt;
        thas=rd_next(&tr,&trec);
      }
    }
    while(thas) thas=rd_next(&tr,&trec);
    // drain temp readers to close/free
    for(int i=0;i<ntmp;i++){ Rec dummy; while(rd_next(&rds[i],&dummy)){} }
    for(int i=0;i<ntmp;i++) remove(tmp_paths[i]);
    free(heap); free(ms); free(rds); free(tmp_paths);
    #undef JLESS
  }
  free(tmp);
  return total;
}

static void print_u128(unsigned __int128 x){
  char buf[64]; int i=63; buf[i]=0;
  if(x==0){ printf("0"); return; }
  while(x>0){ buf[--i]='0'+(int)(x%10); x/=10; }
  printf("%s",buf+i);
}

int main(int argc,char**argv){
  if(argc<3){ fprintf(stderr,"usage: %s n basedir\n",argv[0]); return 1; }
  N=atoi(argv[1]); MASKN=(N>=32)?0xFFFFFFFFu:((1u<<N)-1);
  snprintf(BASE,sizeof BASE,"%s",argv[2]);
  ensure_dir(BASE);
  printf("n=%d base=%s threads=%d\n",N,BASE,omp_get_max_threads()); fflush(stdout);
  double t0=now_s();
  // find current layer: smallest d with DONE; else create initial layer_{n-1}
  int cur=-1;
  for(int d=0;d<=N-1;d++) if(layer_done(d)){ cur=d; break; }
  if(cur<0){
    char dir[640]; snprintf(dir,sizeof dir,"%s/layer_%d",BASE,N-1); ensure_dir(dir);
    char p[640]; bucket_path(p,sizeof p,N-1,0,0);
    FILE*f=fopen(p,"wb"); if(!f) die("fopen init"); Rec r={0,1}; xwrite(f,&r,1); xclose_sync(f);
    mark_done(N-1); cur=N-1;
    printf("initialized layer_%d\n",cur);
  } else {
    printf("resuming from layer_%d\n",cur);
    // partial next layer is kept: per-bucket done_j_s markers let
    // process_layer skip finished buckets; unfinished bucket files
    // (no marker) are overwritten by build_bucket.
  }
  for(int d=cur;d>=1;d--){
    process_layer(d);
    delete_layer(d); // free disk; layer_{d-1} is DONE
  }
  printf("DP done in %.1fs; joining...\n",now_s()-t0); fflush(stdout);
  JS*fin=NULL; int nfin=list_buckets(0,&fin);
  // join checkpointing: BASE/join_progress.txt lines "j s partial"
  char prog_path[640]; snprintf(prog_path,sizeof prog_path,"%s/join_progress.txt",BASE);
  unsigned __int128 total=0;
  // load done set
  typedef struct{ int j,s; } DoneJS;
  DoneJS*done=NULL; int ndone=0,donecap=0;
  FILE*pf=fopen(prog_path,"r");
  if(pf){
    int j,s; char num[64];
    while(fscanf(pf,"%d %d %63s",&j,&s,num)==3){
      unsigned __int128 val=0;
      for(char*p=num;*p;p++) val=val*10+(*p-'0');
      total+=val;
      if(ndone==donecap){ donecap=donecap?donecap*2:64; done=realloc(done,donecap*sizeof(DoneJS)); }
      done[ndone].j=j; done[ndone].s=s; ndone++;
    }
    fclose(pf);
    if(ndone) printf("join resume: %d buckets already done\n",ndone),fflush(stdout);
  }
  for(int i=0;i<nfin;i++){
    int skip=0;
    for(int k=0;k<ndone;k++) if(done[k].j==fin[i].j&&done[k].s==fin[i].s){ skip=1; break; }
    if(skip) continue;
    double tb=now_s();
    unsigned __int128 part=join_bucket(fin[i].j,fin[i].s);
    total+=part;
    printf("join j=%d s=%d partial=",fin[i].j,fin[i].s); print_u128(part);
    printf(" %.1fs\n",now_s()-tb); fflush(stdout);
    pf=fopen(prog_path,"a");
    if(pf){
      char num[64]; int pos=63; num[pos]=0; unsigned __int128 x=part;
      if(x==0) num[--pos]='0';
      while(x>0){ num[--pos]='0'+(int)(x%10); x/=10; }
      fprintf(pf,"%d %d %s\n",fin[i].j,fin[i].s,num+pos);
      fflush(pf); fclose(pf);
    }
  }
  free(done);
  printf("RESULT n=%d a(n)=",N); print_u128(total);
  printf("  total_time=%.1fs\n",now_s()-t0);
  return 0;
}

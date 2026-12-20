"""A search for a linear recurrence with polynomial coefficients for the rows T(n, h) (19 Dec 2026).

    python3 guess_recurrence.py      (needs sympy; several minutes)

For h = 1 it finds the known recurrences (A000255 and A002464, Hertzsprung's problem); for h = 2 and 3, with
the available number of terms, it finds no recurrence of order up to 6 with coefficients of degree up to 5.
Finding nothing proves nothing: a larger recurrence would need more terms.
"""
import os
import sympy as sp, sys
HERE = os.path.dirname(os.path.abspath(__file__))
def load(d,h):
    T={}
    for l in open(os.path.join(HERE, 'range_all.txt')):
        if l.startswith('#') or not l.strip(): continue
        dd,n,hh,v=map(int,l.split()[:4])
        if dd==d and hh==h: T[n]=v
    T.setdefault(0,1); T.setdefault(1,1)
    return T
A396796=[1,1,0,0,2,10,32,164,1290,10404,93566,971256,11230254,141645552,1935993604,28498370740,449077050122,7538223190980,134244525340518,2527396958407380,50148298072678244,1045816256261329304,22866942869988432582,523066451213871050872,12492044879543305073636]
def guess(a, name, start=4):
    N=len(a)-1
    found=False
    for r in range(1,7):
        for deg in range(0,6):
            u=(r+1)*(deg+1)
            rows=[]
            for n in range(start+r,N+1):
                rows.append([sp.Integer(n)**k*a[n-j] for j in range(r+1) for k in range(deg+1)])
            E=len(rows)
            if E<u+2: continue
            M=sp.Matrix(rows)
            ns=M.nullspace()
            if ns:
                print(f"{name}: found r={r} deg={deg} (unknowns {u}, equations {E}, margin {E-u})")
                v=ns[0]; v=v/ sp.gcd(list(v)) if all(x.is_integer for x in v) else v
                lcm=sp.ilcm(*[sp.fraction(x)[1] for x in v]); v=v*lcm
                for j in range(r+1):
                    poly=sum(v[j*(deg+1)+k]*sp.Symbol('n')**k for k in range(deg+1))
                    print(f"   a(n-{j}) * ({sp.factor(poly)})")
                found=True; return
    if not found: print(f"{name}: no recurrence of order <=6 with degree <=5 found with this number of terms")

guess([1, 1, 0, 0, 2, 14, 90, 646, 5242, 47622, 479306, 5296790, 63779034, 831283558, 11661506218, 175203184374, 2806878055610, 47767457130566, 860568917787402, 16362838542699862, 327460573946510746, 6880329406055690790, 151436547414562736234],"h=1, two diagonals (A002464, n<=22): a check of the method")
guess([1, 1, 1, 3, 8, 30, 157, 1048, 7929, 68251, 660232, 7069407, 82948157, 1058074881, 14574813942, 215575225911, 3407132220806, 57297666954631, 1021483869401190, 19241858439177545, 381867237059332778, 7963188457134665417, 174076897218450173977],"h=2, one diagonal (n<=23)")
guess(A396796,"h=2, two diagonals, A396796 (n<=24)")
guess([1, 1, 1, 3, 7, 23, 104, 625, 4446, 35887, 332695, 3451519, 39474991, 493046217, 6671940717, 97190501908, 1515896926936, 25199348865019, 444675889028552, 8300567134868874],"h=3, one diagonal (n<=19)")

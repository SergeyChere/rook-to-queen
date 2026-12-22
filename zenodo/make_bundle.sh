#!/bin/bash
# Archive of the code and data for the Zenodo record: the content of the repository at the current commit
# (without the files marked export-ignore in .gitattributes). The id of the commit is written into the archive
# (zenodo/BUNDLE_COMMIT.txt, filled in by git archive), and the archive is checked at once by check_bundle.py.
#
# Run: zenodo/make_bundle.sh [version]      version 3.3 by default
#      ALLOW_DIRTY=1 zenodo/make_bundle.sh  builds even if the working tree has changes that are not committed
#                                           (the archive then does NOT contain them: it is the last commit)
set -e
cd "$(dirname "$0")/.."
V=${1:-3.3}
if [ -n "$(git status --porcelain)" ] && [ "$ALLOW_DIRTY" != "1" ]; then
  echo "the working tree has changes that are not committed; the archive would be built from the last commit"
  echo "and would not contain them. Commit them first, or run again with ALLOW_DIRTY=1."
  git status --short | head -20
  exit 1
fi
OUT="zenodo/queens-p-np-$V.zip"
rm -f "$OUT"
git archive --format=zip --prefix="queens-p-np-$V/" -o "$OUT" HEAD
unzip -l "$OUT" | tail -1
python3 zenodo/check_bundle.py "$OUT"
echo "done: $OUT"

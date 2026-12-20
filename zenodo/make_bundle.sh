#!/bin/bash
# Archive of the code and data for the Zenodo record: the content of the repository at the current commit
# (without the files marked export-ignore in .gitattributes).
# Run: zenodo/make_bundle.sh [version]      version 3.3 by default
set -e
cd "$(dirname "$0")/.."
V=${1:-3.3}
if [ -n "$(git status --porcelain)" ]; then echo "there are uncommitted changes: the archive is built from the last commit"; fi
git archive --format=zip --prefix="queens-p-np-$V/" -o "zenodo/queens-p-np-$V.zip" HEAD
unzip -l "zenodo/queens-p-np-$V.zip" | tail -1
echo "done: zenodo/queens-p-np-$V.zip"

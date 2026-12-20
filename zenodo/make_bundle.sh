#!/bin/bash
# Архив кода и данных для записи Zenodo: содержимое репозитория на текущем коммите
# (без файлов, помеченных export-ignore в .gitattributes).
# Запуск: zenodo/make_bundle.sh [версия]      по умолчанию версия 3.1
set -e
cd "$(dirname "$0")/.."
V=${1:-3.1}
if [ -n "$(git status --porcelain)" ]; then echo "есть незакоммиченные изменения: архив собирается из последнего коммита"; fi
git archive --format=zip --prefix="queens-p-np-$V/" -o "zenodo/queens-p-np-$V.zip" HEAD
unzip -l "zenodo/queens-p-np-$V.zip" | tail -1
echo "готово: zenodo/queens-p-np-$V.zip"

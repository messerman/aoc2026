#!/usr/bin/env bash
INPUT=$@
DATE=${INPUT:-$(TZ="America/New_York" date +"%d")}
if test -d ${DATE}; then
    echo "${DATE} already exists"
    exit 1
fi

mkdir -p ${DATE}
cp template.py ${DATE}/__main__.py
(cd ${DATE} && ln -s __main__.py solution.py)
touch ${DATE}/__init__.py
touch ${DATE}/sample.txt
if [ -f .session ]; then
    curl -s -b "session=$(cat .session)" \
        "https://adventofcode.com/2026/day/$((10#${DATE}))/input" > ${DATE}/input.txt
else
    touch ${DATE}/input.txt
fi

cd ${DATE}
ln -s ../tools ./tools
git add .

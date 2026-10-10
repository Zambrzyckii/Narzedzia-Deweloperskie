#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
rm -rf sandbox
mkdir sandbox
cd sandbox
bash -e ../answer.txt

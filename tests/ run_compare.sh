#!/bin/sh
cd "$(dirname "$0")/.." || exit
python3 src/assembler.py tests/compare.asm compare.bin
python3 src/interpreter.py compare.bin dump.json 0 2
cat dump.json
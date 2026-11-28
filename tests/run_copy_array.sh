#!/bin/sh
cd "$(dirname "$0")/.." || exit
python3 src/assembler.py tests/copy_array.asm copy_array.bin
python3 src/interpreter.py copy_array.bin dump.json 0 14
cat dump.json
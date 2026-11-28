#!/bin/sh
cd "$(dirname "$0")/.." || exit
python3 src/assembler.py tests/vectors_1.asm vectors_1.bin
python3 src/interpreter.py vectors_1.bin dump.json 0 15
cat dump.json
python3 src/assembler.py tests/vectors_2.asm vectors_2.bin
python3 src/interpreter.py vectors_2.bin dump.json 0 15
cat dump.json
python3 src/assembler.py tests/vectors_3.asm vectors_3.bin
python3 src/interpreter.py vectors_3.bin dump.json 0 15
cat dump.json
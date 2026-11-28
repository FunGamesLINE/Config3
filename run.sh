#!/bin/sh
if [ $# -eq 0 ]; then
    python3 src/assembler.py tests/spec.asm program.bin --test
else
    python3 src/assembler.py "$@"
fi
@echo off
cd /d "%~dp0.."
py src/assembler.py tests/vectors_1.asm vectors_1.bin
py src/interpreter.py vectors_1.bin dump.json 0 15
type dump.json
py src/assembler.py tests/vectors_2.asm vectors_2.bin
py src/interpreter.py vectors_2.bin dump.json 0 15
type dump.json
py src/assembler.py tests/vectors_3.asm vectors_3.bin
py src/interpreter.py vectors_3.bin dump.json 0 15
type dump.json
pause
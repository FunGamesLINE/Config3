@echo off
cd /d "%~dp0.."
py src/assembler.py tests/copy_array.asm copy_array.bin
py src/interpreter.py copy_array.bin dump.json 0 14
type dump.json
pause
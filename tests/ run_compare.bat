@echo off
cd /d "%~dp0.."
py src/assembler.py tests/compare.asm compare.bin
py src/interpreter.py compare.bin dump.json 0 2
type dump.json
pause
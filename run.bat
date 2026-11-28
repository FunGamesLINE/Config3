@echo off
if "%~1"=="" (
    py src/assembler.py tests/spec.asm program.bin --test
) else (
    py src/assembler.py %*
)
pause
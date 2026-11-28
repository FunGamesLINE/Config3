@echo off
cd /d "%~dp0.."
py -m tests.test_assembler
py -m tests.test_interpreter
pause
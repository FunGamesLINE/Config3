#!/bin/sh
cd "$(dirname "$0")/.." || exit
python3 -m tests.test_assembler
python3 -m tests.test_interpreter
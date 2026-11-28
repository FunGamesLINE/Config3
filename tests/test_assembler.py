"""Тесты ассемблера из спецификации УВМ."""
from src.assembler import assemble, translate, format_bytes

TESTS = [
    ("LOAD 759", (2, 759), [0xBA, 0x17, 0x00]),
    ("READ 209", (3, 209), [0x8B, 0x06]),
    ("WRITE 167", (6, 167), [0x3E, 0x05]),
    ("GT 149", (0, 149), [0xA8, 0x04]),
]
SPEC_FILE = "tests/spec.asm"


def run_tests():
    """Сверяет поля и байты с тестами из спецификации."""
    for source, fields, expected in TESTS:
        program = assemble(source)
        assert program == [fields]
        machine_code = translate(program)
        assert list(machine_code[0]) == expected
        a, b = program[0]
        hex_bytes = format_bytes(machine_code[0])
        print(f"{source}: A={a}, B={b} -> {hex_bytes}")
    print("Все тесты пройдены")


def run_file_test():
    """Проверяет, что файл spec.asm даёт все тестовые последовательности."""
    with open(SPEC_FILE, encoding="utf-8") as file:
        machine_code = translate(assemble(file.read()))
    expected = [bytes(item[2]) for item in TESTS]
    assert machine_code == expected
    print("Файл spec.asm соответствует тестам спецификации")


if __name__ == "__main__":
    run_tests()
    run_file_test()
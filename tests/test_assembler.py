"""Тесты ассемблера из спецификации УВМ."""
from src.assembler import assemble, encode

TESTS = [
    ("LOAD 759", (2, 759), [0xBA, 0x17, 0x00]),
    ("READ 209", (3, 209), [0x8B, 0x06]),
    ("WRITE 167", (6, 167), [0x3E, 0x05]),
    ("GT 149", (0, 149), [0xA8, 0x04]),
]


def run_tests():
    """Сверяет поля и байты с тестами из спецификации."""
    for source, fields, expected in TESTS:
        program = assemble(source)
        assert program == [fields]
        assert list(encode(program[0])) == expected
        a, b = program[0]
        hex_bytes = ", ".join(f"0x{x:02X}" for x in encode(program[0]))
        print(f"{source}: A={a}, B={b} -> {hex_bytes}")
    print("Все тесты пройдены")


if __name__ == "__main__":
    run_tests()
"""Ассемблер для учебной виртуальной машины (УВМ)."""
import argparse

COMMANDS = {"LOAD": 2, "READ": 3, "WRITE": 6, "GT": 0}
SIZES = {2: 3, 3: 2, 6: 2, 0: 2}
FIELD_BITS = {2: 18, 3: 10, 6: 10, 0: 10}
OPCODE_BITS = 3
WORDS_IN_LINE = 2


def parse_line(line):
    """Разбирает строку программы в пару полей (A, B)."""
    words = line.split()
    if len(words) != WORDS_IN_LINE or words[0] not in COMMANDS:
        raise ValueError("Неверная команда: " + line)
    a = COMMANDS[words[0]]
    b = int(words[1])
    if b not in range(2 ** FIELD_BITS[a]):
        raise ValueError("Операнд вне допустимого диапазона: " + line)
    return a, b


def assemble(text):
    """Переводит текст программы во внутреннее представление."""
    program = []
    for line in text.splitlines():
        if line.strip():
            program.append(parse_line(line))
    return program


def encode(command):
    """Кодирует одну команду (A, B) в байты."""
    a, b = command
    value = a | (b << OPCODE_BITS)
    return value.to_bytes(SIZES[a], "little")


def translate(program):
    """Переводит внутреннее представление в машинный код."""
    machine_code = []
    for command in program:
        machine_code.append(encode(command))
    return machine_code


def format_bytes(data):
    """Возвращает байты команды в виде строки: 0xBA, 0x17, 0x00."""
    return ", ".join(f"0x{byte:02X}" for byte in data)


def main():
    """Основная функция. Разбор аргументов командной строки."""
    parser = argparse.ArgumentParser(description="Ассемблер УВМ")
    parser.add_argument("source", help="путь к исходному файлу")
    parser.add_argument("output", help="путь к двоичному файлу")
    parser.add_argument("--test", action="store_true",
                        help="режим тестирования")
    args = parser.parse_args()

    with open(args.source, encoding="utf-8") as file:
        program = assemble(file.read())
    machine_code = translate(program)
    with open(args.output, "wb") as file:
        file.write(b"".join(machine_code))
    print(f"Ассемблировано команд: {len(machine_code)}")
    if args.test:
        for command in machine_code:
            print(format_bytes(command))


if __name__ == "__main__":
    main()
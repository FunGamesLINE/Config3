"""Интерпретатор для учебной виртуальной машины (УВМ)."""
import argparse
import json

SIZES = {2: 3, 3: 2, 6: 2, 0: 2}
OPCODE_BITS = 3
OPCODE_MASK = 7
DATA_SIZE = 1024
LOAD = 2
READ = 3
WRITE = 6
GT = 0


def decode(code, pc):
    """Переводит команду из памяти команд в пару (A, B) и её размер."""
    a = code[pc] & OPCODE_MASK
    if a not in SIZES:
        raise ValueError("Неизвестный код операции: " + str(a))
    size = SIZES[a]
    chunk = code[pc:pc + size]
    if len(chunk) != size:
        raise ValueError("Команда обрывается в конце файла")
    value = int.from_bytes(chunk, "little")
    return (a, value >> OPCODE_BITS), size


def execute(command, acc, memory):
    """Выполняет одну команду и возвращает новое значение."""
    a, b = command
    if a == LOAD:
        return b
    if a == READ:
        return memory[b]
    if a == WRITE:
        memory[b] = acc
        return acc
    if a == GT:
        memory[b] = int(memory[b] > acc)
        return acc
    raise ValueError("Неизвестная команда: A=" + str(a))


def run(code, memory):
    """Чтение, перевод в (A, B) и выполнение команд."""
    acc = 0
    pc = 0
    while pc < len(code):
        command, size = decode(code, pc)
        acc = execute(command, acc, memory)
        pc += size


def make_dump(memory, start, end):
    """Возвращает содержимое памяти от адреса start до end включительно."""
    if start not in range(DATA_SIZE) or end not in range(start, DATA_SIZE):
        raise ValueError("Неверный диапазон адресов")
    dump = {}
    for address in range(start, end + 1):
        dump[address] = memory[address]
    return dump


def main():
    """Основная функция. Разбор аргументов командной строки."""
    parser = argparse.ArgumentParser(description="Интерпретатор УВМ")
    parser.add_argument("binary", help="путь к бинарному файлу программы")
    parser.add_argument("dump", help="путь к файлу дампа памяти (JSON)")
    parser.add_argument("start", type=int, help="первый адрес дампа")
    parser.add_argument("end", type=int, help="последний адрес дампа")
    args = parser.parse_args()

    with open(args.binary, "rb") as file:
        code = file.read()
    memory = [0] * DATA_SIZE
    run(code, memory)
    dump = make_dump(memory, args.start, args.end)
    with open(args.dump, "w", encoding="utf-8") as file:
        json.dump(dump, file, indent=2)


if __name__ == "__main__":
    main()
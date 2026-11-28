"""Тесты интерпретатора УВМ."""
from src.assembler import assemble, translate
from src.interpreter import DATA_SIZE, decode, run

COPY_FILE = "tests/copy_array.asm"
GT_FILE = "tests/compare.asm"
VECTOR_TESTS = [
    ("tests/vectors_1.asm", [1, 0, 0, 1, 0, 0, 1, 0],
     [4, 3, 9, 0, 9, 5, 2, 4]),
    ("tests/vectors_2.asm", [1, 1, 1, 1, 1, 1, 1, 1],
     [1, 2, 3, 4, 5, 6, 7, 8]),
    ("tests/vectors_3.asm", [0, 1, 0, 1, 0, 1, 0, 1],
     [1, 99999, 7, 262142, 16, 14, 200, 0]),
]
ARRAY = [11, 22, 33, 44, 55]
GT_RESULTS = [1, 0, 0]
SOURCE_ADDRESS = 0
TARGET_ADDRESS = 10
VECTOR_SIZE = 8
TEST_MEMORY = 759


def make_code(text):
    """Ассемблирует текст программы в байты."""
    return b"".join(translate(assemble(text)))


def run_decode_test():
    """Проверяет разбор команд из спецификации."""
    assert decode(bytes([0xBA, 0x17, 0x00]), 0) == ((2, 759), 3)
    assert decode(bytes([0x8B, 0x06]), 0) == ((3, 209), 2)
    assert decode(bytes([0x3E, 0x05]), 0) == ((6, 167), 2)
    assert decode(bytes([0xA8, 0x04]), 0) == ((0, 149), 2)
    print("Разбор команд соответствует спецификации")


def run_command_test():
    """Проверяет команды загрузки константы, чтения и записи."""
    memory = [0] * DATA_SIZE
    run(make_code("LOAD 759\nWRITE 167\nREAD 167\nWRITE 168"), memory)
    assert memory[167] == TEST_MEMORY
    assert memory[168] == TEST_MEMORY
    print("Команды LOAD, READ и WRITE работают")


def run_copy_test():
    """Проверяет программу копирования массива из copy_array.asm."""
    with open(COPY_FILE, encoding="utf-8") as file:
        code = make_code(file.read())
    memory = [0] * DATA_SIZE
    run(code, memory)
    end = len(ARRAY)
    assert memory[SOURCE_ADDRESS:SOURCE_ADDRESS + end] == ARRAY
    assert memory[TARGET_ADDRESS:TARGET_ADDRESS + end] == ARRAY
    print("Массив скопирован корректно")


def run_gt_test():
    """Проверяет команду ">" на программе из compare.asm."""
    with open(GT_FILE, encoding="utf-8") as file:
        code = make_code(file.read())
    memory = [0] * DATA_SIZE
    run(code, memory)
    assert memory[:len(GT_RESULTS)] == GT_RESULTS
    print("Команда GT работает")


def run_vector_test():
    """Проверяет поэлементное сравнение двух векторов длины 8."""
    for path, result, second in VECTOR_TESTS:
        with open(path, encoding="utf-8") as file:
            code = make_code(file.read())
        memory = [0] * DATA_SIZE
        run(code, memory)
        assert memory[:VECTOR_SIZE] == result
        assert memory[VECTOR_SIZE:VECTOR_SIZE * 2] == second
        print(f"{path}: результат {result}")


if __name__ == "__main__":
    run_decode_test()
    run_command_test()
    run_copy_test()
    run_gt_test()
    run_vector_test()
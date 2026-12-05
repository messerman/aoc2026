#!/usr/bin/env python3
import cProfile
import os

from barcode import Barcode

from tools.logger import DebugLogger as logger

PATH = os.path.dirname(os.path.realpath(__file__))
SOLUTION = 1

TIMING = False
PARTS = [2] if TIMING else [1, 2]
FILES = ['input.txt'] if TIMING else ['sample.txt', 'sample2.txt', 'input.txt']
PAUSE = not TIMING

def parse(my_input: list[str]) -> list[str]:
    result: list[str] = []
    for line in my_input:
        logger.trace(line)
        try:
            result.append(line)
        except BaseException as e:
            logger.error(line)
            raise e
    logger.trace(result)
    return result

def solution1(my_input: list[str]) -> int:
    global SOLUTION
    SOLUTION = 1
    data = parse(my_input)
    total = 0
    for line in data:
        b = Barcode(line.strip())
        code = b.find_shortest_code()
        if b.is_valid(code):
            total += len(code)
        else:
            break
    return total

def solution2(my_input: list[str]) -> int:
    global SOLUTION
    SOLUTION = 2
    data = parse(my_input)
    b = Barcode(''.join(data))
    code = b.find_shortest_code()
    b.is_valid(code)
    return len(code)

result: int
def main():
    text = None
    for part in PARTS:
        logger.info(f"---- Part {part} ----")
        for file in FILES:
            filename = file.split('.', maxsplit=1)[0]
            logger.info(f'-- {file} --')
            with open('/'.join([PATH, file]), 'r', encoding='utf-8') as f:
                lines = f.read().strip().split('\n')
                cProfile.run(f'result = solution{part}({lines})', f'{part}-{filename}.pstats')
                logger.info(result)
            if PAUSE:
                text = input('continue? ')
                if text and text not in ['y', 'Y', 'yes', 'Yes', 'YES']:
                    break
        if PAUSE and text:
            break

if __name__ == '__main__':
    main()

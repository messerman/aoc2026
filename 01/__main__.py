#!/usr/bin/env python3
import cProfile
import os

from collections import defaultdict
from math import prod

from tools.logger import DebugLogger as logger

PATH = os.path.dirname(os.path.realpath(__file__))
SOLUTION = 1

TIMING = False 
PARTS = [2] if TIMING else [1, 2]
FILES = ['input.txt'] if TIMING else ['sample.txt', 'input.txt']
PAUSE = not TIMING

def parse(my_input: list[str]) -> list[int]:
    result: list[int] = []
    for line in my_input:
        logger.trace(line)
        try:
            result.append(int(line))
        except BaseException as e:
            logger.error(line)
            raise e
    logger.trace(result)
    return result

def solution1(my_input: list[str]) -> int:
    global SOLUTION
    SOLUTION = 1
    data = parse(my_input)
    counts = defaultdict(int)
    for container in data:
        counts[container] += 1
    max_three = [container[0] for container in sorted(counts.items(), key=lambda count: count[1])[-3:]]
    logger.debug(max_three)
    return prod(max_three)

def solution2(my_input: list[str]) -> int:
    global SOLUTION
    SOLUTION = 2
    data = parse(my_input)
    counts = defaultdict(int)
    for container in data:
        counts[container] += 1
    min_three = [container[0] for container in sorted(counts.items(), key=lambda count: count[1])[:3]]
    logger.debug(min_three)
    return prod(min_three)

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

#!/usr/bin/env python3
import cProfile
import os

import robot

from tools.logger import DebugLogger as logger

PATH = os.path.dirname(os.path.realpath(__file__))
SOLUTION = 1

TIMING = False
PARTS = [2] if TIMING else [1, 2]
FILES = ['input.txt'] if TIMING else ['sample.txt', 'input.txt']
PAUSE = not TIMING

def parse(my_input: list[str]) -> list[str]:
    result: list[str] = [] # TODO - more accurate type, also for return type, above
    for line in my_input:
        logger.trace(line)
        try:
            result.append(line) # TODO - processing
        except BaseException as e:
            logger.error(line)
            raise e
    logger.trace(result)
    return result

def solution1(my_input: list[str]) -> int:
    global SOLUTION
    SOLUTION = 1
    data = parse(my_input)
    d = 0
    for program in data:
        r = robot.Robot()
        d = r.follow(program)
        logger.debug(program, d)
    return d

def solution2(my_input: list[str]) -> int:
    def rearrange(program: str) -> str:
        p2 = []
        for p in list('rvbgyo'):
            p2.append(p * program.count(p))
            logger.debug(p, program.count(p))
        return ''.join(p2)

    global SOLUTION
    SOLUTION = 2
    data = parse(my_input)
    d = 0
    for program in data:
        r = robot.Robot()
        p2 = rearrange(program)
        logger.debug(program, p2)
        d = r.follow(p2)
        logger.debug(program, d)
    return d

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

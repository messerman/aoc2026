#!/usr/bin/env python3
import cProfile
import os

from tools.logger import DebugLogger as logger

PATH = os.path.dirname(os.path.realpath(__file__))
SOLUTION = 1

TIMING = False
PARTS = [2] if TIMING else [1, 2]
FILES = ['input.txt'] if TIMING else ['sample.txt', 'input.txt']
PAUSE = not TIMING


class AntiCryptographicPassword:
    def __init__(self, seed: str, start: int, length: int) -> None:
        self.seed = seed
        self.start = start
        self.length = length

    def __repr__(self) -> str:
        return f'AntiCryptographicPassword{str(self)}'

    def __str__(self) -> str:
        return f'({self.seed}, {self.start}, {self.length})'

    def generate(self) -> str:
        logger.trace(self)
        min_size = self.start + self.length
        password = self.seed
        step = 1
        while len(password) < min_size and step < 10000:
            logger.info('.', end='', flush=True)
            logger.debug(f'Step {step}:')
            logger.debug(password)
            password += ''.join(reversed(password[step-1:2*step-1]))
            step += 1
        logger.info('.')
        logger.debug('Final:')
        logger.debug(password)
        return password[self.start-1:min_size-1]

def parse(my_input: list[str]) -> AntiCryptographicPassword:
    try:
        seed = my_input[0].split(' ', maxsplit=1)[1]
        start = int(my_input[1].split(' ', maxsplit=2)[2])
        length = int(my_input[2].split(' ', maxsplit=2)[2])

        password = AntiCryptographicPassword(seed, start, length)
        logger.trace(password)
        return password
    except BaseException as e:
        logger.error(my_input)
        raise e

def solution1(my_input: list[str]) -> str:
    global SOLUTION
    SOLUTION = 1
    password = parse(my_input)
    return password.generate()

def solution2(my_input: list[str]) -> str:
    global SOLUTION
    SOLUTION = 2
    password = parse(my_input)
    password.start += 100000000000000
    return password.generate()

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

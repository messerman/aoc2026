#!/usr/bin/env python3
import cProfile
import os
import sys

from fancy_microwave import Button, Microwave

from tools.logger import DebugLogger as logger

PATH = os.path.dirname(os.path.realpath(__file__))
SOLUTION = 1

TIMING = False
PARTS = [2] if TIMING else [1, 2]
FILES = ['input.txt'] if TIMING else ['sample.txt', 'input.txt']
PAUSE = not TIMING

def DFS(microwave: Microwave, depth: int) -> list[int]:
    logger.trace(microwave, depth)
    untried: set[int] = { 0 }
    tried: set[int] = set()

    press = microwave.value

    while press < depth and len(untried) > 0:
        logger.debug(f'--- {press} ---')
        next_vals: set[int] = set()
        while len(untried) > 0:
            logger.debug(f'untried: { untried }')
            value = untried.pop()
            for button in microwave.buttons.values():
                microwave.value = value
                newval = microwave.press(button)
                logger.debug(value, button.label, newval)
                if newval < 10000:
                    next_vals.add(newval)
        untried = next_vals.difference(tried)
        tried.update(next_vals)
        press += 1

    return list(tried)

def parse(my_input: list[str]) -> Microwave:
    result: list[Button] = []
    line = my_input[0]
    try:
        for button_str in line.split(' '):
            result.append(Button(button_str))
    except BaseException as e:
        logger.error(line)
        raise e
    logger.trace(result)
    return Microwave(result)

def solution1(my_input: list[str]) -> int:
    global SOLUTION
    SOLUTION = 1
    microwave = parse(my_input)
    results = DFS(microwave, 3)
    logger.info(len(results), results)
    return sum(results)

def solution2(my_input: list[str]) -> int:
    global SOLUTION
    SOLUTION = 2
    microwave = parse(my_input)
    results = DFS(microwave, sys.maxsize)
    logger.info(len(results), results)
    return sum(results)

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

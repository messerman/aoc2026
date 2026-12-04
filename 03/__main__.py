#!/usr/bin/env python3
import cProfile
import os
import sys
import tools.grid as grid

from tools.logger import DebugLogger as logger

PATH = os.path.dirname(os.path.realpath(__file__))
SOLUTION = 1

SAMPLE_RESULTS = {
  'sample_01_a.txt': 1,
  'sample_01_b.txt': 1,
  'sample_01_c.txt': 1,
  'sample_01_d.txt': 1,
  'sample_02_a.txt': 2,
  'sample_02_b.txt': 2,
  'sample_02_c.txt': 2,
  'sample_02_d.txt': 2,
  'sample_05.txt': 5,
  'sample_30.txt': 30
}


TIMING = False
PARTS = [2] if TIMING else [1, 2]
FILES = ['input.txt'] if TIMING else list(SAMPLE_RESULTS.keys()) + ['input.txt']
PAUSE = not TIMING

def parse(my_input: list[str]) -> list[list[grid.GridCell]]:
    result: list[list[grid.GridCell]] = []
    for line_num,line in enumerate(my_input):
        logger.trace(line)
        try:
            gridline: list[grid.GridCell] = [grid.GridCell(x, line_num, value) for x,value in enumerate(line)]
            result.append(gridline)
        except BaseException as e:
            logger.error(line)
            raise e
    logger.trace(result)
    return result

def solution1(my_input: list[str]) -> int:
    global SOLUTION
    SOLUTION = 1
    data = parse(my_input)
    g = grid.Grid.from_lists(data, ignore_defaults=True)
    logger.debug(g)
    return g.find_squares()

def solution2(my_input: list[str]) -> int:
    global SOLUTION
    SOLUTION = 2
    data = parse(my_input)
    return -1 # TODO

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
                if file != 'input.txt' and result != SAMPLE_RESULTS[file]:
                    logger.info(f'result: {result}, expected {SAMPLE_RESULTS[file]}')
                    sys.exit(1)
                else:
                    logger.info(result)

            if PAUSE:
                text = input('continue? ')
                if text and text not in ['y', 'Y', 'yes', 'Yes', 'YES']:
                    break
        if PAUSE and text:
            break

if __name__ == '__main__':
    main()

#!/usr/bin/env python3
import cProfile
import os

from tools.grid import Grid, GridCell
from tools.logger import DebugLogger as logger

PATH = os.path.dirname(os.path.realpath(__file__))
SOLUTION = 1

TIMING = False
PARTS = [2] if TIMING else [1, 2]
FILES = ['input.txt'] if TIMING else ['sample.txt', 'input.txt']
PAUSE = not TIMING

def parse(my_input: list[str]) -> list[Grid]:
    result: list[Grid] = []
    current: list[str] = []
    for line in my_input:
        logger.trace(line)
        try:
            if not line:
                result.append(Grid.from_lines(current))
                current = []
                continue
            current.append(line)
        except BaseException as e:
            logger.error(line)
            raise e
    if len(current) > 0:
        result.append(Grid.from_lines(current))
    logger.trace(result)
    return result

def find_shortest_path_lengths(grid: Grid) -> int:
    robots: list[GridCell] = grid.find('@')
    shelters: list[GridCell] = grid.find('S')
    total = 0
    for robot in robots:
        dists = [(s, robot.int_distance_to(s)) for _,s in enumerate(shelters) if min(robot.distance_to(s)) > 0]
        closest_shelter = sorted(dists, key=lambda x: x[1])[0][0]
        logger.trace(repr(robot), '->', repr(closest_shelter))
        path = grid.astar(robot, closest_shelter)
        assert(path)
        logger.trace(repr(robot), '->', repr(closest_shelter), '=', path)
        logger.debug(repr(robot), '->', repr(closest_shelter), '=', len(path))
        total += len(path) - 1
    return total

def solution1(my_input: list[str]) -> int:
    global SOLUTION
    SOLUTION = 1
    grids = parse(my_input)
    total = 1
    for grid in grids:
        logger.debug(grid)
        dists = find_shortest_path_lengths(grid) 
        logger.debug(dists)
        total *= dists 
    return total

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
                logger.info(result)
            if PAUSE:
                text = input('continue? ')
                if text and text not in ['y', 'Y', 'yes', 'Yes', 'YES']:
                    break
        if PAUSE and text:
            break

if __name__ == '__main__':
    main()

#!/usr/bin/env python3
import cProfile
import os

from tools.grid import Grid
from tools.logger import DebugLogger as logger

PATH = os.path.dirname(os.path.realpath(__file__))
SOLUTION = 1

def is_blocked(grid: Grid, pos: tuple[int, int], blocks: list[str] = ['#']):
    try:
        return grid.value_at(pos) in blocks
    except:
        return True

def fill_traces(grid: Grid) -> None:
    blanks = grid.find_missing_cells()
    blocks = {
                'north': ['#', '-', 'L', 'J'],
                'south': ['#', '-', 'F', '7'],
                'east' : ['#', '|', 'F', 'L'],
                'west' : ['#', '|', '7', 'J'],
             }
    musts =  {
                'north': ['|', 'F', '7'],
                'south': ['|', 'L', 'J'],
                'east':  ['-', '7', 'J'],
                'west':  ['-', 'F', 'L']
             }
    changes = True
    while changes:
        unset = set()
        changes = False
        for pos in blanks:
            north = pos.north()
            nblocked = is_blocked(grid, north, blocks['north'])
            nmust = grid.at(north).value in musts['north']
            nopen = grid.at(north) == '.'
            
            south = pos.south()
            sblocked = is_blocked(grid, south, blocks['south'])
            smust = grid.at(south).value in musts['south']
            sopen = grid.at(south) == '.'

            east = pos.east()
            eblocked = is_blocked(grid, east, blocks['east'])
            emust = grid.at(east).value in musts['east']
            eopen = grid.at(east) == '.'

            west = pos.west()
            wblocked = is_blocked(grid, west, blocks['west'])
            wmust = grid.at(west).value in musts['west']
            wopen = grid.at(west) == '.'

            possible = set(['F', '7', 'L', 'J', '-', '|'])

            if nblocked:
                possible.difference_update(set(['L', 'J', '|']))
            if sblocked:
                possible.difference_update(set(['F', '7', '|']))
            if eblocked:
                possible.difference_update(set(['F', 'L', '-']))
            if wblocked:
                possible.difference_update(set(['7', 'J', '-']))
            if nmust:
                possible.difference_update(set(['F', '7', '-']))
            if smust:
                possible.difference_update(set(['L', 'J', '-']))
            if emust:
                possible.difference_update(set(['7', 'J', '|']))
            if wmust:
                possible.difference_update(set(['F', 'L', '|']))

            assert(len(possible) > 0)

            if len(possible) == 1:
                grid.set_cell(pos.x, pos.y, possible.pop())
                changes = True

#             if eopen and sopen and ((nblocked and wblocked) or (emust and smust) or (wblocked and emust) or (nblocked and smust)):
#                 grid.set_cell(pos.x, pos.y, 'F')
#                 changes = True
#             elif wopen and sopen and ((nblocked and eblocked) or (wmust and smust) or (eblocked and wmust) or (nblocked and smust)):
#                 grid.set_cell(pos.x, pos.y, '7')
#                 changes = True
#             elif sblocked and wblocked:
#                 grid.set_cell(pos.x, pos.y, 'L')
#                 changes = True
#             elif sblocked and eblocked:
#                 grid.set_cell(pos.x, pos.y, 'J')
#                 changes = True
#             elif grid.at(west).value in musts['west'] and grid.at(east).value in musts['east']:
#                 grid.set_cell(pos.x, pos.y, '-')
#                 changes = True
#             elif grid.at(north).value in musts['north'] and grid.at(south).value in musts['south']:
#                 grid.set_cell(pos.x, pos.y, '|')
#                 changes = True
            else:
                unset.add(pos)
        blanks = unset
        logger.debug(grid)

def cost_to_print(grid: Grid) -> int:
    costs = { '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '.': 0, '#': 0 }
    return sum(list(map(lambda cell: costs[cell.value] * (1 + cell.x*1000 + cell.y), grid.cells.values())))

TIMING = False
PARTS = [2] if TIMING else [1, 2]
FILES = ['input.txt'] if TIMING else ['sample0.txt', 'sample1.txt', 'sample2.txt', 'input.txt']
PAUSE = not TIMING

def parse(my_input: list[str]) -> Grid:
    result: Grid = Grid.from_lines(my_input, ignore_defaults=True)
    logger.trace(result)
    return result

def solution1(my_input: list[str]) -> int:
    global SOLUTION
    SOLUTION = 1
    grid = parse(my_input)
    logger.debug(str(grid))
    fill_traces(grid)
    logger.debug(str(grid))
    return cost_to_print(grid)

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

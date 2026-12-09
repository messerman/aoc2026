#!/usr/bin/env python3
import cProfile
import os

from tools.logger import DebugLogger as logger
from tools.position import Position

PATH = os.path.dirname(os.path.realpath(__file__))
SOLUTION = 1

TIMING = False
PARTS = [2] if TIMING else [1, 2]
FILES = ['input.txt'] if TIMING else ['sample.txt', 'input.txt']
PAUSE = not TIMING

type LocationMap = dict[str, 'Location']

class Location:
    def __init__(self, line: str) -> None:
        parts = line.split(' ', maxsplit=3)
        self.line = line
        self.name: str = parts[0]
        assert parts[1] == 'is'
        self.action: str = parts[2]
        self.right: str = parts[3]
        self.pos: Position | None = None
        self.need: set[str] = set()
        if self.action== 'at':
            x,y = self.right.split(',')
            self.pos = Position(int(x), int(y))
        elif self.action == 'between':
            a,b = self.right.split(' and ', maxsplit=1)
            self.need.update({a,b})
        else:
            x,y = self.action.split(',')
            self.pos = Position(int(x),int(y))
            f,a = self.right.split(' ')
            assert f == 'from'
            self.need.add(a)
            self.action = f
        self.ready = self.action == 'at'
        

    def __str__(self) -> str:
        return self.name

    def __repr__(self) -> str:
        return f"Location('{self.line}')"

    def full(self) -> str:
        return f'{self.name}({self.ready}) - {self.pos}, {self.need}, {self.action}'

    @classmethod
    def find_position(cls, locations: LocationMap, goal: str = 'SHOVEL') -> Position | None:
        needed = set((goal,))
        while needed:
            next_name = needed.pop()
            try:
                loc = locations[next_name]
            except:
                print(f'could not find {next_name} in locations, these locations depend on {next_name}:')
                print(cls.dependency_of(next_name, locations))
                return None

            logger.debug(f' === {loc} === ')
            if not loc.is_ready(locations):
                needed.update(loc.need)
                needed.add(loc.name)
        for name,loc in locations.items():
            logger.trace(f'{name}: {loc.full()}')
        return locations[goal].pos

    def compute(self, locations: LocationMap) -> None:
        if self.ready:
            return

        if self.pos and not self.need:
            self.ready = True
            return

        if self.needs_unmet(locations):
            return

        if self.action == 'from':
            assert(len(self.need) == 1)
            loc = locations[self.need.pop()]
            assert(loc.is_ready(locations))
            assert(loc.pos and self.pos)
            self.pos = loc.pos + self.pos
            self.ready = True
            return

        if self.action == 'between':
            assert(len(self.need) == 2)
            loc1 = locations[self.need.pop()]
            loc2 = locations[self.need.pop()]
            assert(loc1.pos and loc2.pos)
            self.pos = loc1.pos.midpoint(loc2.pos)
            self.ready = True
            return

        assert False

    def is_ready(self, locations: LocationMap) -> bool:
        if self.ready:
            return self.ready
        self.compute(locations)
        return self.ready

    def needs_unmet(self, locations: LocationMap) -> set[str]:
        have: set[str] = set([name for name,loc in locations.items() if loc.ready])
        return self.need.difference(have)

    @classmethod
    def dependency_of(cls, name: str, locations: LocationMap) -> set[str]:
        results = set()
        for loc in locations.values():
            if name in loc.need:
                results.add(loc.name)
        return results


def parse(my_input: list[str]) -> LocationMap:
    result: LocationMap = {}
    for line in my_input:
        logger.trace(line)
        try:
            loc = Location(line)
            result[loc.name] = loc
        except BaseException as e:
            logger.error(line)
            raise e
    logger.trace(result)
    return result

def solution1(my_input: list[str]) -> str:
    global SOLUTION
    SOLUTION = 1
    locations = parse(my_input)
    logger.debug(locations)
    pos = Location.find_position(locations)
    assert(pos)
    return f'{pos.x},{pos.y}'

def solution2(my_input: list[str]) -> str:
    global SOLUTION
    SOLUTION = 2
    locations = parse(my_input)
    logger.debug(locations)
    print(locations['GDKSGJ'].full())
    pos = Location.find_position(locations,'X')
    assert(pos)
    return f'{pos.x},{pos.y}'

result: int
def main():
    text = None
    for part in PARTS:
        logger.info(f"---- Part {part} ----")
        for file in FILES:
            if part == 2 and file == 'sample.txt':
                continue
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

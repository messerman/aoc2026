import os
import re
from collections import defaultdict
from sys import argv

from tools.colors import Color, highlight
from tools.logger import DebugLogger as logger

DEBUG = bool(os.environ.get('DEBUG'))

class Barcode:
    def __init__(self, barcode: str, colors = 'roygbv', unknown = '?', tty = False):
        self.barcode = barcode
        self.colors = colors
        self.unknown = unknown
        self.tty = tty

    def __len__(self) -> int:
        return len(self.barcode)

    def __getitem__(self, index) -> str:
        return self.barcode[index]

    def __str__(self) -> str:
        return self.barcode

    def is_valid(self, code: str) -> bool:
        idx = 0
        outcome = (code * (len(self) // len(code) + 1))[:len(self)]
        while idx < len(self):
            for i,c in enumerate(code):
                if idx >= len(self):
                    break
                current = self[idx]
                logger.debug(f'--- idx: {idx}, i: {i}, current: {current}, c: {c} ---')
                idx += 1
                if current == c or current == self.unknown:
                    continue
                logger.info(f'Not Valid - {self.highlight_other(code)}')
                logger.info(f'expected: {self.highlighted()}')
                logger.info(f'received: {self.highlight_other(outcome)}')
                return False
        logger.info(f'Success: {self.highlighted()} + {self.highlight_other(code)} => {self.highlight_other(outcome)}')
        return True

    def _colorChar(self, s: str) -> Color:
        lookup = {
                    'r': Color.RED,
                    'o': Color.ORANGE,
                    'y': Color.YELLOW,
                    'g': Color.GREEN,
                    'b': Color.BLUE,
                    'v': Color.VIOLET,

                    '?': Color.GREY
                 }

        if s in lookup:
            return lookup[s]
        return Color.WHITE

    def highlight_other(self, s: str) -> str:
        other = type(self)(s, self.colors, self.unknown, self.tty)
        return other.highlighted()

    def highlighted(self) -> str:
        if self.tty:
            return str(self)
        output = ''.join(highlight(self._colorChar(c), c) for c in self.barcode)
        # for c in self.barcode:
        #     output += highlight(self._colorChar(c), c)
        return output

    def _is_valid_placement(self, idx: int, val: str) -> bool:
        if idx > len(self):
            return False
        return self[idx] == val or self[idx] == self.unknown

    def find_shortest_code(self) -> str:
        knowns: dict[str, list[int]] = defaultdict(list) 
        for i,c in enumerate(self.barcode):
            knowns[c].append(i)
        logger.debug('knowns:', knowns)

        unknowns = knowns.pop(self.unknown) if self.unknown in knowns else []
        logger.debug('unknowns:', unknowns)

        needed = list(knowns.keys())
        min_len = len(needed)

        size = min_len
        if size == 0:
            return '?'
        elif size == 1:
            return needed[0]
        if size == len(self):
            return str(self)

        # check self.barcode[size % len(self)] for requirements, if more than one, increase and try again
        while size <= len(self):
            logger.debug('====', size, '====')

            found: dict[int, set[str]] = defaultdict(set)
            for i in range(len(self)):
                current = self[i]
                found[i % size].add(current)

            logger.debug(found)

            # validate that the sets are all valid
            code = ''
            for i,s in found.items():
                s.discard(self.unknown)
                if(len(s) == 0):
                    code += self.unknown
                elif len(s) > 1:
                    logger.debug(f'not {i}: {s}')
                    code += 'X'
                    break
                else:
                    logger.debug(f'maybe? {i}: {s}')
                    code += s.pop()
            logger.debug('code:', code)
            if 'X' not in code:
                logger.debug('yes?')
                return code

            size += 1

        return 'X'

def main(barcode:str, code: str | None = None):
    b = Barcode(barcode)
    code = code or b.find_shortest_code()
    if b.is_valid(code):
        logger.info(len(code))

if __name__ == '__main__':
    main(argv[1], argv[2] if len(argv) > 2 else None)

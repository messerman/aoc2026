#!/usr/bin/env python3
import cProfile
import os

from tools.graph import Graph, Node
from tools.logger import DebugLogger as logger

PATH = os.path.dirname(os.path.realpath(__file__))
SOLUTION = 1

TIMING = False
PARTS = [2] if TIMING else [1, 2]
FILES = ['input.txt'] if TIMING else ['sample.txt', 'sample0.txt', 'input.txt']
PAUSE = not TIMING

class GridGraph(Graph):
    def __init__(self, nodes: dict[Node, set[Node]] = {}) -> None:
        super().__init__(nodes)

    def find_nodes_with_edge_count(self, count: int) -> set[Node]:
        return set([node for node in self if len(self[node]) == count])

    def arrange(self) -> str:
        corners = self.corners()
        edges = self.edges()
        insides = self.insides()

        assert sum((len(corners), len(edges), len(insides))) == len(self)

        logger.trace(self._connections)
        logger.debug(corners)
        logger.debug(edges)
        logger.debug(insides)

        # TODO
        return ''

    def corners(self) -> list[Node]:
        corners = list(self.find_nodes_with_edge_count(2))
        assert len(corners) == 4
        return corners

    def edges(self) -> list[Node]:
        return list(self.find_nodes_with_edge_count(3))
    
    def insides(self) -> list[Node]:
        insides = list(self.find_nodes_with_edge_count(4))
        assert(len(insides) % 2 != 0) # no center if not odd
        return insides

    def find_center(self) -> Node:
        corners = self.corners()
        insides = self.insides()

        for node in insides:
            logger.debug(f'== {node} ==')
            c0 = corners[0]
            d0 = len(self.find_path(node, c0))
            logger.debug(f'  d0 == {d0}')
            same = True
            for c in corners[1:]:
                d = len(self.find_path(node, c))
                logger.debug(f'  d  == {d}')
                if d != d0:
                    same = False
                    break
                logger.debug(f'  d0 ({d0}) == d({d})')

            if same:
                logger.debug(f'FOUND === {node}')
                return node
            else:
                logger.debug(f'==')

            

        assert(False)

def parse(my_input: list[str]) -> GridGraph:
    result: Graph = GridGraph()
    for line in my_input:
        logger.trace(line)
        try:
            conn = line.split('-')
            origin = Node(int(conn[0]))
            result.add_node(origin)
            for c in conn[1].split(','):
                connection = Node(int(c))
                result.add_node(connection)
                result.connect(origin, connection)
        except BaseException as e:
            logger.error(line)
            raise e
    logger.trace(result)
    return result

def solution1(my_input: list[str]) -> int:
    global SOLUTION
    SOLUTION = 1
    graph = parse(my_input)
    return int(str(graph.find_center()))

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

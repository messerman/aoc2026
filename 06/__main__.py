#!/usr/bin/env python3
import cProfile
import os
from math import sqrt

from tools.graph import Graph, Node
from tools.grid import Grid, GridCell
from tools.logger import DebugLogger as logger

PATH = os.path.dirname(os.path.realpath(__file__))
SOLUTION = 2

TIMING = True #False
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

    def to_grid(self) -> Grid:
        side_length_f = sqrt(len(self._nodes))
        assert(side_length_f.is_integer())
        side_length = int(side_length_f)

        lengths = [len(str(node.value)) for node in self._nodes]
        g = Grid(side_length, side_length, cell_width = max(lengths) + 1)
        corners = self.corners()
        corners_l = list(corners)
        corner_paths =  [
                            self._find_path_between_corners(corners_l[0], corners_l[1]),
                            self._find_path_between_corners(corners_l[0], corners_l[2]),
                            self._find_path_between_corners(corners_l[0], corners_l[3]),
                        ]
        corner_paths.sort(key=len)
        AB = corner_paths[0]
        AC = corner_paths[1]
        AD = corner_paths[2]
        A = AB[0]
        B = AB[-1]
        C = AC[-1]
        D = AD[-1]

        BD = self._find_path_between_corners(B, D)
        CD = self._find_path_between_corners(C, D)

        # logger.debug(corner_paths)
        # logger.debug(corners_l[0].value, str(corners_l[0].value))
        g.set_cell(0, 0, str(A.value))
        g.set_cell(side_length - 1, 0, str(B.value))
        g.set_cell(0, side_length - 1, str(C.value))
        g.set_cell(side_length - 1, side_length - 1, str(D.value))

        placed = {A, B, C, D}

        # fill in the top
        for i in range(1, side_length-1):
            g.set_cell(i, 0, str(AB[i].value))
            placed.add(AB[i])
            g.set_cell(0, i, str(AC[i].value))
            placed.add(AC[i])
            g.set_cell(side_length-1, i, str(BD[i].value))
            placed.add(BD[i])
            g.set_cell(i, side_length-1, str(CD[i].value))
            placed.add(CD[i])

        # fill in the rest
        for y in range(1, side_length-1):
            for x in range(1, side_length-1):
                left = self.get_nodes_with_value(int(g.at((x-1,y)).value))
                assert len(left) == 1
                left = left.pop()
                above = self.get_nodes_with_value(int(g.at((x,y-1)).value))
                assert len(above) == 1
                above = above.pop()
                cells = self[left].intersection(self[above]).difference(placed)
                assert len(cells) == 1
                cell = list(cells).pop()
                g.set_cell(x, y, str(cell.value))
                placed.add(cell)
                
        if SOLUTION == 2:
            one = g.find('1')[0]
            one_d = GridCell(47,30,'1')
            delta_one = one.distance_to(one_d)
            logger.debug(one.pos(), one_d.pos(), delta_one)
            two = g.find('2')[0]
            two_d = GridCell(29,59,'2')
            delta_two = two.distance_to(two_d)
            logger.debug(two.pos(), two_d.pos(), delta_two)
            three = g.find('3')[0]
            three_d = GridCell(56,35,'3')
            delta_three = three.distance_to(three_d)
            logger.debug(three.pos(), three_d.pos(), delta_three)
            year = g.find('2026')[0]
            if delta_one == delta_two == delta_three:
                logger.info(year, year + delta_one)
            else:
                logger.info('NO:', year.pos())
        return g
        
    def _find_path_between_corners(self, c1: Node, c2: Node) -> tuple[Node, ...]:
        corners = self.corners()
        edges = self.edges()
        sides = edges.union(corners)

        neighbors = list(self[c1].intersection(sides))
        assert(len(neighbors) == 2)

        path_a = [c1, neighbors[0]]
        while path_a[-1] != c2:
            node = path_a[-1]
            nexts: list[Node] = list(self[node].intersection(sides).difference(set(path_a)))
            assert(len(nexts) == 1)
            path_a.append(nexts[0])

        path_b = [c1, neighbors[1]]
        while path_b[-1] != c2:
            node = path_b[-1]
            nexts: list[Node] = list(self[node].intersection(sides).difference(set(path_b)))
            assert(len(nexts) == 1)
            path_b.append(nexts[0])

        return tuple(path_a) if len(path_a) < len(path_b) else tuple(path_b)
            
    def corners(self) -> set[Node]:
        corners = self.find_nodes_with_edge_count(2)
        assert len(corners) == 4
        return corners

    def edges(self) -> set[Node]:
        return self.find_nodes_with_edge_count(3)
    
    def insides(self) -> set[Node]:
        insides = self.find_nodes_with_edge_count(4)
        assert(len(insides) % 2 != 0) # no center if not odd
        return insides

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
    grid = graph.to_grid()
    logger.debug(grid)
    return int(grid.at((grid.width//2, grid.height//2)).value)

def solution2(my_input: list[str]) -> int:
    global SOLUTION
    SOLUTION = 2
    graph = parse(my_input)
    grid = graph.to_grid()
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

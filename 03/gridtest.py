import sys
import typing

import tools.grid as grid

#[grid.GridCell(x, line_num, value) for x,value in enumerate(line)]
cells = [
#             [grid.GridCell(x, 0, value) for x,value in enumerate('..#...')],
#             [grid.GridCell(x, 1, value) for x,value in enumerate('.####.')],
#             [grid.GridCell(x, 2, value) for x,value in enumerate('##.##.')],
#             [grid.GridCell(x, 3, value) for x,value in enumerate('.#.##.')],
#             [grid.GridCell(x, 4, value) for x,value in enumerate('.####.')],
#             [grid.GridCell(x, 5, value) for x,value in enumerate('......')]

#             [grid.GridCell(x, 0, value) for x,value in enumerate('.......')],
#             [grid.GridCell(x, 1, value) for x,value in enumerate('.#.#.#.')],
#             [grid.GridCell(x, 2, value) for x,value in enumerate('#......')],
#             [grid.GridCell(x, 3, value) for x,value in enumerate('.#...#.')],
#             [grid.GridCell(x, 4, value) for x,value in enumerate('....#..')],
#             [grid.GridCell(x, 5, value) for x,value in enumerate('.#.#.#.')],
#             [grid.GridCell(x, 6, value) for x,value in enumerate('.......')]

#             [grid.GridCell(x, 0, value) for x,value in enumerate('#######')],
#             [grid.GridCell(x, 1, value) for x,value in enumerate('#######')],
#             [grid.GridCell(x, 2, value) for x,value in enumerate('#######')],
#             [grid.GridCell(x, 3, value) for x,value in enumerate('#######')],
#             [grid.GridCell(x, 4, value) for x,value in enumerate('#######')],
#             [grid.GridCell(x, 5, value) for x,value in enumerate('#######')],
#             [grid.GridCell(x, 6, value) for x,value in enumerate('#######')],
# 
#             [grid.GridCell(x, 0, value) for x,value in enumerate('#..#..#')],
#             [grid.GridCell(x, 1, value) for x,value in enumerate('.......')],
#             [grid.GridCell(x, 2, value) for x,value in enumerate('.......')],
#             [grid.GridCell(x, 3, value) for x,value in enumerate('#..#..#')],
#             [grid.GridCell(x, 4, value) for x,value in enumerate('.......')],
#             [grid.GridCell(x, 5, value) for x,value in enumerate('.......')],
#             [grid.GridCell(x, 6, value) for x,value in enumerate('#..#..#')],

#             [grid.GridCell(x, 0, value) for x,value in enumerate('#.###')],
#             [grid.GridCell(x, 1, value) for x,value in enumerate('.##.#')],
#             [grid.GridCell(x, 2, value) for x,value in enumerate('##.##')],
#             [grid.GridCell(x, 3, value) for x,value in enumerate('.#.#.')],
#             [grid.GridCell(x, 4, value) for x,value in enumerate('.##.#')],
        ]

filename = sys.argv[1]
file = open(filename, 'r').read()
for i,line in enumerate(file.split('\n')):
    cells.append([grid.GridCell(x, i, value) for x, value in enumerate(line)])

g = grid.Grid.from_lists(cells)
print(g)

type PosTuple = tuple[int, int]
type SquareCoords = tuple[PosTuple, PosTuple, PosTuple, PosTuple]
type CellMapValue = dict[int, list[PosTuple]]
type CellMap = dict[PosTuple, CellMapValue]

cell_map: CellMap = {}
forests = g.find('#')
print(f'\nThere are {len(forests)} in the grid.')

for cell in forests:
    print(cell.to_tuple(), end=' ', flush=True)
    cell_map[cell.to_tuple()] = g.find_same_from_position(cell)

# for cell in sorted(cell_map.keys()):
#     print('---', cell.to_tuple(), '---')
#     for dist,cells in cell_map[cell].items():
#         print(dist,cells) 

print('-----')

def find_squares_from(g: grid.Grid, cell_map: CellMap, pos: PosTuple, length: int) -> set[SquareCoords]:
    result: set[SquareCoords] = set()
    current = g[tuple(pos)]
    sc = set([current])
    possibilities: list[tuple[int, int]] = cell_map[current.to_tuple()][length]
    A = current
    for i,possibility in enumerate(possibilities):
        s1 = set(cell_map[possibility][length]).difference(sc)
        for j in range(i+1, len(possibilities)):
            s2 = set(cell_map[possibilities[j]][length]).difference(sc)
            combined = s1.intersection(s2)
            B = g[tuple(possibility)]
            C = g[tuple(possibilities[j])]
            distBC = B.int_distance_to(C)
            if distBC < length:
                continue
            for cell in combined:
                D = g[tuple(cell)]
                distAD = A.int_distance_to(D)
                square: SquareCoords = (A.to_tuple(), B.to_tuple(), C.to_tuple(), D.to_tuple())
                if distAD == distBC:
                    square_sorted = typing.cast(SquareCoords, tuple(sorted(square)))
                    result.add(square_sorted)
    return result

squares = set()
for cell,distances in cell_map.items():
    print(cell, end='\t', flush=True)
    for distance in distances:
        print(distance, end=' ', flush=True)
        squares.update(find_squares_from(g, cell_map, cell, distance))
    print('')

print(len(squares))

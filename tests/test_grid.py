from tools.grid import Grid, GridCell, Position

grid = [
  "....#",
  ".##.#",
  "...#.",
  ".#...",
]

walls = [[GridCell(x, y, c)] for y, row in enumerate(grid) for x, c in enumerate(row) if c == "#"]
grid = Grid.from_lists(walls, ignore_defaults=True)

print(grid)
print(grid.astar(Position(0,0), Position(4,3)))

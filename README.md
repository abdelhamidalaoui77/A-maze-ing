# A-Maze-ing

*This project has been created as part of the 42 curriculum by alamrani & ybourajl.*

---

## Description

**A-Maze-ing** is a Python maze generator and solver. Given a configuration file,
it generates a maze using the **DFS recursive backtracking** algorithm, solves it
with **BFS** (shortest path), renders it in the terminal with ANSI colors, and
writes the maze and solution to a file using hexadecimal wall encoding.

Key features:
- Perfect mazes (single unique path) or imperfect mazes (with loops).
- Reproducible generation via an optional seed.
- Embedded "42" pixel pattern of fully-walled cells.
- Interactive terminal menu: re-generate, toggle solution, change colors.
- Reusable `mazegen` pip package.

---

## Instructions

### Requirements

- Python 3.10+
- `flake8`, `mypy`, `pytest` (installed via `make install`)

### Installation

```bash
make install
```

### Run

```bash
make run
# or directly:
python3 a_maze_ing.py config.txt
```

### Debug

```bash
make debug
```

### Lint

```bash
make lint         # flake8 + mypy (recommended flags)
make lint-strict  # flake8 + mypy --strict
```

### Tests

```bash
make test
```

### Clean

```bash
make clean
```

---

## Configuration File Format

One `KEY=VALUE` per line. Lines starting with `#` are comments.

| Key           | Type        | Example          | Description                          |
|---------------|-------------|------------------|--------------------------------------|
| `WIDTH`       | int > 0     | `WIDTH=20`       | Maze width (columns)                 |
| `HEIGHT`      | int > 0     | `HEIGHT=15`      | Maze height (rows)                   |
| `ENTRY`       | x,y         | `ENTRY=0,0`      | Entry cell coordinates               |
| `EXIT`        | x,y         | `EXIT=19,14`     | Exit cell coordinates                |
| `OUTPUT_FILE` | string      | `OUTPUT_FILE=maze.txt` | Path for the hex output file   |
| `PERFECT`     | True/False  | `PERFECT=True`   | Perfect maze (one path) or not       |
| `SEED`        | int (opt.)  | `SEED=42`        | RNG seed for reproducibility         |

---

## Output File Format

```
9F5F...          ← one hex digit per cell, one row per line
                 ← empty line separator
0,0              ← entry coordinates
19,14            ← exit coordinates
SSEENESW...      ← shortest path (N/E/S/W letters)
```

Each hex digit encodes a cell's walls as a 4-bit bitmask:
`N=bit0, E=bit1, S=bit2, W=bit3`. Bit set = wall closed.

---

## Maze Generation Algorithm

**DFS recursive backtracking** (iterative implementation):

1. Start from the entry cell; mark it visited.
2. Pick a random unvisited neighbor; remove the shared wall; recurse.
3. Backtrack when no unvisited neighbors remain.
4. After carving, enforce all outer border walls remain closed.
5. For imperfect mazes, randomly remove ~10% of remaining internal walls.

**Why DFS?**
- Produces long, winding corridors — aesthetically interesting mazes.
- Simple to implement and reason about.
- Easily extended (seeds, loop injection, pattern reservation).
- Guaranteed full connectivity (spanning tree property).

---

## The "42" Pattern

The generator reserves a set of cells in the center of the maze to spell "42"
as a pixel font. These cells keep all 4 walls closed and are rendered with `###`
in the terminal. The DFS carver skips them, maintaining full connectivity of all
other cells. If the maze is too small (< 11 wide or < 5 tall), a warning is
printed and the pattern is omitted.

---

## Visual Representation

The terminal renderer uses ASCII characters and ANSI color codes:

- `+`, `-`, `|` for walls (colored)
- `E` (magenta) = entry, `X` (red) = exit
- `.` (cyan) = solution path cells
- `###` (dark) = "42" pattern cells

**Interactive menu** (shown after initial render):
1. Re-generate a new maze
2. Show / Hide the shortest path
3. Rotate wall color (White → Yellow → Cyan → Magenta → Green → Blue)
4. Quit

---

## What Is Reusable

The `mazegen` package (in `mazegen_pkg/`) is a standalone pip-installable
library providing `MazeGenerator`, `generate_maze`, and `solve`. It has
**no dependency on the main project files** — it can be installed and used
independently:

```python
from mazegen import MazeGenerator, solve

gen = MazeGenerator(20, 15, seed=42)
maze = gen.generate(entry=(0, 0), exit=(19, 14), perfect=True)
path = solve(maze)
```

See `mazegen_pkg/README.md` for full documentation.

### Build the package

```bash
make build-pkg
# produces: mazegen_pkg/dist/mazegen-1.0.0-py3-none-any.whl
```

---

## Resources

- [Maze Generation: Recursive Backtracker — Jamis Buck](https://weblog.jamisbuck.org/2010/12/27/maze-generation-recursive-backtracker)
- [Graph Theory & Spanning Trees — Wikipedia](https://en.wikipedia.org/wiki/Maze_generation_algorithm)
- [Python `random` module](https://docs.python.org/3/library/random.html)
- [BFS — Wikipedia](https://en.wikipedia.org/wiki/Breadth-first_search)
- [ANSI escape codes](https://en.wikipedia.org/wiki/ANSI_escape_code)

**AI usage:** Claude (Anthropic) was used to review requirements from the subject
PDF, suggest the iterative DFS approach to avoid Python recursion limits, and
help structure the `mazegen` package layout. All code was written, understood,
and validated by the team.

---

## Team & Project Management

| Member   | Role                                         |
|----------|----------------------------------------------|
| \<login1\> | Core architecture, generator, maze data structure |
| \<login2\> | Solver, renderer, interactive loop, tests     |

**Planning:** We started with a simple recursive DFS, then refactored to
iterative to avoid recursion depth errors on large mazes. The "42" pattern
reservation was added after the DFS was stable. The `mazegen` package was
extracted last.

**What worked well:** Clear module separation made testing straightforward.
The bitmask cell encoding maps directly to the output file format.

**What could improve:** A graphical MLX renderer would improve visual quality.
Multiple algorithm support (Prim's, Kruskal's) would be a nice bonus.

**Tools used:** VS Code, pytest, mypy, flake8, Git.

import random
from collections import deque
from typing import List, Tuple, Optional, Set

# Bitmask directions
N, E, S, W = 1, 2, 4, 8

OPPOSITE = {N: S, S: N, E: W, W: E}
DELTA = {N: (0, -1), E: (1, 0), S: (0, 1), W: (-1, 0)}
DIR_CHAR = {N: "N", E: "E", S: "S", W: "W"}

ALL_WALLS = 15


class MazeGenerator:
    def __init__(
        self,
        width: int,
        height: int,
        entry: Tuple[int, int],
        exit_point: Tuple[int, int],
        perfect: bool = True,
        seed: Optional[int] = None,
    ) -> None:
        self.width = width
        self.height = height
        self.entry = entry
        self.exit_point = exit_point
        self.perfect = perfect

        self.grid: List[List[int]] = []
        self.solution: List[str] = []

        self._rng = random.Random(seed)
        self._pattern_cells: Set[Tuple[int, int]] = set()

    # -------------------------
    # PUBLIC API
    # -------------------------
    def get_pattern_cells(self) -> Set[Tuple[int, int]]:
        return set(self._pattern_cells)

    def generate(self) -> None:
        self._pattern_cells.clear()

        self._init_grid()
        self._place_42()

        if self.entry in self._pattern_cells or self.exit_point in self._pattern_cells:
            raise ValueError("ENTRY or EXIT cannot be inside the 42 pattern")

        self._dfs()

        if not self.perfect:
            self._break_walls()

        self.solution = self._bfs()

    # -------------------------
    # GRID
    # -------------------------
    def _init_grid(self) -> None:
        self.grid = [[ALL_WALLS for _ in range(self.width)] for _ in range(self.height)]

    # -------------------------
    # PATTERN (STRICT BLOCK)
    # -------------------------
    def _block(self, x: int, y: int) -> None:
        self._pattern_cells.add((x, y))

    def _place_42(self) -> None:
        # If too small → disable pattern cleanly
        if self.width < 11 or self.height < 9:
            return

        coords_4 = [
            (0, 0),         (2, 0),
            (0, 1),         (2, 1),
            (0, 2), (1, 2), (2, 2),
                            (2, 3),
                            (2, 4)
        ]

        coords_2 = [
            (0, 0), (1, 0), (2, 0),
                            (2, 1),
            (0, 2), (1, 2), (2, 2),
            (0, 3),
            (0, 4), (1, 4), (2, 4)
        ]

        sx = (self.width - 7) // 2
        sy = (self.height - 5) // 2

        for dx, dy in coords_4:
            self._block(sx + dx, sy + dy)

        for dx, dy in coords_2:
            self._block(sx + 4 + dx, sy + dy)

    def _is_pattern(self, x: int, y: int) -> bool:
        return (x, y) in self._pattern_cells

    # -------------------------
    # DFS (RESPECT PATTERN)
    # -------------------------
    def _dfs(self) -> None:
        visited = [[False] * self.width for _ in range(self.height)]

        for x, y in self._pattern_cells:
            visited[y][x] = True

        sx, sy = self.entry
        stack = [(sy, sx)]
        visited[sy][sx] = True

        while stack:
            r, c = stack[-1]
            neighbors = []

            for d, (dx, dy) in DELTA.items():
                nr, nc = r + dy, c + dx

                if 0 <= nr < self.height and 0 <= nc < self.width:
                    if visited[nr][nc]:
                        continue

                    # 🚨 CRITICAL: never enter pattern
                    if self._is_pattern(nc, nr):
                        continue

                    neighbors.append((d, nr, nc))

            if neighbors:
                d, nr, nc = self._rng.choice(neighbors)

                self.grid[r][c] &= ~d
                self.grid[nr][nc] &= ~OPPOSITE[d]

                visited[nr][nc] = True
                stack.append((nr, nc))
            else:
                stack.pop()

    # -------------------------
    # NON PERFECT (SAFE BREAK)
    # -------------------------
    def _break_walls(self, prob: float = 0.1) -> None:
        for r in range(self.height):
            for c in range(self.width):
                if self._is_pattern(c, r):
                    continue

                for d, (dx, dy) in DELTA.items():
                    nr, nc = r + dy, c + dx

                    if 0 <= nr < self.height and 0 <= nc < self.width:
                        if self._is_pattern(nc, nr):
                            continue

                        if self._rng.random() < prob:
                            self.grid[r][c] &= ~d
                            self.grid[nr][nc] &= ~OPPOSITE[d]

    # -------------------------
    # BFS (PURE LOGIC ONLY)
    # -------------------------
    def _bfs(self) -> List[str]:
        sx, sy = self.entry
        ex, ey = self.exit_point

        queue = deque([(sy, sx, [])])
        visited = [[False] * self.width for _ in range(self.height)]
        visited[sy][sx] = True

        while queue:
            r, c, path = queue.popleft()

            if (c, r) == (ex, ey):
                return path

            for d, (dx, dy) in DELTA.items():
                nr, nc = r + dy, c + dx

                if 0 <= nr < self.height and 0 <= nc < self.width:
                    if self.grid[r][c] & d:
                        continue

                    if not visited[nr][nc]:
                        visited[nr][nc] = True
                        queue.append((nr, nc, path + [DIR_CHAR[d]]))

        return []

    # -------------------------
    # FILE OUTPUT (MANDATORY)
    # -------------------------
    def write_to_file(self, filename: str) -> None:
        with open(filename, "w") as f:
            # Dimensions (keep as decimal unless subject says otherwise)
            f.write(f"{self.width} {self.height}\n")

            # Grid in HEX (no spaces)
            for row in self.grid:
                hex_row = "".join(format(cell, "x") for cell in row)
                f.write(hex_row + "\n")

            # Solution
            f.write("SOLUTION\n")
            f.write("".join(self.solution) + "\n")

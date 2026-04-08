import os
import time
from typing import List, Tuple, Optional

RESET = "\033[0m"


# =========================
# UTILITIES
# =========================

def clear() -> None:
    """Clear terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def build_path_coords(gen) -> List[Tuple[int, int]]:
    """Convert solution directions into coordinates."""
    coords = []
    x, y = gen.entry
    coords.append((x, y))

    for d in gen.solution:
        if d == "N":
            dx, dy = 0, -1
        elif d == "E":
            dx, dy = 1, 0
        elif d == "S":
            dx, dy = 0, 1
        elif d == "W":
            dx, dy = -1, 0
        else:
            continue  # defensive safety

        x += dx
        y += dy
        coords.append((x, y))

    return coords


# =========================
# RENDERING
# =========================

def render(
    gen,
    path_coords: Optional[List[Tuple[int, int]]] = None,
    color: str = "\033[93m",
    show_pattern: bool = True,
) -> None:
    grid = gen.grid
    h, w = gen.height, gen.width
    entry, exit_ = gen.entry, gen.exit_point

    path_set = set(path_coords) if path_coords else set()
    pattern_cells = gen.get_pattern_cells()

    # Top border
    print(color + "╔" + RESET + (color + "═══╦" + RESET) * (w - 1) + color + "═══╗" + RESET)

    for y in range(h):
        line_cells = color + "║" + RESET
        line_walls = color + "╠" + RESET

        for x in range(w):
            cell = grid[y][x]

            # Priority: entry/exit > path > pattern > empty
            if (x, y) == entry:
                content = "🟡 "
            elif (x, y) == exit_:
                content = "👻 "
            elif (x, y) in path_set:
                content = " ⬢ "
            elif show_pattern and (x, y) in pattern_cells:
                content = "⚡ "
            else:
                content = "   "

            line_cells += content

            # East wall
            if cell & 2:
                line_cells += color + "║" + RESET
            else:
                line_cells += " "

            # South wall
            if cell & 4:
                line_walls += color + "═══" + RESET
            else:
                line_walls += "   "

            if x < w - 1:
                line_walls += color + "╬" + RESET
            else:
                line_walls += color + "╣" + RESET

        print(line_cells)

        if y != h - 1:
            print(line_walls)

    # Bottom border
    print(color + "╚" + RESET + (color + "═══╩" + RESET) * (w - 1) + color + "═══╝" + RESET)


# =========================
# ANIMATION
# =========================

def animate(
    gen,
    color: str,
    show_pattern: bool = True,
    delay: float = 0.1,
) -> None:
    """Animate path progressively."""
    coords = build_path_coords(gen)
    growing: List[Tuple[int, int]] = []

    for step in coords:
        try:
            growing.append(step)
            clear()
            print("PRESS CTRL+C TO RETURN TO MENU\n")
            render(gen, growing, color, show_pattern)
            time.sleep(delay)
        except KeyboardInterrupt:
            break

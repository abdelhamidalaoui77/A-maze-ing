# import random


# class Cell:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
#         self.visited = False
#         self.walls = {
#             "N": True,
#             "E": True,
#             "S": True,
#             "W": True
#         }


# def create_grid(width, height):
#     grid = []

#     for y in range(height):
#         row = []
#         for x in range(width):
#             row.append(Cell(x, y))
#         grid.append(row)

#     return grid


# def get_neighbors(cell, grid):
#     neighbors = {}
#     width = len(grid[0])
#     height = len(grid)

#     x, y = cell.x, cell.y
#     if y > 0:
#         neighbors["N"] = grid[y - 1][x]
#     if x < width - 1:
#         neighbors["E"] = grid[y][x + 1]
#     if y < height - 1:
#         neighbors["S"] = grid[y - 1][x]
#     if x > 0:
#         neighbors["W"] = grid[y][x - 1]

#     return neighbors


# OPPOSITE = {
#     "N": "S",
#     "E": "W",
#     "S": "N",
#     "W": "E"
# }


# def remove_wall(cell, neighbor, direction):
#     cell.walls[direction] = False
#     neighbor.walls[OPPOSITE[direction]] = False


# def get_uninvisted_neighbor(cell, grid):
#     neighbors = get_neighbors(cell, grid)

#     unvisited_neighbors = {}
#     for direction in neighbors:
#         neighbor = neighbors[direction]
#         if not neighbor.visited:
#             unvisited_neighbors[direction] = neighbor

#     return unvisited_neighbors


# def dfs_algo(cell, grid):
#     unvisited = get_uninvisted_neighbor(cell, grid)

#     if not unvisited:
#         return None

#     direction = random.choice(list(unvisited.keys()))
#     neighbor = unvisited[direction]

#     remove_wall(cell, neighbor, direction)
#     neighbor.visited = True

#     return neighbor


# def generate_maze(grid, start):
#     stack = []

#     start.visited = True
#     stack.append(start)

#     while stack:
#         # print("Stack: ", [(c.x, c.y) for c in stack])
#         current = stack[-1]

#         next_cell = dfs_algo(current, grid)
#         if next_cell:
#             stack.append(next_cell)
#         else:
#             stack.pop()


# def all_cells_visited(grid):
#     for row in grid:
#         for cell in row:
#             if not cell.visited:
#                 return False
#     return True


# def is_3x3_open(grid, x, y):
#     for dy in range(3):
#         for dx in range(3):
#             cell = grid[dy + y][dx + x]

#             if dx < 2 and cell.walls["E"]:
#                 return False
#             if dy < 2 and cell.walls["N"]:
#                 return False

#     return True


# def has_3x3_open(grid):
#     height = len(grid)
#     width = len(grid[0])

#     for y in range(height - 2):
#         for x in range(width - 2):
#             if is_3x3_open(grid, x, y):
#                 return True
#     return False


# def is_fully_closed(cell):
#     return all(cell.walls.values())


# def draw_4(grid, start_x, start_y):
#     pass


# def draw_2(grid, start_x, start_y):
#     pass


# def drawing_42_pattern(grid):
#     height = len(grid)
#     width = len(grid[0])

#     pattern_width = 7
#     pattern_height = 5

#     if width < 11 or height < 9:
#         print("Error: maze to small for 42 pattern")
#         return False

#     start_x = (width - pattern_width) // 2
#     start_y = (height - pattern_height) // 2

#     draw_4(grid, start_x, start_y)
#     draw_2(grid, start_x + 4, start_y)
#     return True


# grid = create_grid(11, 9)

# for row in grid:
#     # print(row)
#     print([f"{c.x}, {c.y}" for c in row])

# # cell = grid[2][2]
# # cell.visited = True
# # neighbor = get_neighbors(cell, grid)
# # for dir, nei in neighbor.items():
# #     print([f"{dir}: ({nei.x}, {nei.y})"])

# # print(cell.walls["N"] = True)
# # print()
# # neighbor = grid[1][2]
# # remove_wall(cell, neighbor, "W")
# # print(cell.walls["N"] = True)
# # print()
# # print(neighbor.walls)


# # cell2 = grid[2][1]
# # cell2.visited = True
# # for raw in grid:
# #     for cell in raw:
# #         print(f"{cell.walls["N"] = True}")
# #          print(cell.visited)


# # unvisited = get_uninvisted_neighbor(cell, grid)

# # for dir, nei in unvisited.items():
# #     print(f"{dir}: ({nei.x}, {nei.y})")

# cell = grid[0][0]
# neighbor = grid[0][1]
# start = grid[0][0]

# # for row in grid:
# #     for cell in row:
# #         print(f"({cell.x}, {cell.y}: {cell.visited})")

# check = is_fully_closed(cell)
# print(f"check: {check}")
# generate_maze(grid, start)
# check = is_fully_closed(cell)
# print(f"\ncheck: {check}")

# cell.walls["N"] = True
# cell.walls["E"] = True
# cell.walls["S"] = False
# cell.walls["W"] = True

# check = is_fully_closed(cell)
# print(f"\ncheck: {check}")

# if drawing_42_pattern(grid):
#     print("maze is good for drawing the pattern")
# # for row in grid:
# #     for cell in row:
# # print(f"({cell.x},{cell.y}: {cell.visited}){cell.walls["N"]=True}")



import random

class Cell:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.visited = False
        self.walls = {
            "N": True,
            "E": True,
            "S": True,
            "W": True
        }


def create_grid(width, height):
    grid = []

    for y in range(height):
        row = []
        for x in range(width):
            row.append(Cell(x, y))
        grid.append(row)
    
    return grid



def get_neighbors(cell, grid):
    neighbors = {}
    width = len(grid[0])
    height = len(grid)

    x, y = cell.x, cell.y
    if y > 0:
        neighbors["N"] = grid[y - 1][x]
    if x < width - 1:
        neighbors["E"] = grid[y][x + 1]
    if y < height - 1:
        neighbors["S"] = grid[y - 1][x]
    if x > 0:
        neighbors["W"] = grid[y][x - 1]

    return neighbors


OPPOSITE = {
    "N" : "S",
    "E" : "W",
    "S" : "N",
    "W" : "E"
}

def remove_wall(cell, neighbor, direction):
    cell.walls[direction] = False
    neighbor.walls[OPPOSITE[direction]] = False


def get_uninvisted_neighbor(cell, grid):
    neighbors = get_neighbors(cell, grid)

    unvisited_neighbors = {}
    for direction in neighbors:
        neighbor = neighbors[direction]
        if not neighbor.visited:
            unvisited_neighbors[direction] = neighbor
    
    return unvisited_neighbors


def dfs_algo(cell, grid):
    unvisited = get_uninvisted_neighbor(cell, grid)

    if not unvisited:
        return None
    
    direction = random.choice(list(unvisited.keys()))
    neighbor = unvisited[direction]

    remove_wall(cell, neighbor, direction)
    neighbor.visited = True

    return neighbor


def generate_maze(grid, start):
    stack = []

    start.visited = True
    stack.append(start)

    while stack:
        # print(f"Stack: ", [(c.x, c.y) for c in stack])
        current = stack[-1]

        next_cell = dfs_algo(current, grid)
        if next_cell:
            stack.append(next_cell)
        else:
            stack.pop()


def all_cells_visited(grid):
    for row in grid:
        for cell in row:
            if not cell.visited:
                return False
    return True


def has_3x3_open(self, grid):
    height = self.height
    width = self.width

    for y in range(height - 2):
        for x in range(width - 2):
            if self.is_3x3_open(grid, x, y):
                return True
    return False

def is_3x3_open(self, grid, x, y):
    for dy in range(3):
        for dx in range(3):
            cell = grid[dy + y][dx + x]

            if dx < 2 and cell.walls["E"]:
                return False
            if dy < 2 and cell.walls["N"]:
                return False
    return True

def is_fully_closed(self, cell):
    return all(cell.walls.values())


def drawning_4(grid, x, y):
    cordinates = [
        (0, 0),
        (0, 1),
        (0, 2), (1, 2), (2, 2),
                        (2, 3),
                        (2, 4)
    ]

    for dx, dy in cordinates:
        close_cell(grid, x + dx, y + dy )


def drawning_2(grid, x, y):
    cordinates = [
        (0, 0), (1, 0), (2, 0),
                        (2, 1),
        (0, 2), (1, 2), (2, 2),
        (0, 3),
        (0, 4), (1, 4), (2, 4)
    ]
    for dx, dy in cordinates:
        close_cell(grid, dx + x, dy + y)



def drawning_42_pattern(grid):
    height = len(grid)
    width = len(grid[0])

    pattern_width = 7
    pattern_height = 5

    if width < 11 or height < 9:
        print("Error: maze too small for 42 pattern")
        return False
    
    start_x = (width - pattern_width) // 2
    start_y = (height - pattern_height) // 2

    drawning_4(grid, start_x, start_y)
    drawning_2(grid, start_x + 4, start_y)

    return True


WALL_BITS = {
    "N": 1,
    "E": 2,
    "S": 4,
    "W": 8
}

def encoded_cell(cell):
    value = 0

    for direction, bit in WALL_BITS.items():
        if cell.walls[direction]:
            value |= bit
    return value


def encode_grid(grid):
    lines = []

    for row in grid:
        line = ""
        for cell in row:
            encoded = encoded_cell(cell)
            line += format(encoded, "X")
        lines.append(line)
    return lines


def write_maze(file, grid):
    lines = encode_grid(grid)
    for line in lines:
        file.write(line + "\n")


def write_entry_exit(file, entry, exit_):
    file.write(f"{entry[0]}, {entry[1]}\n")
    file.write(f"{exit_[0]}, {exit_[1]}")

def write_output(filename, grid, entry, exit_, path):
    with open(filename, "w") as file:
        write_maze(file, grid)
        file.write("\n")
        write_entry_exit(file, entry, exit_)
        file.write("".join(path) + "\n")

grid = create_grid(20, 15)

for row in grid:
    # print(row)
    print([f"{c.x}, {c.y}" for c in row])

# cell = grid[2][2]
# cell.visited = True
# neighbor = get_neighbors(cell, grid)
# for dir, nei in neighbor.items():
#     print([f"{dir}: ({nei.x}, {nei.y})"])

# print(cell.walls)
# print()
# neighbor = grid[1][2]
# remove_wall(cell, neighbor, "W")
# print(cell.walls)
# print()
# print(neighbor.walls)


# cell2 = grid[2][1]
# cell2.visited = True
# for raw in grid:
#     for cell in raw:
#         # print(f"{cell.walls}")
#         print(cell.visited)

# unvisited = get_uninvisted_neighbor(cell, grid)

# for dir, nei in unvisited.items():
#     print(f"{dir}: ({nei.x}, {nei.y})")

cell =grid[0][0]
neighbor = grid[0][1]
start = grid[0][0]

# for row in grid:
#     for cell in row:
#         print(f"({cell.x}, {cell.y}: {cell.visited})")

generate_maze(grid, start)

path = ["E", "S", "E", "E", "N", "E", "S", "W"]
write_output("test.txt", grid, (0, 0), (19, 14), path)
# for row in grid:
#     for cell in row:
#         print(f"({cell.x}, {cell.y}: {cell.visited}) {cell.walls}")
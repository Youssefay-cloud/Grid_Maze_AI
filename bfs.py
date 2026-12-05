#!/usr/bin/env python

# bfs.py 

from maze import get_valid_neighbors

def find_symbol(grid, target):
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == target:
                return (r, c)
    return None

# def get_neighbors(grid, pos):
#     r, c = pos
#     rows = len(grid)
#     cols = len(grid[0])
#     directions = [(-1,0), (1,0), (0,-1), (0,1)] # up, down, left , right
#     neighbors = []
#
#     for dr, dc in directions:
#         nr, nc = r + dr, c + dc 
#         # Check inside grid bounds and not a wall
#         if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#":
#             neighbors.append((nr,nc))
#
#     return neighbors
#

def bfs(grid, start, goal):

    if start is None or goal is None:
        return None, 0

    if start == goal:
        return [start], 1

    queue = [(start, [start])]
    visited = {start} # Set is more efficient O(1) , Instead of list that uses O(n)

    while queue:
        current, path = queue.pop(0) # Take oldest item (FIFO)

        if current == goal:
            return path, len(visited)

        for nxt in get_valid_neighbors(grid, current):
            if nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, path + [nxt]))

    return None, len(visited)  # No path found 


if __name__ == "__main__":
    sample_grid = [
            ["S", ".", "#", "."],
            [".", ".", "#", "."],
            ["#", ".", ".", "G"],
        ]

    start = find_symbol(sample_grid, "S")
    goal = find_symbol(sample_grid, "G")
    result, visited_count= bfs(sample_grid, start , goal)

    print("Start:", start)
    print("Goal:", goal)
    print("Shortest path:", result)
    print("Visited cells:", visited_count)




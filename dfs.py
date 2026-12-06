#!/usr/bin/env python

# dfs.py

from maze import get_valid_neighbors


def find_symbol(grid, target):
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == target:
                return (r, c)
    return None


def dfs(grid, start, goal):

    if start is None or goal is None:
        return None, 0

    if start == goal:
        return [start], 1

    stack = [(start, [start])]
    visited = {start}  # Set is more efficient O(1), Instead of list that uses O(n)

    while stack:
        current, path = stack.pop()  # Take newest item (LIFO)

        if current == goal:
            return path, len(visited)

        for nxt in get_valid_neighbors(grid, current):
            if nxt not in visited:
                visited.add(nxt)
                stack.append((nxt, path + [nxt]))

    return None, len(visited)  # No path found


if __name__ == "__main__":
    sample_grid = [
            ["S", ".", "#", "."],
            [".", ".", "#", "."],
            ["#", ".", ".", "G"],
        ]

    start = find_symbol(sample_grid, "S")
    goal = find_symbol(sample_grid, "G")
    result, visited_count = dfs(sample_grid, start, goal)

    print("Start:", start)
    print("Goal:", goal)
    print("Path:", result)
    print("Visited cells:", visited_count)

from collections import deque

def num_islands(grid):

    count = 0

    for r in range(len(grid)):
        for c in range(len(grid[0])):

            if grid[r][c] == "1":

                count += 1

                queue = deque()
                queue.append((r, c))

                grid[r][c] = "0"

                while queue:

                    x, y = queue.popleft()

                    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

                    for dx, dy in directions:

                        nx = x + dx
                        ny = y + dy

                        if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]) and grid[nx][ny] == "1":

                            grid[nx][ny] = "0"
                            queue.append((nx, ny))

    return count


grid = [
    ["1", "1", "0", "0", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "1", "0", "0"],
    ["0", "0", "0", "1", "1"]
]

print(num_islands(grid))
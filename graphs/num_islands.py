from collections import deque
def num_islands(grid):
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                bfs(grid, r, c, rows, cols)
                count += 1
    return count
def bfs(grid, r, c, rows, cols):
    q = deque([(r, c)])
    grid[r][c] = '0'
    while q:
        row, col = q.popleft()
        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
            nr, nc = row+dr, col+dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == '1':
                grid[nr][nc] = '0'
                q.append((nr, nc))

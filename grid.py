import numpy as np
import math
from config import ROWS, COLS   

def is_valid(x, y, grid):
    return 0 <= x < ROWS and 0 <= y < COLS and grid[x][y] == 0

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def get_risk(x, y, grid, risk_weight):
    if not is_valid(x, y, grid):
        return 999
    risk = 0.0
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            if dx == 0 and dy == 0: continue
            nx, ny = x + dx, y + dy
            if 0 <= nx < ROWS and 0 <= ny < COLS and grid[nx][ny] == 1:
                dist = math.sqrt(dx*dx + dy*dy)
                risk += risk_weight * math.exp(-dist)
    return risk

def safety_margin(path, grid):
    if not path: return 0
    min_dist = float('inf')
    obstacles = np.argwhere(grid == 1)
    if len(obstacles) == 0: return 99
    for x, y in path:
        dists = np.abs(obstacles[:,0] - x) + np.abs(obstacles[:,1] - y)
        valid = dists[dists > 0]
        if len(valid) > 0:
            min_dist = min(min_dist, valid.min())
    return int(min_dist)

def create_map(map_id):
    g = np.zeros((ROWS, COLS), dtype=int)
    if map_id == 1:
        for i in range(5, 15): g[i][10] = 1
        for j in range(3, 10): g[12][j] = 1
        for i in range(3, 8):  g[i][5] = 1
    elif map_id == 2:
        for i in range(4, 8): g[i][8] = 1
        for i in range(12, 16): g[i][8] = 1
        for j in range(8, 15): 
            g[4][j] = 1
            g[15][j] = 1
        g[9][11] = 1; g[9][12] = 1; g[10][13] = 1; g[6][12] = 1
    elif map_id == 3:
        np.random.seed(42)
        for i in range(4, 16):
            for j in range(4, 16):
                if np.random.rand() < 0.35:
                    g[i][j] = 1
    return g
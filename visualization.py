import matplotlib.pyplot as plt
import numpy as np
import re
import os

from config import ROWS, COLS, START, GOAL
from grid import get_risk

def plot_and_save(grid, path, title, map_id, script_dir):
    fig, ax = plt.subplots(1, 2, figsize=(13, 6))
    
    risk_map = np.zeros((ROWS, COLS))
    for i in range(ROWS):
        for j in range(COLS):
            if grid[i,j] == 0:
                risk_map[i,j] = get_risk(i, j, grid, 8)
    
    if risk_map.max() > 0:
        risk_map = risk_map / risk_map.max() * 1.0

    ax[0].imshow(grid, cmap='binary', origin='upper', alpha=1.0)
    im = ax[0].imshow(risk_map, cmap='Reds', origin='upper', alpha=0.6, vmin=0, vmax=1)
    plt.colorbar(im, ax=ax[0], fraction=0.046, pad=0.04, label='Risk Level')
    
    if path:
        p = np.array(path)
        ax[0].plot(p[:,1], p[:,0], 'b-', linewidth=3, label='Path')
        ax[0].plot(START[1], START[0], 'go', markersize=12, label='Start')
        ax[0].plot(GOAL[1], GOAL[0], 'ro', markersize=12, label='Goal')
    
    ax[0].set_title(title)
    ax[0].legend()
    
    ax[1].imshow(grid, cmap='binary', origin='upper')
    ax[1].set_title("Obstacle Map")
    
    plt.tight_layout()
    
 
    safe_title = re.sub(r'[^a-zA-Z0-9_-]', '', title.replace(' ', '_').replace('*', 'Star'))
    filename = f"map{map_id}_{safe_title}.png"
    plt.savefig(os.path.join(script_dir, filename), dpi=180, bbox_inches='tight')
    plt.close()

def create_tradeoff_plot(results, script_dir):
    plt.figure(figsize=(12, 6))
    x = range(len(results))
    lengths = [r['Path_Length'] for r in results]
    labels = [f"M{r['Map']}\n{r['Algorithm']}" for r in results]
    
    plt.bar(x, lengths)
    plt.xticks(x, labels, rotation=45, ha='right')
    plt.ylabel('Path Length')
    plt.title('Algorithm Comparison: Path Length by Map')
    plt.grid(True, axis='y')
    plt.tight_layout()
    plt.savefig(os.path.join(script_dir, "algorithm_comparison.png"), dpi=200, bbox_inches='tight')
    plt.close()
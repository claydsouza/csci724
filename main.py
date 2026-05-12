import os
from config import ROWS, COLS, START, GOAL
from grid import create_map, safety_margin
from algorithms import a_star, dijkstra, greedy_best_first
from visualization import plot_and_save, create_tradeoff_plot

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    print(f"Script directory: {script_dir}\n")
    
    print("=== RISK-AWARE A* + COMPARISONS EXPERIMENTS ===\n")
    results = []
    baseline_length = {}
    
    for map_id in [1, 2, 3]:
        grid = create_map(map_id)
        print(f"Map {map_id}:")
        
        algos = [
            ("Standard A*", lambda g: a_star(g, 0)),
            ("Risk-Aware (8)", lambda g: a_star(g, 8)),
            ("Risk-Aware (15)", lambda g: a_star(g, 15)),
            ("Dijkstra", dijkstra),
            ("Greedy Best-First", greedy_best_first)
        ]
        
        for name, func in algos:
            path, cost, nodes = func(grid)
            safety = safety_margin(path, grid) if path else 0
            
            percent_increase = ""
            if "Standard" in name or "Dijkstra" in name:
                baseline_length[map_id] = cost
            else:
                if baseline_length.get(map_id, 0) > 0:
                    pct = (cost - baseline_length[map_id]) / baseline_length[map_id] * 100
                    percent_increase = f" (+{pct:.1f}%)"
            
            print(f"  {name:20} → Length={cost:5.2f}{percent_increase} | Nodes={nodes:3d} | Safety={safety}")
            
            results.append({
                'Map': map_id,
                'Algorithm': name,
                'Path_Length': cost,
                'Nodes_Expanded': nodes,
                'Safety_Margin': safety
            })
            
            if path:
                plot_and_save(grid, path, name, map_id, script_dir)
    
    print("\n=== SUMMARY TABLE ===")
    for r in results:
        print(r)
    
    create_tradeoff_plot(results, script_dir)

if __name__ == "__main__":
    main()
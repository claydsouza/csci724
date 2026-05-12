import heapq
import math
from collections import defaultdict
from grid import heuristic, get_risk, is_valid
from config import START, GOAL

def general_search(grid, risk_weight=0, use_heuristic=True, use_risk=True, greedy_mode=False):
    open_set = []
    heapq.heappush(open_set, (0, START))
    came_from = {}
    g_score = defaultdict(lambda: float('inf'))
    g_score[START] = 0
    f_score = defaultdict(lambda: float('inf'))
    f_score[START] = heuristic(START, GOAL)
    nodes_expanded = 0
    
    while open_set:
        _, current = heapq.heappop(open_set)
        nodes_expanded += 1
        if current == GOAL:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(START)
            path.reverse()
            return path, g_score[GOAL], nodes_expanded
        
        for dx, dy in [(-1,0),(1,0),(0,-1),(0,1),(-1,-1),(-1,1),(1,-1),(1,1)]:
            neighbor = (current[0] + dx, current[1] + dy)
            if not is_valid(*neighbor, grid):
                continue
                
            move_cost = math.sqrt(2) if dx != 0 and dy != 0 else 1.0
            tentative_g = g_score[current] + move_cost
            risk = get_risk(*neighbor, grid, risk_weight) if use_risk else 0
            h = heuristic(neighbor, GOAL) if use_heuristic else 0
            
            if greedy_mode:
                tentative_f = h
            else:
                tentative_f = tentative_g + h + risk
            
            if tentative_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f_score[neighbor] = tentative_f
                heapq.heappush(open_set, (tentative_f, neighbor))
    return None, None, nodes_expanded

def a_star(grid, risk_weight=0):
    return general_search(grid, risk_weight=risk_weight, use_heuristic=True, use_risk=True)

def dijkstra(grid):
    return general_search(grid, risk_weight=0, use_heuristic=False, use_risk=False)

def greedy_best_first(grid):
    return general_search(grid, risk_weight=0, use_heuristic=True, use_risk=False, greedy_mode=True)
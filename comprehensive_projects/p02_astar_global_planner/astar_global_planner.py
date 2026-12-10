# Intelligent Robotics: From Fundamentals to AI Applications
# Program (P-2) — تخطيط المسار العالمي بخوارزمية A*
import heapq
def a_star_search(grid, start, goal):
    open_set = [(0, start)]
    came_from = {}
    g_score = {start: 0}
    while open_set:
        curr_cost, curr = heapq.heappop(open_set)
        if curr == goal: break
        # Expand 8-neighbors and calculate f_score = g + h
    return came_from

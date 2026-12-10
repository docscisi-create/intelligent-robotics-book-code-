#!/usr/bin/env python3
# Intelligent Robotics: From Fundamentals to AI Applications
# Program (3-1) — تنفيذ خوارزمية A* الكاملة لبحث المسارات على شبكة ثنائية الأبعاد مع عوائق باستخدام لغة Python
import heapq
import math

class AStarPlanner:
    def __init__(self, grid, start, goal):
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0])
        self.start = start
        self.goal = goal

    def heuristic(self, node):
        # المسافة الإقليدية كدالة هيوريستية مقبولة
        return math.hypot(node[0] - self.goal[0], node[1] - self.goal[1])

    def solve(self):
        # قائمة الانتظار الأولوية: (f_score, node)
        open_set = []
        heapq.heappush(open_set, (self.heuristic(self.start), self.start))

        came_from = {}
        g_score = { (r, c): float('inf') for r in range(self.rows) for c in range(self.cols) }
        g_score[self.start] = 0.0

        # الجيران المتاحون (8 اتجاهات)
        directions = [(-1,0), (1,0), (0,-1), (0,1), (-1,-1), (-1,1), (1,-1), (1,1)]

        while open_set:
            current_f, current = heapq.heappop(open_set)

            if current == self.goal:
                # إعادة بناء المسار
                path = []
                while current in came_from:
                    path.append(current)
                    current = came_from[current]
                path.append(self.start)
                return path[::-1]

            for dr, dc in directions:
                neighbor = (current[0] + dr, current[1] + dc)

                # التحقق من الحدود والعوائق (1 تعني عائق)
                if 0 <= neighbor[0] < self.rows and 0 <= neighbor[1] < self.cols:
                    if self.grid[neighbor[0]][neighbor[1]] == 1:
                        continue

                    move_cost = 1.414 if (dr != 0 and dc != 0) else 1.0
                    tentative_g = g_score[current] + move_cost

                    if tentative_g < g_score[neighbor]:
                        came_from[neighbor] = current
                        g_score[neighbor] = tentative_g
                        f_score = tentative_g + self.heuristic(neighbor)
                        heapq.heappush(open_set, (f_score, neighbor))

        return None # لا يوجد مسار مجاز

if __name__ == '__main__':
    # خريطة شبكية ثنائية الأبعاد (0: فارغ، 1: عائق)
    grid_map = [
        [0, 0, 0, 0, 0],
        [1, 1, 0, 1, 0],
        [0, 0, 0, 1, 0],
        [0, 1, 0, 0, 0]
    ]
    start_pos = (0, 0)
    goal_pos = (3, 4)

    planner = AStarPlanner(grid_map, start_pos, goal_pos)
    path = planner.solve()
    print(f"المسار الأمثل المكتشف بواسطة A*: {path}")

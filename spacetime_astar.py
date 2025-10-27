import heapq

class SpaceTimeAStar:
    def __init__(self, environment):
        self.env = environment
    
    def manhattan_distance(self, pos1, pos2):
        return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])
    
    def find_path(self, start, goal, other_robot_path=None, max_time=50):
        """Find path avoiding another robot's planned path"""
        print(f"Space-Time A*: Finding path from {start} to {goal}")
        
        if other_robot_path is None:
            other_robot_path = []
        
        # Priority queue: (f_score, (x, y, t))
        open_set = []
        heapq.heappush(open_set, (0, (start[0], start[1], 0)))
        
        came_from = {}
        g_score = {(start[0], start[1], 0): 0}
        
        while open_set:
            current_f, current_node = heapq.heappop(open_set)
            x, y, t = current_node
            
            # Reached goal?
            if (x, y) == goal:
                print(f"Path found at timestep {t}!")
                return self.reconstruct_path(came_from, current_node)
            
            # Don't search too far in time
            if t >= max_time:
                continue
            
            # Get neighbors at next timestep
            for nx, ny in self.env.get_neighbors(x, y):
                next_node = (nx, ny, t + 1)
                
                # Check if other robot will be here
                if self.collides_with_other(nx, ny, t + 1, x, y, other_robot_path):
                    continue
                
                tentative_g = g_score[current_node] + 1
                
                if next_node not in g_score or tentative_g < g_score[next_node]:
                    came_from[next_node] = current_node
                    g_score[next_node] = tentative_g
                    f_score = tentative_g + self.manhattan_distance((nx, ny), goal)
                    heapq.heappush(open_set, (f_score, next_node))
        
        print("No path found!")
        return None
    
    def find_path_with_constraints(self, start, goal, forbidden, other_paths=None, max_time=50):
        """
        Find path avoiding forbidden (position, time) pairs AND other robots' paths
        
        Args:
            start: Starting position (x, y)
            goal: Goal position (x, y)
            forbidden: Set of ((x, y), timestep) tuples to avoid
            other_paths: Dict of {robot_id: path} for other robots to avoid
            max_time: Maximum planning horizon
        """
        if other_paths is None:
            other_paths = {}
        
        import heapq
        
        open_set = []
        heapq.heappush(open_set, (0, (start[0], start[1], 0)))
        
        came_from = {}
        g_score = {(start[0], start[1], 0): 0}
        
        while open_set:
            current_f, current_node = heapq.heappop(open_set)
            x, y, t = current_node
            
            # Reached goal?
            if (x, y) == goal:
                return self.reconstruct_path(came_from, current_node)
            
            # Time limit
            if t >= max_time:
                continue
            
            # Get neighbors + wait action
            neighbors = self.env.get_neighbors(x, y) + [(x, y)]
            
            for nx, ny in neighbors:
                next_node = (nx, ny, t + 1)
                
                # Check if this violates a constraint
                if ((nx, ny), t + 1) in forbidden:
                    continue
                
                # Check against ALL other robots' paths
                collision = False
                for other_robot_id, other_path in other_paths.items():
                    if self.collides_with_other(nx, ny, t + 1, x, y, other_path):
                        collision = True
                        break
                
                if collision:
                    continue
                
                tentative_g = g_score[current_node] + 1
                
                if next_node not in g_score or tentative_g < g_score[next_node]:
                    came_from[next_node] = current_node
                    g_score[next_node] = tentative_g
                    f_score = tentative_g + self.manhattan_distance((nx, ny), goal)
                    heapq.heappush(open_set, (f_score, next_node))
        
        return None
    
    
    def collides_with_other(self, x, y, t, prev_x, prev_y, other_path):
        """Check if moving to (x,y) at time t collides with other robot"""
        if not other_path or t >= len(other_path):
            return False
        
        other_pos = other_path[t]
        
        # Vertex collision (same position, same time)
        if (x, y) == other_pos:
            return True
        
        # Edge collision (swapping positions)
        if t > 0:
            other_prev = other_path[t - 1]
            if (prev_x, prev_y) == other_pos and (x, y) == other_prev:
                return True
        
        return False
    
    def reconstruct_path(self, came_from, current_node):
        """Build path from goal back to start"""
        path = [(current_node[0], current_node[1])]  # Just (x,y), drop time
        
        while current_node in came_from:
            current_node = came_from[current_node]
            path.append((current_node[0], current_node[1]))
        
        path.reverse()
        return path
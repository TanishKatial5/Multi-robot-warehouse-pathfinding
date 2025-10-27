import heapq

class PathFinder:
    def __init__(self, environment):
        self.env = environment
    
    def manhattan_distance(self, pos1, pos2):
        """Calculate Manhattan distance between two positions"""
        return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])
    
    def find_path(self, start, goal):
        """Find path from start to goal using A*"""
        print(f"Finding path from {start} to {goal}")
        
        # Priority queue: (f_score, position)
        open_set = []
        heapq.heappush(open_set, (0, start))
        
        # Track where we came from
        came_from = {}
        
        # Cost from start to each position
        g_score = {start: 0}
        
        while open_set:
            current_f, current = heapq.heappop(open_set)
            
            # Found goal!
            if current == goal:
                print("Path found!")
                return self.reconstruct_path(came_from, current)
            
            # Check all neighbors
            for neighbor in self.env.get_neighbors(current[0], current[1]):
                tentative_g = g_score[current] + 1
                
                if neighbor not in g_score or tentative_g < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f_score = tentative_g + self.manhattan_distance(neighbor, goal)
                    heapq.heappush(open_set, (f_score, neighbor))
        
        print("No path found!")
        return None
    
    def reconstruct_path(self, came_from, current):
        """Build the path by backtracking"""
        path = [current]
        while current in came_from:
            current = came_from[current]
            path.append(current)
        path.reverse()
        return path
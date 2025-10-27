"""
Sequential Planning Algorithm
Simple but fast alternative to CBS
Plans robots one at a time in priority order
"""

from spacetime_astar import SpaceTimeAStar

class SequentialPlanner:
    def __init__(self, environment):
        self.env = environment
        self.planner = SpaceTimeAStar(environment)
    
    def find_solution(self, starts, goals, max_time=100):
        """
        Plan paths sequentially (one robot at a time)
        
        Args:
            starts: Dict {robot_id: (x, y)}
            goals: Dict {robot_id: (x, y)}
            max_time: Maximum planning horizon
        
        Returns:
            Dict {robot_id: path} or None
        """
        print("Sequential Planning: Starting...")
        
        solution = {}
        robot_ids = sorted(starts.keys())  # Fixed priority order
        
        for i, robot_id in enumerate(robot_ids):
            print(f"  Planning Robot {robot_id}...")
            
            # Get all previously planned paths
            other_paths = {rid: path for rid, path in solution.items()}
            
            # Plan this robot avoiding all others
            path = self.planner.find_path(
                starts[robot_id],
                goals[robot_id],
                other_robot_path=None  # We'll pass via other mechanism
            )
            
            # If we have other paths, replan with collision avoidance
            if other_paths and path:
                # Use find_path_with_constraints with other paths
                path = self.planner.find_path_with_constraints(
                    starts[robot_id],
                    goals[robot_id],
                    forbidden=set(),  # No constraints, just avoid others
                    other_paths=other_paths,
                    max_time=max_time
                )
            
            if path is None:
                print(f"  ❌ Failed to find path for Robot {robot_id}")
                return None
            
            solution[robot_id] = path
            print(f"  ✓ Robot {robot_id}: {len(path)} steps")
        
        total_cost = sum(len(path) for path in solution.values())
        print(f"\nSequential Planning: Solution found!")
        print(f"  Total cost: {total_cost}")
        
        return solution
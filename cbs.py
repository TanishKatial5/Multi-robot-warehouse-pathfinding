import heapq
from spacetime_astar import SpaceTimeAStar

class Constraint:
    """A constraint: Robot X cannot be at position Y at time T"""
    def __init__(self, robot_id, position, timestep):
        self.robot_id = robot_id
        self.position = position
        self.timestep = timestep
    
    def __repr__(self):
        return f"R{self.robot_id} can't use {self.position} at t={self.timestep}"

class CBSNode:
    """A node in the constraint tree"""
    def __init__(self, constraints, solution, cost):
        self.constraints = constraints  # List of Constraint objects
        self.solution = solution        # Dict: robot_id -> path
        self.cost = cost                # Total path length
    
    def __lt__(self, other):
        return self.cost < other.cost

class CBS:
    def __init__(self, environment):
        self.env = environment
        self.low_level_planner = SpaceTimeAStar(environment)

    def generate_root_node(self, starts, goals):
        """Generate initial node with no constraints"""
        solution = {}
        
        # Plan each robot independently (no constraints)
        for robot_id in starts.keys():
            path = self.low_level_planner.find_path(starts[robot_id], goals[robot_id])
            if path is None:
                print(f"No path for robot {robot_id}!")
                return None
            solution[robot_id] = path
        
        # Calculate total cost
        cost = sum(len(path) for path in solution.values())
        
        return CBSNode(constraints=[], solution=solution, cost=cost)
    
    def detect_conflict(self, solution):
        """Find first conflict between any two robots"""
        robot_ids = list(solution.keys())
        
        # Check all pairs of robots
        for i in range(len(robot_ids)):
            for j in range(i + 1, len(robot_ids)):
                robot1_id = robot_ids[i]
                robot2_id = robot_ids[j]
                path1 = solution[robot1_id]
                path2 = solution[robot2_id]
                
                # Check each timestep
                max_time = max(len(path1), len(path2))
                for t in range(max_time):
                    pos1 = path1[min(t, len(path1) - 1)]
                    pos2 = path2[min(t, len(path2) - 1)]
                    
                    # Vertex conflict
                    if pos1 == pos2:
                        print(f"Conflict: R{robot1_id} & R{robot2_id} at {pos1} (t={t})")
                        return (robot1_id, robot2_id, pos1, t)
                    
                    # Edge conflict
                    if t > 0:
                        prev_pos1 = path1[min(t - 1, len(path1) - 1)]
                        prev_pos2 = path2[min(t - 1, len(path2) - 1)]
                        if pos1 == prev_pos2 and pos2 == prev_pos1:
                            print(f"Edge conflict: R{robot1_id} & R{robot2_id} swapping at t={t}")
                            return (robot1_id, robot2_id, pos1, t)
        
        return None  # No conflicts
    
    def replan_with_constraints(self, robot_id, start, goal, constraints, current_solution):
        """
        Plan path for one robot with constraints, avoiding all other robots
        
        Args:
            robot_id: ID of robot to replan
            start: Starting position
            goal: Goal position
            constraints: List of all constraints
            current_solution: Dict of current paths for all robots
        """
        # Filter constraints for this robot
        robot_constraints = [c for c in constraints if c.robot_id == robot_id]
        
        # Build forbidden set
        forbidden = set()
        for c in robot_constraints:
            forbidden.add((c.position, c.timestep))
        
        # Get all OTHER robots' paths
        other_paths = {}
        for other_id, path in current_solution.items():
            if other_id != robot_id:
                other_paths[other_id] = path
        
        # Replan with both constraints and other robots
        return self.low_level_planner.find_path_with_constraints(
            start, goal, forbidden, other_paths
        )
    
    def find_solution(self, starts, goals, max_iterations=100):
        """Find optimal collision-free paths for all robots"""
        print("CBS: Starting search...")
        
        # Generate root node
        root = self.generate_root_node(starts, goals)
        if root is None:
            return None
        
        # Priority queue (ordered by cost)
        open_set = []
        heapq.heappush(open_set, root)
        
        iterations = 0
        
        while open_set and iterations < max_iterations:
            iterations += 1
            current = heapq.heappop(open_set)
            
            # Check for conflicts
            conflict = self.detect_conflict(current.solution)
            
            if conflict is None:
                # No conflicts! Found solution!
                print(f"CBS: Solution found in {iterations} iterations!")
                print(f"Total cost: {current.cost}")
                return current.solution
            
            # Resolve conflict by creating two child nodes
            robot1_id, robot2_id, position, timestep = conflict
            
            # Child 1: Constrain robot1
            child1_constraints = current.constraints + [
                Constraint(robot1_id, position, timestep)
            ]
            child1_solution = current.solution.copy()
            new_path = self.replan_with_constraints(
                robot1_id, 
                starts[robot1_id], 
                goals[robot1_id], 
                child1_constraints,
                current.solution  # ← Add this parameter!
            )

            if new_path:
                child1_solution[robot1_id] = new_path
                child1_cost = sum(len(p) for p in child1_solution.values())
                child1 = CBSNode(child1_constraints, child1_solution, child1_cost)
                heapq.heappush(open_set, child1)
            
            # Child 2: Constrain robot2
            child2_constraints = current.constraints + [
                Constraint(robot2_id, position, timestep)
            ]
            child2_solution = current.solution.copy()
            new_path = self.replan_with_constraints(
                robot2_id, 
                starts[robot2_id], 
                goals[robot2_id], 
                child2_constraints,
                current.solution  # ← Add this parameter!
            )


            if new_path:
                child2_solution[robot2_id] = new_path
                child2_cost = sum(len(p) for p in child2_solution.values())
                child2 = CBSNode(child2_constraints, child2_solution, child2_cost)
                heapq.heappush(open_set, child2)
        
        print("CBS: No solution found!")
        return None
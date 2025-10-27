class TaskAllocator:
    def __init__(self, environment):
        self.env = environment
    
    def manhattan_distance(self, pos1, pos2):
        """Calculate distance between two positions"""
        return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])
    
    def calculate_cost(self, robot, task):
        """
        Calculate cost of assigning task to robot
        Lower cost = better assignment
        """
        robot_pos = (robot.x, robot.y)
        
        # Distance to pickup
        dist_to_pickup = self.manhattan_distance(robot_pos, task.pickup_location)
        
        # Distance from pickup to delivery
        dist_pickup_to_delivery = self.manhattan_distance(
            task.pickup_location, 
            task.delivery_location
        )
        
        total_distance = dist_to_pickup + dist_pickup_to_delivery
        
        # Battery cost (penalize if robot doesn't have enough battery)
        battery_needed = total_distance * 0.5  # 0.5% per move
        if robot.battery < battery_needed:
            return float('inf')  # Can't do this task
        
        return total_distance
    
    def assign_tasks(self, robots, tasks):
        """
        Greedy task assignment: assign closest available task to each robot
        Returns: dict {robot_id: task}
        """
        assignments = {}
        available_tasks = [t for t in tasks if not t.completed and t.assigned_robot is None]
        available_robots = [r for r in robots if r.current_task is None]
        
        print(f"\nAssigning {len(available_tasks)} tasks to {len(available_robots)} robots...")
        
        for robot in available_robots:
            if not available_tasks:
                break
            
            # Find best task for this robot
            best_task = None
            best_cost = float('inf')
            
            for task in available_tasks:
                cost = self.calculate_cost(robot, task)
                if cost < best_cost:
                    best_cost = cost
                    best_task = task
            
            if best_task:
                assignments[robot.robot_id] = best_task
                robot.assign_task(best_task)
                available_tasks.remove(best_task)
                print(f"  Robot {robot.robot_id} -> Task {best_task.task_id} (cost: {best_cost:.1f})")
        
        return assignments
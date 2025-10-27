import time

class PerformanceMetrics:
    def __init__(self):
        self.start_time = None
        self.end_time = None
        self.total_distance = 0
        self.tasks_completed = 0
        self.total_battery_used = 0
        self.collision_checks = 0
        self.planning_time = 0
    
    def start_timer(self):
        """Start timing the simulation"""
        self.start_time = time.time()
    
    def end_timer(self):
        """End timing"""
        self.end_time = time.time()
    
    def get_total_time(self):
        """Get total execution time"""
        if self.start_time and self.end_time:
            return self.end_time - self.start_time
        return 0
    
    def record_paths(self, all_paths):
        """Calculate total distance from all paths"""
        self.total_distance = sum(len(path) for path in all_paths.values())
    
    def record_robots(self, robots):
        """Track battery usage and tasks"""
        for robot in robots:
            self.total_battery_used += (100 - robot.battery)
            if robot.current_task and robot.current_task.completed:
                self.tasks_completed += 1
    
    def print_summary(self):
        """Print performance summary"""
        print("\n" + "="*50)
        print("PERFORMANCE METRICS")
        print("="*50)
        print(f"Total execution time: {self.get_total_time():.2f}s")
        print(f"Planning time: {self.planning_time:.2f}s")
        print(f"Total distance traveled: {self.total_distance} steps")
        print(f"Tasks completed: {self.tasks_completed}")
        print(f"Total battery used: {self.total_battery_used:.1f}%")
        print(f"Avg distance per robot: {self.total_distance/max(1, self.tasks_completed):.1f}")
        print("="*50)
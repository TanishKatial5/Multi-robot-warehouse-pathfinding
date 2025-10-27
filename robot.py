class Robot:
    def __init__(self, robot_id, start_x, start_y):
        self.robot_id = robot_id
        self.x = start_x
        self.y = start_y
        self.battery = 100.0
        self.current_task = None
        print(f"Robot {robot_id} created at ({start_x}, {start_y})")
    
    def get_position(self):
        return (self.x, self.y)
    
    def move_to(self, new_x, new_y):
        """Move robot to new position and drain battery"""
        self.x = new_x
        self.y = new_y
        self.battery -= 0.5  # Each move costs 0.5% battery
        # print(f"Robot {self.robot_id} moved to ({self.x}, {self.y}), battery: {self.battery:.1f}%")

    def assign_task(self, task):
        """Assign a task to this robot"""
        self.current_task = task
        task.assigned_robot = self.robot_id
        print(f"Robot {self.robot_id} assigned {task}")
    
    def complete_task(self):
        """Mark current task as complete"""
        if self.current_task:
            self.current_task.completed = True
            print(f"Robot {self.robot_id} completed {self.current_task}")
            self.current_task = None

    def needs_charging(self):
        """Check if robot needs to charge"""
        return self.battery < 30.0  # Charge when below 30%
    
    def charge(self, amount=5.0):
        """Charge battery"""
        self.battery = min(100.0, self.battery + amount)

# # Test it
# robot = Robot(1, 2, 3)
# robot.move_to(3, 3)
# robot.move_to(4, 3)
# robot.move_to(5, 3)
# print(f"Final battery: {robot.battery}%")
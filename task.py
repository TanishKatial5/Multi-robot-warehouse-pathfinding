class Task:
    def __init__(self, task_id, pickup_location, delivery_location):
        self.task_id = task_id
        self.pickup_location = pickup_location
        self.delivery_location = delivery_location
        self.completed = False
        self.assigned_robot = None
        self.current_task = None
    
    def __repr__(self):
        status = "✓" if self.completed else "○"
        return f"Task{self.task_id} {status}: {self.pickup_location}→{self.delivery_location}"

# # Test
# task1 = Task(1, (2, 2), (8, 8))
# print(task1)
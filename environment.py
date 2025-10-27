import numpy as np

class WarehouseEnvironment:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.grid = np.zeros((height, width), dtype=int)
        self.pickup_zones = []
        self.delivery_zones = []
        self.charging_stations = []
        print(f"Warehouse created: {width} x {height}")
        print(f"Grid shape: {self.grid.shape}")

    def add_obstacle(self, x, y):
        """Add a wall at position (x, y)"""
        if 0 <= x < self.width and 0 <= y < self.height:
            self.grid[y, x] = 1
            print(f"Added obstacle at ({x}, {y})")


    def is_walkable(self, x, y):
        """Check if robot can walk on this cell"""
        # Check if in bounds
        if x < 0 or x >= self.width or y < 0 or y >= self.height:
            return False
        
        # Check if obstacle
        if self.grid[y, x] == 1:
            return False
        
        return True
    
    def add_pickup_zone(self, x, y):
        """Mark location as pickup zone"""
        self.pickup_zones.append((x, y))
        self.grid[y, x] = 2  # 2 = pickup zone
        print(f"Pickup zone at ({x}, {y})")
    
    def add_delivery_zone(self, x, y):
        """Mark location as delivery zone"""
        self.delivery_zones.append((x, y))
        self.grid[y, x] = 3  # 3 = delivery zone
        print(f"Delivery zone at ({x}, {y})")

    def add_charging_station(self, x, y):
        """Add battery charging station"""
        self.charging_stations.append((x, y))
        self.grid[y, x] = 4  # 4 = charging station
        print(f"Charging station at ({x}, {y})")
    
    def get_neighbors(self, x, y):
        """Get all walkable neighbors (up, down, left, right)"""
        neighbors = []
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # right, down, left, up
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if self.is_walkable(nx, ny):
                neighbors.append((nx, ny))
        
        return neighbors

# # Test it
# env = WarehouseEnvironment(10, 10)
# env.add_obstacle(5, 5)

# neighbors = env.get_neighbors(5, 4)
# print(f"Neighbors of (5, 4): {neighbors}")
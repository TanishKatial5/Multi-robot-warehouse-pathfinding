import pygame
import sys

class Visualizer:
    def __init__(self, environment, cell_size=50):
        self.env = environment
        self.cell_size = cell_size
        
        # Calculate window size
        self.width = environment.width * cell_size
        self.height = environment.height * cell_size
        
        # Initialize pygame
        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Warehouse Robot Pathfinding")
        
        # Colors
        self.WHITE = (255, 255, 255)
        self.BLACK = (0, 0, 0)
        self.GRAY = (128, 128, 128)
        self.RED = (255, 0, 0)
        self.BLUE = (0, 0, 255)
        self.GREEN = (0, 255, 0)
        self.ORANGE = (255, 165, 0)
        self.YELLOW = (255, 255, 0)
        
        print("Visualizer initialized")
    
    def draw_grid(self):
        """Draw the warehouse grid"""
        self.screen.fill(self.WHITE)
        
        # Draw obstacles
        # Draw cells
        for y in range(self.env.height):
            for x in range(self.env.width):
                cell_value = self.env.grid[y, x]
                rect = pygame.Rect(
                    x * self.cell_size,
                    y * self.cell_size,
                    self.cell_size,
                    self.cell_size
                )
                
                if cell_value == 1:  # Obstacle
                    pygame.draw.rect(self.screen, self.BLACK, rect)
                elif cell_value == 2:  # Pickup zone
                    pygame.draw.rect(self.screen, self.GREEN, rect)
                elif cell_value == 3:  # Delivery zone
                    pygame.draw.rect(self.screen, self.ORANGE, rect)
                elif cell_value == 4:  # Charging station
                    pygame.draw.rect(self.screen, self.YELLOW, rect)
        
        # Draw grid lines
        for x in range(self.env.width + 1):
            pygame.draw.line(
                self.screen,
                self.GRAY,
                (x * self.cell_size, 0),
                (x * self.cell_size, self.height),
                1
            )
        
        for y in range(self.env.height + 1):
            pygame.draw.line(
                self.screen,
                self.GRAY,
                (0, y * self.cell_size),
                (self.width, y * self.cell_size),
                1
            )

    def draw_robot(self, x, y, color):
        """Draw a robot at grid position (x, y)"""
        center_x = x * self.cell_size + self.cell_size // 2
        center_y = y * self.cell_size + self.cell_size // 2
        radius = self.cell_size // 3
        
        pygame.draw.circle(self.screen, color, (center_x, center_y), radius)
    
    def update_display(self):
        """Refresh the display"""
        pygame.display.flip()

    def draw_path(self, path, color, alpha=128):
        """Draw a path as a line"""
        if len(path) < 2:
            return
        
        points = []
        for x, y in path:
            center_x = x * self.cell_size + self.cell_size // 2
            center_y = y * self.cell_size + self.cell_size // 2
            points.append((center_x, center_y))
        
        pygame.draw.lines(self.screen, color, False, points, 3)
    
    def close(self):
        """Close the visualizer"""
        pygame.quit()
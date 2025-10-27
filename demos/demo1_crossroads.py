"""
Demo 1: The Crossroads
3 robots crossing paths in a simple scenario
Demonstrates basic CBS collision avoidance
"""

import sys
sys.path.append('..')  # To import from parent directory

from environment import WarehouseEnvironment
from robot import Robot
from task import Task
from cbs import CBS
from visualizer import Visualizer
import pygame
import time

def run_demo():
    print("="*50)
    print("DEMO 1: THE CROSSROADS")
    print("3 robots crossing paths")
    print("="*50)
    
    # Create simple 15x15 warehouse
    env = WarehouseEnvironment(15, 15)
    
    # Add few obstacles in center
    env.add_obstacle(7, 7)
    env.add_obstacle(7, 8)
    
    # Add pickup zones
    env.add_pickup_zone(2, 7)   # Left
    env.add_pickup_zone(12, 7)  # Right
    env.add_pickup_zone(7, 2)   # Top
    
    # Add delivery zones
    env.add_delivery_zone(12, 7)  # Right
    env.add_delivery_zone(2, 7)   # Left
    env.add_delivery_zone(7, 12)  # Bottom
    
    # Create 3 robots
    robots = [
        Robot(1, 2, 7),   # Left side
        Robot(2, 12, 7),  # Right side
        Robot(3, 7, 2)    # Top
    ]
    
    # Create 3 tasks (they cross paths!)
    tasks = [
        Task(1, (2, 7), (12, 7)),   # R1: Left to Right
        Task(2, (12, 7), (2, 7)),   # R2: Right to Left
        Task(3, (7, 2), (7, 12))    # R3: Top to Bottom
    ]
    
    # Assign tasks
    for robot, task in zip(robots, tasks):
        robot.assign_task(task)
    
    # Plan with CBS
    print("\nPlanning paths with CBS...")
    cbs = CBS(env)
    
    starts = {1: (2, 7), 2: (12, 7), 3: (7, 2)}
    goals = {1: (12, 7), 2: (2, 7), 3: (7, 12)}
    
    solution = cbs.find_solution(starts, goals)
    
    if not solution:
        print("❌ CBS failed to find solution!")
        return
    
    print("✓ Solution found!")
    for robot_id, path in solution.items():
        print(f"  Robot {robot_id}: {len(path)} steps")
    
    # Visualize
    print("\nStarting visualization...")
    viz = Visualizer(env, cell_size=50)
    
    colors = [(255, 0, 0), (0, 0, 255), (0, 255, 0)]
    max_steps = max(len(path) for path in solution.values())
    
    for step in range(max_steps):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                viz.close()
                return
        
        viz.draw_grid()
        
        # Draw paths
        for i, (robot_id, path) in enumerate(solution.items()):
            light_color = tuple(min(255, c + 100) for c in colors[i])
            viz.draw_path(path, light_color)
        
        # Draw robots
        for i, (robot_id, path) in enumerate(solution.items()):
            pos = path[min(step, len(path) - 1)]
            viz.draw_robot(pos[0], pos[1], colors[i])
        
        # Show step counter
        font = pygame.font.Font(None, 30)
        text = font.render(f"Step: {step}/{max_steps}", True, (0, 0, 0))
        viz.screen.blit(text, (10, 10))
        
        viz.update_display()
        time.sleep(0.3)
    
    print("✓ Demo complete!")
    time.sleep(2)
    viz.close()

if __name__ == "__main__":
    run_demo()
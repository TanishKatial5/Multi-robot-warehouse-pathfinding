"""
Demo 2: Rush Hour
5 robots navigating narrow warehouse aisles
Demonstrates CBS handling tight corridors
"""

import sys
sys.path.append('..')

from environment import WarehouseEnvironment
from robot import Robot
from task import Task
from cbs import CBS
from visualizer import Visualizer
import pygame
import time

def run_demo():
    print("="*50)
    print("DEMO 2: RUSH HOUR")
    print("5 robots in narrow aisles")
    print("="*50)
    
    # Create warehouse with parallel aisles
    env = WarehouseEnvironment(20, 20)
    
    # Create vertical aisles (warehouse style)
    for x in [6, 10, 14]:
        for y in range(5, 15):
            if y != 10:  # Leave gaps for crossing
                env.add_obstacle(x, y)
    
    # Add pickup zones (left side)
    env.add_pickup_zone(2, 5)
    env.add_pickup_zone(2, 10)
    env.add_pickup_zone(2, 14)
    env.add_pickup_zone(4, 7)
    env.add_pickup_zone(4, 12)
    
    # Add delivery zones (right side)
    env.add_delivery_zone(17, 5)
    env.add_delivery_zone(17, 10)
    env.add_delivery_zone(17, 14)
    env.add_delivery_zone(18, 7)
    env.add_delivery_zone(18, 12)
    
    # Create 5 robots
    robots = [
        Robot(1, 3, 5),
        Robot(2, 3, 10),
        Robot(3, 3, 14),
        Robot(4, 4, 7),
        Robot(5, 4, 12)
    ]
    
    # Create 5 tasks
    tasks = [
        Task(1, (2, 5), (17, 5)),
        Task(2, (2, 10), (17, 10)),
        Task(3, (2, 14), (17, 14)),
        Task(4, (4, 7), (18, 7)),
        Task(5, (4, 12), (18, 12))
    ]
    
    # Assign tasks
    for robot, task in zip(robots, tasks):
        robot.assign_task(task)
    
    # Plan with CBS
    print("\nPlanning paths with CBS...")
    cbs = CBS(env)
    
    starts = {i+1: (r.x, r.y) for i, r in enumerate(robots)}
    goals = {i+1: task.delivery_location for i, task in enumerate(tasks)}
    
    solution = cbs.find_solution(starts, goals, max_iterations=200)
    
    if not solution:
        print("❌ CBS failed to find solution!")
        return
    
    print("✓ Solution found!")
    total_cost = sum(len(path) for path in solution.values())
    print(f"  Total cost: {total_cost} steps")
    for robot_id, path in solution.items():
        print(f"  Robot {robot_id}: {len(path)} steps")
    
    # Visualize
    print("\nStarting visualization...")
    viz = Visualizer(env, cell_size=40)
    
    colors = [
        (255, 0, 0),
        (0, 0, 255),
        (0, 255, 0),
        (255, 165, 0),
        (148, 0, 211)
    ]
    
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
        
        # Show info
        font = pygame.font.Font(None, 28)
        text = font.render(f"Step: {step}/{max_steps} | Cost: {total_cost}", True, (0, 0, 0))
        viz.screen.blit(text, (10, 10))
        
        viz.update_display()
        time.sleep(0.2)
    
    print("✓ Demo complete!")
    time.sleep(2)
    viz.close()

if __name__ == "__main__":
    run_demo()
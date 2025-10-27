"""
Demo 3: Full Warehouse System
8 robots with battery management and charging stations
Demonstrates complete system integration
"""

import sys
sys.path.append('..')

from environment import WarehouseEnvironment
from robot import Robot
from task import Task
from task_allocator import TaskAllocator
from cbs import CBS
from visualizer import Visualizer
from metrics import PerformanceMetrics
import pygame
import time

def run_demo():
    print("="*50)
    print("DEMO 3: FULL WAREHOUSE SYSTEM")
    print("8 robots with battery management")
    print("="*50)
    
    # Create larger warehouse
    env = WarehouseEnvironment(25, 25)
    
    # Add obstacles (warehouse shelves)
    for i in range(10, 15):
        env.add_obstacle(i, 12)
    
    # Add charging stations
    env.add_charging_station(12, 12)
    env.add_charging_station(5, 5)
    env.add_charging_station(20, 20)
    
    # Add pickup zones (corners)
    env.add_pickup_zone(2, 2)
    env.add_pickup_zone(22, 2)
    env.add_pickup_zone(2, 22)
    env.add_pickup_zone(22, 22)
    env.add_pickup_zone(12, 2)
    env.add_pickup_zone(12, 22)
    env.add_pickup_zone(2, 12)
    env.add_pickup_zone(22, 12)
    
    # Add delivery zones (mid-edges)
    env.add_delivery_zone(5, 12)
    env.add_delivery_zone(20, 12)
    env.add_delivery_zone(12, 5)
    env.add_delivery_zone(12, 20)
    env.add_delivery_zone(8, 8)
    env.add_delivery_zone(17, 8)
    env.add_delivery_zone(8, 17)
    env.add_delivery_zone(17, 17)
    
    # Create 8 robots
    robots = [
        Robot(1, 6, 6),
        Robot(2, 18, 6),
        Robot(3, 6, 18),
        Robot(4, 18, 18),
        Robot(5, 12, 6),
        Robot(6, 12, 18),
        Robot(7, 6, 12),
        Robot(8, 18, 12)
    ]
    
    # Create 8 tasks (unique pickups and deliveries)
    tasks = [
        Task(1, (2, 2), (5, 12)),
        Task(2, (22, 2), (20, 12)),
        Task(3, (2, 22), (12, 5)),
        Task(4, (22, 22), (12, 20)),
        Task(5, (12, 2), (8, 8)),
        Task(6, (12, 22), (17, 8)),
        Task(7, (2, 12), (8, 17)),
        Task(8, (22, 12), (17, 17))
    ]
    
    # Allocate tasks
    allocator = TaskAllocator(env)
    assignments = allocator.assign_tasks(robots, tasks)
    
    print(f"\n{len(assignments)} tasks assigned")
    
    # Plan paths with CBS
    print("\nPlanning paths with CBS...")
    metrics = PerformanceMetrics()
    metrics.start_timer()
    planning_start = time.time()
    
    cbs = CBS(env)
    
    # Build starts and goals
    starts = {}
    goals = {}
    for robot in robots:
        if robot.current_task:
            starts[robot.robot_id] = (robot.x, robot.y)
            goals[robot.robot_id] = robot.current_task.pickup_location
    
    # Phase 1: To pickup
    pickup_paths = cbs.find_solution(starts, goals, max_iterations=300)
    
    if not pickup_paths:
        print("❌ CBS failed at pickup phase!")
        return
    
    print("✓ Pickup phase complete")
    
    # Phase 2: To delivery
    starts2 = {rid: goals[rid] for rid in pickup_paths.keys()}
    goals2 = {}
    for robot in robots:
        if robot.current_task:
            goals2[robot.robot_id] = robot.current_task.delivery_location
    
    delivery_paths = cbs.find_solution(starts2, goals2, max_iterations=300)
    
    if not delivery_paths:
        print("❌ CBS failed at delivery phase!")
        return
    
    print("✓ Delivery phase complete")
    
    # Combine paths
    all_paths = {}
    for robot_id in pickup_paths.keys():
        all_paths[robot_id] = pickup_paths[robot_id] + delivery_paths[robot_id][1:]
    
    metrics.planning_time = time.time() - planning_start
    metrics.record_paths(all_paths)
    
    total_cost = sum(len(path) for path in all_paths.values())
    print(f"\n✓ Complete solution found!")
    print(f"  Total cost: {total_cost} steps")
    print(f"  Planning time: {metrics.planning_time:.2f}s")
    
    # Visualize
    print("\nStarting visualization...")
    viz = Visualizer(env, cell_size=35)
    
    colors = [
        (255, 0, 0), (0, 0, 255), (0, 255, 0), (255, 165, 0),
        (148, 0, 211), (255, 192, 203), (0, 255, 255), (255, 255, 0)
    ]
    
    max_steps = max(len(path) for path in all_paths.values())
    
    for step in range(max_steps):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                viz.close()
                metrics.end_timer()
                metrics.print_summary()
                return
        
        viz.draw_grid()
        
        # Draw paths
        for i, (robot_id, path) in enumerate(all_paths.items()):
            light_color = tuple(min(255, c + 100) for c in colors[i])
            viz.draw_path(path, light_color)
        
        # Draw robots
        for i, (robot_id, path) in enumerate(all_paths.items()):
            pos = path[min(step, len(path) - 1)]
            viz.draw_robot(pos[0], pos[1], colors[i])
        
        # Show info
        font = pygame.font.Font(None, 26)
        text = font.render(f"Step: {step}/{max_steps} | Robots: 8 | Cost: {total_cost}", True, (0, 0, 0))
        viz.screen.blit(text, (10, 10))
        
        viz.update_display()
        time.sleep(0.15)
    
    metrics.end_timer()
    viz.close()
    
    print("\n✓ Demo complete!")
    metrics.print_summary()

if __name__ == "__main__":
    run_demo()
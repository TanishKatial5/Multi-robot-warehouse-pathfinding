from environment import WarehouseEnvironment
from robot import Robot
from task import Task
from task_allocator import TaskAllocator
from spacetime_astar import SpaceTimeAStar
from visualizer import Visualizer
from metrics import PerformanceMetrics
import pygame
import time

# Create warehouse (same as before)
env = WarehouseEnvironment(40, 40)

env.add_pickup_zone(3, 30) #1
env.add_pickup_zone(3, 10) #2
env.add_pickup_zone(27, 20) #3
env.add_pickup_zone(10, 27) #4
env.add_pickup_zone(20, 3) #5
env.add_pickup_zone(27, 10) #6
env.add_pickup_zone(30, 27) #7
env.add_pickup_zone(10, 3) #8

env.add_delivery_zone(27, 15) #1
env.add_delivery_zone(27, 27) #2s
env.add_delivery_zone(15, 27) #3
env.add_delivery_zone(4, 37) #4
env.add_delivery_zone(3, 15) #5
env.add_delivery_zone(3, 3) #6
env.add_delivery_zone(15, 3) #7
env.add_delivery_zone(27, 3) #8

env.add_charging_station(20, 8)
env.add_charging_station(6, 8)

for i in range(10, 15):
    env.add_obstacle(i, 10)

# Create robots and tasks
robots = [
    Robot(1, 20, 8),
    Robot(2, 15, 15),
    Robot(3, 17, 16),
    Robot(4, 8, 8),
    Robot(5, 10, 15),
    Robot(6, 12, 23),
    Robot(7, 19, 9),
    Robot(8, 24, 12)
]

tasks = [
    Task(1, (3, 30), (27, 15)),
    Task(2, (3, 10), (27, 27)),
    Task(3, (27, 20), (15, 27)),
    Task(4, (10, 27), (4, 37)),
    Task(5, (20, 3), (3, 15)),
    Task(6, (27, 10), (3, 3)),
    Task(7, (30, 27), (15, 3)),
    Task(8, (10, 3), (27, 3))
]

# Allocate tasks
allocator = TaskAllocator(env)
assignments = allocator.assign_tasks(robots, tasks)

# Plan paths for each robot
# Plan paths using CBS for collision avoidance
print("\nPlanning paths with CBS...")
from cbs import CBS

# Build starts and goals for CBS
starts = {}
goals = {}

for robot in robots:
    if robot.current_task:
        starts[robot.robot_id] = (robot.x, robot.y)
        # For simplicity, just go to pickup location first
        goals[robot.robot_id] = robot.current_task.pickup_location


metrics = PerformanceMetrics()
metrics.start_timer()
planning_start = time.time()

# Use CBS
cbs = CBS(env)
pickup_paths = cbs.find_solution(starts, goals)

if pickup_paths:
    print("Phase 1 (to pickup) complete!")
    
    # Now plan from pickup to delivery
    starts2 = {}
    goals2 = {}
    for robot in robots:
        if robot.current_task:
            starts2[robot.robot_id] = robot.current_task.pickup_location
            goals2[robot.robot_id] = robot.current_task.delivery_location
    
    delivery_paths = cbs.find_solution(starts2, goals2)
    
    if delivery_paths:
        print("Phase 2 (to delivery) complete!")
        
        # Combine paths
        all_paths = {}
        for robot_id in pickup_paths.keys():
            all_paths[robot_id] = pickup_paths[robot_id] + delivery_paths[robot_id][1:]
        
        print(f"\nTotal paths planned for {len(all_paths)} robots")


metrics.planning_time = time.time() - planning_start
metrics.record_paths(all_paths)

# Check Robot 4 (Orange) and Robot 6 (Pink) paths for collisions
print("\n=== Collision Analysis: Robot 4 vs Robot 6 ===")
path4 = all_paths[4]
path6 = all_paths[6]

print(f"Robot 4 (Orange) path length: {len(path4)}")
print(f"Robot 6 (Pink) path length: {len(path6)}")

max_check = max(len(path4), len(path6))
collisions_found = 0

for t in range(max_check):
    pos4 = path4[min(t, len(path4) - 1)]
    pos6 = path6[min(t, len(path6) - 1)]
    
    if pos4 == pos6:
        print(f"⚠️ COLLISION at timestep {t}: both at {pos4}")
        collisions_found += 1
    
    # Check edge collision (swapping)
    if t > 0:
        prev_pos4 = path4[min(t - 1, len(path4) - 1)]
        prev_pos6 = path6[min(t - 1, len(path6) - 1)]
        
        if pos4 == prev_pos6 and pos6 == prev_pos4:
            print(f"⚠️ EDGE COLLISION at timestep {t}: swapping {pos4} ↔ {pos6}")
            collisions_found += 1

if collisions_found == 0:
    print("✓ No collisions detected between Robot 4 and Robot 6")
else:
    print(f"\nTotal collisions: {collisions_found}")


# Check where collisions happen
print("\n=== Checking Collision Timing ===")
for robot_id, path in pickup_paths.items():
    print(f"Robot {robot_id} reaches pickup at timestep {len(path)-1}")


# Animate
print("\nStarting animation...")
viz = Visualizer(env, cell_size=30)

max_steps = max(len(path) for path in all_paths.values())

colors = [
    (255, 0, 0),      # Red
    (0, 0, 255),      # Blue
    (0, 255, 0),      # Green
    (255, 165, 0),    # Orange
    (148, 0, 211),    # Purple
    (255, 192, 203),  # Pink
    (0, 255, 255),    # Cyan
    (255, 255, 0)     # Yellow
]

for step in range(max_steps):
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            viz.close()
            exit()
    
    # Check task completion
    for robot in robots:
        if robot.current_task and not robot.current_task.completed:
            robot_path = all_paths.get(robot.robot_id)
            if robot_path:
                current_pos = robot_path[min(step, len(robot_path) - 1)]
                # Update robot position (this triggers battery drain)
                robot.move_to(current_pos[0], current_pos[1])
                
                if current_pos == robot.current_task.delivery_location:
                    robot.complete_task()

    # Check for collisions
    current_positions = {}
    for robot_id, path in all_paths.items():
        pos = path[min(step, len(path) - 1)]
        if pos in current_positions.values():
            print(f"⚠️ COLLISION at {pos} (timestep {step})!")
        current_positions[robot_id] = pos


    # Draw everything
    viz.draw_grid()
    
    for i, (robot_id, path) in enumerate(all_paths.items()):
        light_color = tuple(min(255, c + 100) for c in colors[i])
        viz.draw_path(path, light_color)
    
    for i, (robot_id, path) in enumerate(all_paths.items()):
        pos = path[min(step, len(path) - 1)]
        viz.draw_robot(pos[0], pos[1], colors[i])
    
    viz.update_display()
    time.sleep(0.1)

time.sleep(2)
metrics.end_timer()
metrics.record_robots(robots)
metrics.print_summary()
viz.close()
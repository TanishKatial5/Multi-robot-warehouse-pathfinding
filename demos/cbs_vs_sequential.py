"""
Comparison: CBS vs Sequential Planning
Same scenario, two different algorithms
Shows trade-off between optimality and speed
"""

import sys
sys.path.append('..')

from environment import WarehouseEnvironment
from robot import Robot
from cbs import CBS
from sequential_planner import SequentialPlanner
from visualizer import Visualizer
import pygame
import time

def run_comparison():
    print("="*60)
    print("COMPARISON: CBS vs SEQUENTIAL PLANNING")
    print("="*60)
    
    # Create test scenario (5 robots)
    env = WarehouseEnvironment(20, 20)
    
    # Add obstacles
    for x in [6, 10, 14]:
        for y in range(5, 15):
            if y != 10:
                env.add_obstacle(x, y)
    
    # Define starts and goals
    starts = {
        1: (2, 5),
        2: (2, 10),
        3: (2, 14),
        4: (4, 7),
        5: (4, 12)
    }
    
    goals = {
        1: (17, 5),
        2: (17, 10),
        3: (17, 14),
        4: (18, 7),
        5: (18, 12)
    }
    
    # Method 1: CBS (Optimal)
    print("\n" + "="*60)
    print("METHOD 1: CBS (Conflict-Based Search)")
    print("="*60)
    
    cbs_start = time.time()
    cbs = CBS(env)
    cbs_solution = cbs.find_solution(starts, goals, max_iterations=200)
    cbs_time = time.time() - cbs_start
    
    if not cbs_solution:
        print("❌ CBS failed!")
        return
    
    cbs_cost = sum(len(path) for path in cbs_solution.values())
    print(f"\n✓ CBS Results:")
    print(f"  Planning time: {cbs_time:.3f}s")
    print(f"  Total cost: {cbs_cost} steps")
    print(f"  Average per robot: {cbs_cost/len(starts):.1f} steps")
    
    # Method 2: Sequential (Fast but suboptimal)
    print("\n" + "="*60)
    print("METHOD 2: SEQUENTIAL PLANNING")
    print("="*60)
    
    seq_start = time.time()
    sequential = SequentialPlanner(env)
    seq_solution = sequential.find_solution(starts, goals)
    seq_time = time.time() - seq_start
    
    if not seq_solution:
        print("❌ Sequential failed!")
        return
    
    seq_cost = sum(len(path) for path in seq_solution.values())
    print(f"\n✓ Sequential Results:")
    print(f"  Planning time: {seq_time:.3f}s")
    print(f"  Total cost: {seq_cost} steps")
    print(f"  Average per robot: {seq_cost/len(starts):.1f} steps")
    
    # Comparison
    print("\n" + "="*60)
    print("COMPARISON")
    print("="*60)
    print(f"Planning Speed:")
    print(f"  CBS: {cbs_time:.3f}s")
    print(f"  Sequential: {seq_time:.3f}s")
    print(f"  Speedup: {cbs_time/seq_time:.1f}x faster")
    
    print(f"\nPath Quality:")
    print(f"  CBS: {cbs_cost} steps (optimal)")
    print(f"  Sequential: {seq_cost} steps")
    print(f"  Difference: +{seq_cost - cbs_cost} steps ({((seq_cost/cbs_cost - 1)*100):.1f}% longer)")
    
    print(f"\nTrade-off Analysis:")
    if seq_time < cbs_time and seq_cost < cbs_cost * 1.15:
        print(f"  ✓ Sequential is good choice: {(cbs_time/seq_time):.1f}x faster, only {((seq_cost/cbs_cost - 1)*100):.1f}% longer paths")
    elif cbs_time < 1.0:
        print(f"  ✓ CBS is good choice: Fast enough ({cbs_time:.2f}s) and optimal paths")
    else:
        print(f"  • CBS: Better paths but slower")
        print(f"  • Sequential: Faster but longer paths")
    
    # Visualize both side by side
    print("\n" + "="*60)
    print("VISUALIZATION")
    print("="*60)
    print("Showing CBS solution (press any key for Sequential)...")
    
    visualize_solution(env, cbs_solution, "CBS (Optimal)", cbs_cost, cbs_time)
    
    print("Showing Sequential solution...")
    visualize_solution(env, seq_solution, "Sequential (Fast)", seq_cost, seq_time)

def visualize_solution(env, solution, title, cost, plan_time):
    """Visualize a solution"""
    viz = Visualizer(env, cell_size=40)
    
    colors = [
        (255, 0, 0), (0, 0, 255), (0, 255, 0),
        (255, 165, 0), (148, 0, 211)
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
        text1 = font.render(f"{title}", True, (0, 0, 0))
        text2 = font.render(f"Cost: {cost} | Time: {plan_time:.2f}s | Step: {step}/{max_steps}", True, (0, 0, 0))
        viz.screen.blit(text1, (10, 10))
        viz.screen.blit(text2, (10, 40))
        
        viz.update_display()
        time.sleep(0.2)
    
    time.sleep(2)
    viz.close()

if __name__ == "__main__":
    run_comparison()
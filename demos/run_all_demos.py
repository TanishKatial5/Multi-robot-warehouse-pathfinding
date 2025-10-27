"""
Run all demo scenarios
"""

import demo1_crossroads
import demo2_rushhour
import demo3_warehouse
import time

def main():
    print("\n" + "="*60)
    print("MULTI-ROBOT WAREHOUSE PATH PLANNING - DEMO SUITE")
    print("="*60)
    
    demos = [
        ("Demo 1: The Crossroads (3 robots)", demo1_crossroads.run_demo),
        ("Demo 2: Rush Hour (5 robots)", demo2_rushhour.run_demo),
        ("Demo 3: Full Warehouse (8 robots)", demo3_warehouse.run_demo)
    ]
    
    for i, (name, demo_func) in enumerate(demos, 1):
        print(f"\n{'='*60}")
        print(f"Running {name}")
        print(f"{'='*60}")
        
        demo_func()
        
        if i < len(demos):
            print("\nPreparing next demo...")
            time.sleep(2)
    
    print("\n" + "="*60)
    print("ALL DEMOS COMPLETE!")
    print("="*60)

if __name__ == "__main__":
    main()
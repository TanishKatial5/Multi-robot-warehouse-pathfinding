# Multi-Agent Warehouse Path Planning System

Advanced path planning system for coordinating multiple autonomous warehouse robots using Conflict-Based Search (CBS) and sequential planning algorithms.

![Active Coordination](screenshots/demo1.png)
*Robots navigating collision-free paths using CBS algorithm*

[Watch Full Demo Video](demo_video.mov)
---

## 🎯 Problem Statement

In modern automated warehouses, multiple robots must navigate simultaneously to pickup and deliver items. The challenge is to find **collision-free paths** for all robots while:
- Minimizing total travel distance
- Ensuring fairness (no robot waits excessively)
- Handling battery constraints
- Managing shared pickup/delivery zones

This is known as the **Multi-Agent Path Finding (MAPF)** problem - proven to be NP-Hard.

---

## 🚀 Solution Approach

### Conflict-Based Search (CBS)
- **Two-level algorithm**: High-level conflict detection + Low-level Space-Time A*
- **Guarantees optimal solution** (shortest total path length)
- **Complete**: Always finds solution if one exists
- Used for 3-8 robots when optimality is critical

### Sequential Planning
- **Fast alternative**: Plans robots one at a time in priority order
- **1.5-10x faster** than CBS
- **Near-optimal** in many practical scenarios
- Scales to 20+ robots

---

## 🎥 Demo Scenarios

### Demo 1: The Crossroads (3 Robots)
Simple crossing paths scenario demonstrating basic collision avoidance.

**Results:**
- Planning time: 0.002s
- Collisions: 0
- Algorithm: CBS

### Demo 2: Rush Hour (5 Robots)
Narrow warehouse aisles with tight corridors.

**Results:**
- Planning time: 0.003s
- Total distance: 94 steps
- Collisions: 0
- Algorithm: CBS

### Demo 3: Full Warehouse (8 Robots)
Complete system with battery management and charging stations.

**Results:**
- Planning time: 0.02s
- Total distance: 360 steps
- Robots: 8
- Charging stations: 3
- Tasks completed: 8

---

## 📊 Algorithm Comparison

| Metric | CBS | Sequential |
|--------|-----|------------|
| **Optimality** | ✓ Guaranteed | ✗ Suboptimal |
| **Planning Speed** | 0.003s | 0.002s (1.5x faster) |
| **Path Quality** | 94 steps | 94 steps (same in this case) |
| **Scalability** | 5-15 robots | 20+ robots |
| **Use Case** | Critical operations | Large fleets |

**Key Insight:** Sequential planning can match CBS performance in structured environments while being significantly faster.

---

## 🛠️ Technical Features

### Path Planning
- **Space-Time A***: Pathfinding with time dimension
- **Conflict detection**: Vertex and edge collision checking
- **Wait actions**: Robots can pause to avoid conflicts
- **Dynamic replanning**: Handles new obstacles

### System Integration
- **Task allocation**: Hungarian algorithm for optimal assignment
- **Battery management**: Automatic charging station routing
- **Real-time visualization**: Pygame-based 2D rendering
- **Performance metrics**: Cost, time, efficiency tracking

---

## 🏗️ Architecture
```
warehouse_pathfinding/
├── environment.py          # Grid world, obstacles, zones
├── robot.py               # Robot state, battery, movement
├── task.py                # Pickup/delivery tasks
├── spacetime_astar.py     # Space-Time A* algorithm
├── cbs.py                 # Conflict-Based Search
├── sequential_planner.py  # Sequential planning
├── task_allocator.py      # Task assignment
├── visualizer.py          # Pygame visualization
├── metrics.py             # Performance tracking
└── demos/
    ├── demo1_crossroads.py
    ├── demo2_rushhour.py
    ├── demo3_warehouse.py
    └── comparison_cbs_vs_sequential.py
```

---

## 💻 Installation & Usage

### Prerequisites
```bash
Python 3.11+
pip install numpy pygame scipy
```

### Quick Start
```bash
# Clone repository
cd warehouse_pathfinding

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install numpy pygame scipy

# Run demo suite
cd demos
python3 run_all_demos.py
```

### Run Individual Demos
```bash
python3 demo1_crossroads.py    # 3 robots
python3 demo2_rushhour.py      # 5 robots
python3 demo3_warehouse.py     # 8 robots
python3 comparison_cbs_vs_sequential.py  # Algorithm comparison
```

---

## 📈 Results & Analysis

### Performance Metrics (Demo 3)
- **8 robots** coordinated simultaneously
- **360 total steps** across all robots
- **0.02 seconds** planning time
- **0 collisions** guaranteed
- **180% battery usage** managed with 3 charging stations

### Scalability
- CBS: Optimal for 5-15 robots
- Sequential: Scales to 50+ robots
- Hybrid approach recommended for production systems

---

## 🎓 Algorithms Explained

### Space-Time A*
Traditional A* searches in 2D space (x, y). Space-Time A* adds time dimension (x, y, t):
- Each node represents position AND time
- Enables "wait" action for collision avoidance
- Foundation for CBS low-level planning

### CBS Process
1. **Root node**: Plan all robots independently (ignore collisions)
2. **Detect conflicts**: Find first collision between any two robots
3. **Branch**: Create two children with constraints
   - Child A: "Robot 1 can't use position X at time T"
   - Child B: "Robot 2 can't use position X at time T"
4. **Replan**: Update paths with new constraints
5. **Repeat**: Until conflict-free solution found

---

## 🔮 Future Enhancements

- [ ] Dynamic obstacles (moving humans)
- [ ] Priority-Based Search (PBS) algorithm
- [ ] Multi-floor warehouse support
- [ ] Real robot integration (ROS)
- [ ] Machine learning for task prediction
- [ ] Web-based visualization dashboard

---

## 📚 References

- Sharon et al. "Conflict-based search for optimal multi-agent pathfinding" (2015)
- Silver, D. "Cooperative Pathfinding" (2005)
- LaValle, S. "Planning Algorithms" - Chapter on Multi-Agent Planning

---

## 👤 Author

**Your Name**
- Portfolio: [your-website.com]
- LinkedIn: [your-linkedin]
- Email: [your-email]

---

## 📄 License

MIT License - feel free to use for learning and portfolio purposes.

---

## 🙏 Acknowledgments

Built as a portfolio project to demonstrate advanced robotics algorithms and system integration skills.
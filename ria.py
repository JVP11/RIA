"""Simulation-only task allocation. No hardware or external command execution."""
from dataclasses import dataclass
from math import hypot, isfinite

@dataclass(frozen=True)
class Robot:
    name: str
    x: float
    y: float

@dataclass(frozen=True)
class Task:
    name: str
    x: float
    y: float

def allocate(robots, tasks, bounds=(0, 0, 10, 10)):
    """Greedy nearest robot, one task per robot per round, deterministic ties."""
    xmin,ymin,xmax,ymax = bounds
    if not all(map(isfinite,bounds)) or xmin>xmax or ymin>ymax:
        raise ValueError("Invalid workspace")
    def valid(item):
        return isfinite(item.x) and isfinite(item.y) and xmin<=item.x<=xmax and ymin<=item.y<=ymax
    if not all(valid(item) for item in [*robots,*tasks]):
        raise ValueError("Outside simulation workspace")
    if len({r.name for r in robots}) != len(robots) or len({t.name for t in tasks}) != len(tasks):
        raise ValueError("Duplicate identity")
    available = list(robots)
    result = []
    for task in sorted(tasks,key=lambda t:t.name):
        if not available:
            break
        robot = min(available,key=lambda r:(hypot(r.x-task.x,r.y-task.y),r.name))
        result.append((robot.name,task.name,round(hypot(robot.x-task.x,robot.y-task.y),3)))
        available.remove(robot)
    return result

if __name__ == "__main__":
    print(allocate([Robot("r1",1,1),Robot("r2",8,8)],[Task("inspect-a",2,2),Task("inspect-b",9,7)]))

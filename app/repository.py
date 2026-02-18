from typing import Dict, List

from app.models import Goal, GoalCreate, TaskLog, TaskLogCreate


class InMemoryRepository:
    def __init__(self) -> None:
        self._goal_id = 1
        self._task_log_id = 1
        self.goals: Dict[int, Goal] = {}
        self.task_logs: List[TaskLog] = []

    def create_goal(self, payload: GoalCreate) -> Goal:
        goal = Goal(id=self._goal_id, **payload.model_dump())
        self.goals[self._goal_id] = goal
        self._goal_id += 1
        return goal

    def get_goal(self, goal_id: int) -> Goal | None:
        return self.goals.get(goal_id)

    def list_logs_for_goal(self, goal_id: int) -> List[TaskLog]:
        return [log for log in self.task_logs if log.goal_id == goal_id]

    def create_task_log(self, goal_id: int, payload: TaskLogCreate) -> TaskLog:
        log = TaskLog(id=self._task_log_id, goal_id=goal_id, **payload.model_dump())
        self.task_logs.append(log)
        self._task_log_id += 1
        return log

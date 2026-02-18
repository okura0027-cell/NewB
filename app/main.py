from fastapi import FastAPI, HTTPException

from app.models import GoalCreate, TaskLogCreate, TodayPlan
from app.planner import suggest_today_tasks
from app.repository import InMemoryRepository

app = FastAPI(title="Men's Coach API", version="0.1.0")
repo = InMemoryRepository()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/goals")
def create_goal(payload: GoalCreate):
    return repo.create_goal(payload)


@app.get("/goals/{goal_id}/today-plan", response_model=TodayPlan)
def get_today_plan(goal_id: int):
    goal = repo.get_goal(goal_id)
    if not goal:
        raise HTTPException(status_code=404, detail="Goal not found")

    logs = repo.list_logs_for_goal(goal_id)
    recent = logs[-7:]
    if recent:
        completion_rate = sum(1 for item in recent if item.completed) / len(recent)
    else:
        completion_rate = 1.0

    tasks = suggest_today_tasks(goal, recent_completion_rate=completion_rate)
    return TodayPlan(goal_id=goal_id, tasks=tasks)


@app.post("/goals/{goal_id}/task-logs")
def create_task_log(goal_id: int, payload: TaskLogCreate):
    goal = repo.get_goal(goal_id)
    if not goal:
        raise HTTPException(status_code=404, detail="Goal not found")
    return repo.create_task_log(goal_id, payload)

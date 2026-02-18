from datetime import date, timedelta

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_goal_and_get_plan() -> None:
    response = client.post(
        "/goals",
        json={
            "title": "TOEFL 100",
            "objective": "TOEFL iBT 100点を取る",
            "deadline": (date.today() + timedelta(days=90)).isoformat(),
            "current_state": "現在72点、Listeningが弱い",
            "daily_minutes": 60,
        },
    )
    assert response.status_code == 200
    goal_id = response.json()["id"]

    plan = client.get(f"/goals/{goal_id}/today-plan")
    assert plan.status_code == 200
    payload = plan.json()
    assert payload["goal_id"] == goal_id
    assert 1 <= len(payload["tasks"]) <= 3
    assert payload["tasks"][0]["priority"] == 1


def test_completion_rate_adds_small_task() -> None:
    response = client.post(
        "/goals",
        json={
            "title": "筋トレ週3",
            "objective": "週3回ジムで筋トレ",
            "deadline": (date.today() + timedelta(days=30)).isoformat(),
            "current_state": "1週間運動なし",
            "daily_minutes": 45,
        },
    )
    goal_id = response.json()["id"]

    for _ in range(3):
        client.post(
            f"/goals/{goal_id}/task-logs",
            json={
                "task_title": "ジム準備",
                "completed": False,
                "actual_minutes": 0,
                "note": "サボった",
            },
        )

    plan = client.get(f"/goals/{goal_id}/today-plan")
    tasks = plan.json()["tasks"]
    titles = [task["title"] for task in tasks]
    assert "5〜15分で終わる超小タスク" in titles

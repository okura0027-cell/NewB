from datetime import date

from app.models import Goal, SuggestedTask


def _compute_intensity(goal: Goal) -> str:
    days_left = max((goal.deadline - date.today()).days, 1)
    pace = goal.daily_minutes / days_left

    if pace >= 10:
        return "high"
    if pace >= 4:
        return "medium"
    return "low"


def suggest_today_tasks(goal: Goal, recent_completion_rate: float) -> list[SuggestedTask]:
    """
    MVP planner:
    - 期限・可処分時間で強度判定
    - 完了率が低い場合は着手障壁の低いタスクを混ぜる
    - 常に 1〜3 件に収める

    将来はここを LLM + DBコンテキスト入力に置き換える。
    """
    intensity = _compute_intensity(goal)
    base_minutes = min(goal.daily_minutes, 90)

    tasks: list[SuggestedTask] = [
        SuggestedTask(
            title=f"{goal.title}に向けたコア学習/実践",
            reason="目標達成インパクトが最も高い中核行動だから",
            estimated_minutes=max(25, base_minutes // 2),
            success_criteria="予定時間の集中実行を完了し、学習記録を残す",
            priority=1,
        )
    ]

    if intensity in {"high", "medium"}:
        tasks.append(
            SuggestedTask(
                title="弱点分野のピンポイント補強",
                reason="短期でスコア/成果を伸ばすには弱点改善効率が高いため",
                estimated_minutes=20,
                success_criteria="弱点トピックを1つ終え、理解チェックを行う",
                priority=2,
            )
        )

    if recent_completion_rate < 0.5:
        tasks.append(
            SuggestedTask(
                title="5〜15分で終わる超小タスク",
                reason="実行ハードルを下げ、再始動しやすくするため",
                estimated_minutes=10,
                success_criteria="すぐ終わる作業を1つ完了し、完了ログを付ける",
                priority=3,
            )
        )
    else:
        tasks.append(
            SuggestedTask(
                title="振り返りと明日準備",
                reason="継続率を高め、明日の着手コストを下げるため",
                estimated_minutes=10,
                success_criteria="今日の実行結果を記録し、明日の開始タスクを決める",
                priority=3,
            )
        )

    return tasks[:3]

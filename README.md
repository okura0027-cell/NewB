# Men's Coach (MVP Start)

目標を入れると、毎日の「最重要タスク」1〜3件を自動で提案するアプリの初期実装です。

## 現在の実装範囲

- 目標作成 API (`POST /goals`)
- 今日の最重要タスク取得 API (`GET /goals/{goal_id}/today-plan`)
- 実行ログ登録 API (`POST /goals/{goal_id}/task-logs`)
- 生成ロジックは MVP としてルールベース（後で LLM に差し替えやすい構造）

> 将来的な位置情報・ジム滞在管理は `roadmap.md` に計画を記載しています。
> 初心者向けの「次に何をすれば良いか」は `BEGINNER_GUIDE_JA.md` を参照してください。

## 起動方法

```bash
python -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn pydantic pytest httpx
uvicorn app.main:app --reload
```

API試験は `http://127.0.0.1:8000/docs` で実行できます。

## テスト

```bash
pytest -q
```

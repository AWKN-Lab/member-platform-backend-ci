"""最小示例后端：仅用于证明 CI 流水线可用。"""
from fastapi import FastAPI

app = FastAPI(title="member-platform-backend-ci-sample")


@app.get("/healthz")
def healthz() -> dict:
    return {"status": "ok"}
touch

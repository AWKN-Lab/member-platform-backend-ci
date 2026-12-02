# member-platform-backend-ci-sample

最小示例后端 + GitHub Actions 后端 CI（lint / test / 覆盖率门禁），证明流水线可用。

## 本地运行

```bash
cd backend
pip install -r requirements.txt
alembic upgrade head
pytest -q --cov=app --cov-report=xml --junitxml=report.xml
```

需要环境变量 `DATABASE_URL`、`REDIS_URL`（CI 中由 workflow env 注入，仅用 CI 专用测试口令）。

## CI

`.github/workflows/backend-ci.yml`：

- 触发：`pull_request` 与 `push` 到 `main`，路径过滤 `backend/**`
- `lint` 作业：Python 3.11，pip 缓存按 `requirements*.txt` 哈希，`ruff check backend` + `ruff format --check backend`
- `test` 作业：services 启动 `pgvector/pgvector:pg16` 与 `redis:7`（健康检查通过后再运行）；先 `alembic upgrade head`，再 `pytest -q --cov=app --cov-report=xml --junitxml=report.xml`；覆盖率低于 `COV_MIN`（默认 80）时失败
- JUnit 与 coverage 报告作为 artifact 保留 14 天
- 并发控制：同一分支新提交取消旧运行（concurrency + cancel-in-progress）
- 所有第三方 action 固定到 40 位提交 SHA；`permissions` 只给 `contents: read`
# ci sample backend

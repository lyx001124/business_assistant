# 企业业务查询与 API 助手

基于 Python 3.12、FastAPI、Vue 3、LangChain、LangGraph、MySQL、Chroma 和 Redis Stack 的多智能体应用。系统采用“确定性规则优先、DeepSeek Supervisor 兜底”的四层路由，支持电商业务数据只读查询、API 文档 RAG、网页搜索、Graphviz DOT 生成、多轮会话和 SSE 流式响应。

## 架构

```text
Vue 3 + Pinia + Element Plus
        │ HTTP / SSE
FastAPI ── MySQL（业务数据、会话、消息）
        ├─ Redis（LangGraph Checkpoint、运行态）
        ├─ Chroma（API 和业务文档）
        └─ LangGraph
             ├─ 元问题快速通道
             ├─ API 文档 Agent
             ├─ MySQL 只读查询 Agent
             ├─ 网页搜索 Agent
             └─ Graphviz Agent
```

MySQL Agent 使用独立只读账号，并执行关键字、单语句、表白名单、超时和行数限制。DeepSeek 未配置时，确定性查询、文档检索、流程图和元问题仍可工作；需要模型生成 SQL 或执行 Supervisor 的问题会返回明确提示。

默认启用快速模式：MySQL 查询结果直接格式化为 Markdown，API 文档直接返回 Top-3 证据，不再进行第二次模型总结；只有无法匹配预置 SQL 的复杂查询才调用 DeepSeek 生成 SQL。Chroma 只召回 Top-30 候选进行重排，减少文档量增长后的检索开销。

## 检索评测与优化

项目提供 100 道固定标注问题的离线评测集，覆盖元问题、API 文档、MySQL 业务查询、关系图、网页搜索和 Supervisor 多意图路由。评测脚本会统计路由 Accuracy/Macro-F1、文档 Recall@K、Precision@K、MRR、nDCG、关键事实覆盖率和 P95 延迟。

```powershell
$env:PYTHONPATH="src"
python scripts/evaluate_agent.py --dataset eval/dataset.jsonl --mode baseline --output eval/results/baseline.json
python scripts/evaluate_agent.py --dataset eval/dataset.jsonl --mode hybrid --output eval/results/optimized.json
```

优化模式在 Chroma Top-30 向量候选之外增加 BM25 风格词法匹配、中文同义词扩展、API 路径/HTTP 方法/参数元数据加权，并对来源进行去重，最终仍返回 Top-3 证据。基线与优化结果见 `eval/results/comparison.md`：Recall@5 从 `0.40` 提升至 `0.55`，MRR 从 `0.3750` 提升至 `0.4267`，关键事实覆盖率从 `0.6818` 提升至 `0.7545`，Answer Success Rate 从 `0.6364` 提升至 `0.7273`。离线环境不启动 MySQL、Tavily 和 DeepSeek 时，相关端到端项目会记录为 skipped，不影响文档检索指标。

## 本地完整启动

后端启动后，在 `frontend` 目录运行：

```powershell
npm install
npm run dev
```

浏览器访问 `http://localhost:5173`。前端提供会话管理、流式聊天、Trace、文档索引管理和服务健康状态，开发服务器自动将 `/api` 代理到 `http://127.0.0.1:8000`。

详细前端说明见 `frontend/README.md`。

## Docker 启动

1. 复制配置并填入 DeepSeek Key：

   ```powershell
   Copy-Item .env.example .env
   ```

2. 启动服务：

   ```powershell
   docker compose up --build
   ```

3. 访问接口文档：`http://localhost:8000/docs`。

默认映射端口：FastAPI `8000`、MySQL `3307`、Redis Stack `6380`。Redis Stack 提供 LangGraph Redis Saver 所需的 RedisJSON 与 RediSearch 模块。MySQL 首次启动会自动执行 `sql/` 下的结构、示例数据和只读用户脚本；后端执行 Alembic、建立 Chroma 索引后启动。

## GitHub Actions CI/CD

工作流位于 `.github/workflows/ci-cd.yml`，在 Pull Request 和 `main`/`master` 推送时执行后端测试、前端测试和 Docker 构建。推送到分支或版本标签时，镜像自动发布到 GitHub Container Registry（GHCR）；默认分支额外生成 `latest` 标签。

首次使用前，在仓库 `Settings -> Actions -> General` 确认工作流具有读写 Packages 权限。发布的镜像地址为：

```text
ghcr.io/<owner>/<repository>:main
```

生产部署默认关闭。需要启用时，配置仓库变量 `ENABLE_DEPLOY=true`，并添加以下 Secrets：`DEPLOY_HOST`、`DEPLOY_USER`、`DEPLOY_PATH`、`DEPLOY_SSH_KEY`。可选配置 `DEPLOY_HEALTHCHECK_URL`，工作流会在 SSH 重启后请求该地址。远程主机的 Compose 文件应使用 `BACKEND_IMAGE` 环境变量；本项目的 `docker-compose.yml` 已兼容该变量。也可以从 GitHub Actions 手动运行并勾选 `deploy`。

## 本地启动

使用 Python 3.12：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[test]"
$env:PYTHONPATH="src"
alembic upgrade head
python -m backend.scripts.bootstrap
uvicorn backend.main:app --reload
```

本地运行时把 `.env` 中的 MySQL、Redis 地址改为 `127.0.0.1:3307` 和 `127.0.0.1:6380`。

## 主要 API

- `GET /api/v1/health`
- `POST/GET /api/v1/sessions`
- `GET/DELETE /api/v1/sessions/{session_id}`
- `GET /api/v1/sessions/{session_id}/messages`
- `POST /api/v1/sessions/{session_id}/chat`
- `POST /api/v1/sessions/{session_id}/chat/stream`
- `POST /api/v1/chat`
- `POST /api/v1/documents/reindex`
- `GET /api/v1/documents`
- `POST /api/v1/documents/search`

创建会话：

```powershell
Invoke-RestMethod -Method Post -Uri http://localhost:8000/api/v1/sessions `
  -ContentType application/json -Body '{"title":"业务分析"}'
```

同步提问：

```powershell
Invoke-RestMethod -Method Post `
  -Uri http://localhost:8000/api/v1/sessions/<SESSION_ID>/chat `
  -ContentType application/json `
  -Body '{"message":"查询库存低于 50 的商品"}'
```

推荐验收问题：

- 数据库有哪些表？
- 查询库存低于 50 的商品。
- 统计每个客户的订单数量。
- get_orders 接口需要哪些参数？
- 画出订单、客户、支付表之间的关系。
- 帮我查询某个公开技术问题。

## 测试

```powershell
pytest -q
```

测试不调用真实 DeepSeek API，使用 Fake Model 验证 LangGraph 和 SSE 链路。MySQL/Redis 完整验收使用 Docker Compose 环境。

## 安全说明

- 不要提交 `.env` 或 API Key。
- 生产环境必须更换 Docker 示例密码。
- 对外开放时应在 FastAPI 前增加身份认证、用户权限和反向代理 TLS。
- Trace 仅包含安全执行状态，不暴露模型自由推理或系统提示词。

## Docker 之外的生产化配置

### 登录与会话隔离

默认 `AUTH_ENABLED=false`，保持本地开发兼容。启用后所有会话、聊天和文档接口都要求 JWT：

```env
AUTH_ENABLED=true
JWT_SECRET=请替换为高强度随机字符串
DEMO_USER_EMAIL=admin@example.com
DEMO_USER_PASSWORD=请替换为强密码
```

执行 `python -m backend.scripts.bootstrap` 会创建演示账号。会话与用户绑定，其他用户无法读取或删除。

### Redis 限流与 SQL 缓存

```env
RATE_LIMIT_ENABLED=true
RATE_LIMIT_PER_MINUTE=60
```

Redis 可用时采用分布式计数，并缓存相同只读 SQL 60 秒；Redis 不可用时限流自动退回单进程内存实现，健康接口的 `rate_limit_distributed` 会显示降级。

### Embedding

默认 `EMBEDDING_PROVIDER=hash`，无需联网。使用 OpenAI 兼容 Embedding 服务时配置：

```env
EMBEDDING_PROVIDER=openai
EMBEDDING_MODEL=text-embedding-3-small
EMBEDDING_API_KEY=
EMBEDDING_BASE_URL=
```

变更 Embedding 后必须重新调用 `POST /api/v1/documents/reindex`。

### 响应性能与流式输出

```env
FAST_MODE=true
DEEPSEEK_TIMEOUT_SECONDS=20
DEEPSEEK_MAX_RETRIES=1
CHROMA_CANDIDATE_LIMIT=30
CHROMA_RETRIEVAL_MODE=hybrid
```

`FAST_MODE=true` 时，数据库和文档路径直接返回工具结果，避免二次模型调用。设为 `false` 时，SSE 接口通过模型 `astream` 实时发送 `reply_delta` token；同步接口仍等待完整模型回复。快速模式中的本地结果不需要模型生成，因此会作为单个 `reply_delta` 立即发送。

### 服务检查

不启动 Docker 的情况下，可检查当前 `.env` 指向的服务：

```powershell
$env:PYTHONPATH="src"
python scripts/check_services.py
```

检查只执行 MySQL/Redis/Chroma 探针，不调用 DeepSeek 或 Tavily，不消耗模型额度。

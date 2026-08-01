# Vue 3 前端

## 启动

后端运行在 `http://127.0.0.1:8000` 时：

```powershell
npm install
npm run dev
```

Vite 开发服务器会把 `/api` 代理到后端。浏览器访问 `http://localhost:5173`。

如果前后端不在同一主机，复制 `.env.example` 为 `.env` 并设置：

```env
VITE_API_BASE_URL=http://后端地址:8000/api/v1
```

## 功能

- 会话创建、切换、搜索和删除；
- 历史消息恢复；
- POST SSE 流式聊天与停止生成；
- Markdown 表格、代码块和 HTML 安全清洗；
- LangGraph 路由、工具和 Trace 展示；
- Chroma 文档列表、重建索引和检索验证；
- MySQL、Redis、Chroma 和 DeepSeek 健康状态；
- 桌面端和移动端响应式布局。

## 可选登录

后端设置 `AUTH_ENABLED=true` 后，未登录请求会跳转 `/login`。默认演示账号来自后端的 `DEMO_USER_EMAIL` 和 `DEMO_USER_PASSWORD`，登录成功后 Token 保存在浏览器 `localStorage`，普通 HTTP 与 SSE 请求都会携带 Bearer Token。

## 验证

```powershell
npm test
npm run build
```

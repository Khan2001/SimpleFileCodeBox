# 与上游的差异

本仓库是 [vastsa/FileCodeBox](https://github.com/vastsa/FileCodeBox) 的精简修改版，基线为上游 `v2.9.0`（commit `42b2c29`）。
整体代码量变化：`36 files changed, +101 / −1451`。所有改动都是**删除功能**为主，另有 1 项新增能力。

上游以 [LGPL-3.0](./LICENSE) 发布，本修改版同样以 LGPL-3.0 发布，并依据 LGPL 要求在此说明所做的修改。

## 移除：MCP 上传通道

- 删除 `apps/base/mcp.py`（MCP Streamable HTTP 端点，231 行）
- `main.py` 不再注册 `mcp_router`，`/mcp` 路由不存在
- 配置项 `mcp_require_token` 从 `core/settings.py` 与 `apps/admin/config_service.py` 白名单移除
- 删除 `tests/test_mcp_upload.py`

## 移除：本地 / NAS 引用分享

- 删除 `apps/base/local_share.py`（`local-ref` 标记与引用判定）
- 删除 `apps/admin/local_files.py`（后台扫描本地目录建链的 `LocalFileService`）
- `apps/admin/dependencies.py` 去掉 `get_local_file_service`
- `apps/base/quota.py` 的 `owned_storage_queryset()` 不再排除 `local-ref` 行，配额 SQL 同步简化
- `build_select_detail()` 不再为 `local-ref` 走代理下载分支
- 删除 `tests/test_local_share.py`，裁剪 `tests/test_admin_read_paths.py`

## 移除：上传文件类型与魔数校验

- 删除 `apps/base/file_validation.py`（196 行）
- 上传路径不再调用 `validate_file_type` / `validate_upload_file` / `validate_header_bytes`
- 即：不再按扩展名白名单拦截，也不再校验文件头字节
- 删除 `tests/test_file_validation_negative.py`、`tests/test_issue_465_file_type.py`

## 移除：分片哈希一致性校验

- `core/storage/_base.py`：`_verify_and_hash_chunk()` 改为 `_hash_chunk()`，不再把分片实际哈希与数据库记录的 `chunk_hash` 比对
- 五个存储后端（`local` / `s3` / `webdav` / `onedrive` / `opendal`）随签名调整
- 整文件 SHA-256 仍计算，但只用于秒传去重与展示，**不再具备上传完整性校验作用**

## 新增：上传者 IP 审计

- `FileCodes` 增加 `uploader_ip` 列（`apps/base/migrations/migrations_009.py`，历史记录为 NULL）
- 文本、文件、分片、预签名四类上传接口写入 `uploader_ip`，并在响应 `detail` 中回显 `ip`
- 新增 `tests/test_uploader_ip.py`

> 注意：存储访问者 IP 属于个人数据。若部署给第三方使用，请在隐私政策中说明，或自行去掉响应里的 `ip` 回显。

## 界面：初始化向导扁平化

- `apps/base/setup_wizard.py` 的两个内联页面注入 CSS，禁用 `backdrop-filter`、`box-shadow`、`transition`、`animation`

## 已知未同步的部分

以下位置仍描述上游行为，尚未按本精简版调整：

- `readme_en.md` 与 `docs/`（VitePress 文档站仍有 MCP 指南）
- README 中的在线演示、Docker 镜像 `lanol/filecodebox`、文档站链接均指向上游
- `.github/workflows/` 仍是上游的 release-please / Docker 发布流水线，需要自己的 secrets 才能跑通

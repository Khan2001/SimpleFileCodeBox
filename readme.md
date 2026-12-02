# 与上游的差异

本仓库是 [vastsa/FileCodeBox](https://github.com/vastsa/FileCodeBox) 的精简修改版，基线为上游 `v2.9.0`（commit `42b2c29`）。

上游以 [LGPL-3.0](./LICENSE) 发布，本修改版同样以 LGPL-3.0 发布，并依据 LGPL 要求在此说明所做的修改。

## 移除：二维码、MCP 上传通道、本地 / NAS 引用分享、上传文件类型与校验、分片哈希一致性校验
- 去掉了局域网使用不需要且无用的功能。
- 去掉文件校验，防止带有加密水印的文件校验不通过无法上传。

## 新增：上传者 IP 记录
- 寄送文件成功后的弹窗中加入上传者 IP 显示，并在后台记录。
- 寄送文件成功后的弹窗中加入文件名的显示/隐藏切换按钮，避免拍照分享文件名敏感。

## 界面：全部组件扁平化
- 首次初始化界面、收发文件界面、后台管理界面去掉了原有的高级显示效果，适合在没有较好 GPU 的设备（飞腾D2000经测试，原版界面非常卡顿）上访问使用。
- 收发文件界面去掉了左下角的收发切换按钮，直接同时并列显示收发文件界面，避免用户误操作。

## 部署测试
- 在Ubuntu Server 24.04 LTS x86_64服务器、通过Docker 29.6.2部署测试成功，银河麒麟v10国防版（飞腾D2000 CPU、16GB内存）使用浏览器访问测试成功，界面流畅。

<div align="center">

<img src="./docs/public/logo_small.png" alt="FileCodeBox" width="96" />

# FileCodeBox

### 像取快递一样取文件

一个轻量、现代的自托管文件分享工具。无需注册，上传后获得口令，对方输入即可取件。

> **本仓库是精简修改版**：基于 [vastsa/FileCodeBox](https://github.com/vastsa/FileCodeBox) `v2.9.0` 修改。原项目以 [LGPL-3.0](./LICENSE) 发布，本修改版协议相同，所做的修改见本页开头与「关于前端主题」一节。

[使用文档](https://fcb-docs.aiuo.net/)　·　[English](./readme_en.md)

[![License](https://img.shields.io/github/license/vastsa/FileCodeBox?style=flat-square&color=111111)](./LICENSE)

<br />

<img src="./.github/images/readme/banner_zh.webp" alt="FileCodeBox" width="100%" />

</div>

## 开始使用

上游镜像 `lanol/filecodebox` **不包含**本仓库的改动，请自行构建：

```bash
docker build -t filecodebox-slim:local .
docker run -d --restart unless-stopped \
  -p 12345:12345 \
  -v ./data:/app/data \
  -e APP_ENV=production \
  -e LOG_LEVEL=warning \
  --log-opt max-size=10m \
  --log-opt max-file=3 \
  --name filecodebox \
  filecodebox-slim:local
```

访问 `http://localhost:12345`，完成首次初始化。

## 关于前端主题

上游仓库把 `themes/` 写进 `.gitignore`，构建镜像时才从 [vastsa/FileCodeBoxFronted](https://github.com/vastsa/FileCodeBoxFronted) 克隆并编译 2024 主题。本仓库的界面改动是直接修改主题构建产物，因此做了三处调整：

- `themes/2024/` 随仓库提交（`.gitignore` 改为只忽略 `themes/2023/`）
- `.dockerignore` 同步放开 `themes/2024/`
- `Dockerfile` 不再克隆构建 2024 主题，直接沿用仓库内的产物；2023 主题仍按需下载

也就是说，本仓库内置的 2024 主题是**压缩后的构建产物**，不是可读的前端源码。若要做二次前端开发，请回到上游前端仓库改源码后替换 `themes/2024/`。

## 简单，但足够强大

<table>
<tr>
<td width="33%" valign="top"><b>即传即取</b><br /><sub>文件与文本统一分享，支持拖拽、粘贴、批量与分片上传。</sub></td>
<td width="33%" valign="top"><b>按需失效</b><br /><sub>按时间、取件次数或永久保存，自动清理过期内容。</sub></td>
<td width="33%" valign="top"><b>数据自主</b><br /><sub>本地、S3、OneDrive、WebDAV 与 OpenDAL，数据留在自己的基础设施。</sub></td>
</tr>
</table>

## 从分享，到管理

<table>
<tr>
<td width="50%"><img src="./.github/images/readme/send.webp" alt="文件发送页面" /></td>
<td width="50%"><img src="./.github/images/readme/dashboard.webp" alt="管理仪表盘" /></td>
</tr>
</table>

<table>
<tr>
<td width="33%"><img src="./.github/images/readme/login.webp" alt="管理登录" /></td>
<td width="33%"><img src="./.github/images/readme/files.webp" alt="文件管理" /></td>
<td width="33%"><img src="./.github/images/readme/settings.webp" alt="系统设置" /></td>
</tr>
</table>

<div align="center">

`FastAPI`　`Vue 3`　`SQLite`　`Docker`　`S3`　`WebDAV`　`Dark Mode`

</div>

## 继续了解

- [快速开始](https://fcb-docs.aiuo.net/guide/getting-started) · 部署、初始化与升级
- [存储配置](https://fcb-docs.aiuo.net/guide/storage) · 本地与对象存储
- [安全设置](https://fcb-docs.aiuo.net/guide/security) · 限流、会话与访问保护
- [API 文档](https://fcb-docs.aiuo.net/api/) · 上传、取件与管理接口
- [前端源码](https://github.com/vastsa/FileCodeBoxFronted) · 当前 2024 主题

## 参与项目

本修改版的问题请在**当前仓库**提交；上游原版的功能问题请回到 [vastsa/FileCodeBox](https://github.com/vastsa/FileCodeBox/issues) 反馈。项目基于 [LGPL-3.0](./LICENSE) 发布。

## 免责声明

本项目仅供合法的文件与文本分享场景使用。请勿上传、存储或传播违法、侵权或未经授权的内容；使用者应自行承担部署、数据合规与内容管理责任。

<div align="center">

**如果 FileCodeBox 对你有帮助，欢迎点亮一个 Star。**

</div>

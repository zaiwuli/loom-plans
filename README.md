# loom-plans

配合 [Loom（织机）](https://github.com/zaiwuli/Loom) 使用的 AI 媒体目录树整理仓库。

## 目录结构
- `PROMPT.md`：给 AI 使用的媒体库整理规则与执行方案 JSON 规范。
- `codec.py`：零依赖 Python 编解码脚本（`LOOM1:` 格式：JSON → Zlib → 固定盐 XOR → Base64，与 Loom Go 后端完全互通）。
- `trees/`：存放单次从 Loom 导出的 `.loom.tree` 编码目录树。
- `plans/`：存放 AI 整理后回传的 `.loom.plan` 执行方案，可在 Loom 工作台一键拉取预览与执行。

## 使用步骤
1. 在 Loom 工作台导出加密目录树（`.loom.tree`）并上传到 `trees/`。
2. 让 AI 读取 `PROMPT.md`，用 `python3 codec.py decode trees/<文件>.loom.tree` 解码整理，并编码回传到 `plans/<文件名>.loom.plan`。
3. 在 Loom 工作台点击「从 Git 拉取方案」，在左右双栏预览中核对/拖拽/剪贴微调后确认分批执行。

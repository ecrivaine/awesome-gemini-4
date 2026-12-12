# 贡献与维护指南 (Contributing & Maintenance Guide)

[← English Home (README.md)](README.md) · [🇨🇳 中文主页 (README.zh-CN.md)](README.zh-CN.md)

感谢你对 **Awesome Gemini 4** 案例库的关注与贡献！本仓库致力于建设最完整、最系统、可持续维护的 **Gemini 4 全系（Neon / Carbon / Hydrogen / Argon）** 创意编程、3D 场景、游戏、Shader 与工程对比参考库。

---

## 仓库架构说明

为了解决传统超大型 Awesome List 手工改 Markdown 容易出现计数不一致、重复收录与检索困难的问题，本仓库采用**结构化数据驱动（Single Source of Truth）**架构：

```text
awesome-gemini-4/
├── data/
│   ├── cases.json                 # 核心结构化数据源（收录所有案例元数据）
│   └── schema.json                # JSON Schema 字段规范说明
├── scripts/
│   └── manage.py                  # 零第三方依赖 Python 维护脚本（校验 / 生成 / 统计 / 检索 / 新增）
├── README.md                      # 自动生成：默认英文主入口展示与分类导航
├── README.zh-CN.md                # 自动生成：简体中文主入口展示与分类导航
├── catalog/                       # 自动生成：按分类、按模型、按可玩状态的完整索引库
├── prompts/
│   └── community-prompts.md       # 手工维护：社区公开的真实原版 Prompt 归档
└── docs/                          # 手工维护：模型选型指南、Prompt 模板手册与生态全景索引
```

---

## 收录标准

1. **链接有效且公开可访问**：
   - 支持在线试玩页面（GitHub Pages / AI Studio / Vercel / Netlify / Gemini Share）、开源代码仓库，或包含实机演示视频的公开帖子（如 X / YouTube）。
2. **明确的模型版本归属**：
   - 请注明作品所使用的 Gemini 4 具体模型代号（`Neon`、`Carbon`、`Hydrogen`、`Argon`），同题横向评测可同时标注多个模型。
3. **技术或创意代表性**：
   - 包括但不限于：单 HTML 零外部资产游戏、Three.js / WebGL2 / WebGPU 场景、精密机械爆炸剖视图、自定义 GLSL 着色器、体素景观、高质量 SVG 动效或 Antigravity Swarm 多智能体工作流。

---

## 如何新增或更新案例

### 方式一：通过 CLI 工具或 `data/cases.json` 添加（推荐，自动同步全站索引）

只需本地安装 Python 3.9+（无需安装任何第三方 pip 包）：

1. **一行命令新增案例并自动重建文档**：
   ```bash
   python scripts/manage.py add \
     --title "Project Title" \
     --url "https://x.com/creator/status/1234567890" \
     --models "Neon" \
     --category "games" \
     --author "creator" \
     --tech "Single HTML,Three.js,GLSL" \
     --demo "https://example.github.io/demo/" \
     --desc "单 HTML 零外部依赖的 Three.js 太空射击游戏，含程序化音效。" \
     --featured
   ```
   > **注**：如果不加 `--featured`，该案例会自动归入对应 `catalog/*.md` 扩展归档与 `catalog/by-model.md`，避免主 `README.md` 无限膨胀；特别惊艳或附在线试玩的代表作可加上 `--featured` 同步展示在首页。

2. **或手动编辑 `data/cases.json` 后运行构建与校验**：
   ```bash
   python scripts/manage.py validate
   python scripts/manage.py build
   ```

### 可选分类 ID（`category` 字段）

| `category` 值 | 对应中文分类 | 对应目录文件 |
| :--- | :--- | :--- |
| `games` | 🎮 游戏与可玩世界 | `catalog/games.md` |
| `3d-scenes` | 🌍 3D 场景与交互体验 | `catalog/3d-scenes.md` |
| `voxels-architecture` | 🧱 体素世界与程序化建筑 | `catalog/voxels-architecture.md` |
| `mechanical-cutaways` | ⚙️ 机械工程、机器人与爆炸剖视图 | `catalog/mechanical-cutaways.md` |
| `shaders-particles` | ✨ Shader 着色器、粒子与生成艺术 | `catalog/shaders-particles.md` |
| `svg-motion-film` | 🎬 SVG 矢量、动态图形与代码短片 | `catalog/svg-motion-film.md` |
| `apps-tools-agents` | 🧰 交互应用、教学实验与智能体工作流 | `catalog/apps-tools-agents.md` |
| `comparisons` | ⚖️ 跨模型同题对比与评测基准 | `catalog/comparisons.md` |

---

### 方式二：轻量贡献（直接提交 Issue 或修改 Markdown）

如果你在 GitHub 网页端直接编辑而不方便运行本地脚本，也欢迎直接在 Pull Request 或 Issue 中按标准格式提供作品信息，维护者会在合并时同步录入 `data/cases.json`：

```markdown
- [作品名称](https://x.com/...) - `[Neon]` 简短准确的中文描述，注明核心技术亮点与模型版本。（@作者 ｜ [🕹️ 在线试玩](https://...)）
```

---

## 贡献真实 Prompt

如果创作者在原帖或评论区公开了完整的生成提示词：
1. 欢迎将原版提示词（保留原语种与原始格式）补充到 [`prompts/community-prompts.md`](prompts/community-prompts.md)，添加 `<a id="your-prompt-slug"></a>` 锚点与一行中文「复用看点」。
2. 在 `data/cases.json` 对应案例中填入 `"prompt_id": "your-prompt-slug"`，运行 `python scripts/manage.py build` 即可自动生成双向跳转链接并完成锚点校验。

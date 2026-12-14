# 🧭 Gemini 4 全系模型选型与能力对比指南 (Model Selection Guide)

> 面向创意编程、Three.js 3D 场景、单文件网页游戏、GLSL Shader、SVG 动效与多智能体工程的 **Gemini 4 系列模型（Neon / Carbon / Hydrogen / Argon）** 实战选型参考。

[← English Home (README.md)](../README.md) · [🇨🇳 中文主页 (README.zh-CN.md)](../README.zh-CN.md) · [🛠️ Prompt 实战手册](prompt-playbook.md) · [📜 真实 Prompt 原文库](../prompts/community-prompts.md) · [🌐 社区生态索引](ecosystem.md)

---

## 1. Gemini 4 家族演进与定位总览

2026 年秋冬季，Google DeepMind 依次发布了以元素命名的 **Gemini 4** 系列四大核心模型。它们并非简单的大小参数切分，而是在**推理深度、生成速度、单次任务成本与擅长领域**上各有鲜明分工：

| 模型代号 | 发布 / 状态时间线 | 核心定位 | 官方常规期价格 (Input / Output 每百万 Token) | 创意编程与工程强项 |
| :--- | :--- | :--- | :--- | :--- |
| **Gemini 4 Neon** | 2026-11-18 发布 | **主力全能旗舰 (Daily Frontier Workhorse)** | \$3.00 / \$15.00（缓存输入 \$0.15；Batch 档 \$1.50 / \$7.50） | **综合首选**：速度、成本与代码质量最均衡；极擅长单 HTML 零依赖 3D 游戏、WebGPU / GLSL 着色器、视频转游戏，以及在 Antigravity Swarm 中协同开发。 |
| **Gemini 4 Carbon** | 2026-10-28 发布<br>2026-12-01 转常规价 | **深度推理与长程旗舰 (Deep Reasoning Flagship)** | \$4.00 / \$20.00（缓存输入 \$0.20；首发期 \$2 / \$10 已于 11/30 结束） | **复杂结构之王**：Artificial Analysis 智商榜第一（59.4）；最擅长精密机械爆炸剖视图（腕表、V8/星型引擎、机械眼）、高密度体素世界、建筑剖切与跨工具确定性渲染管线。 |
| **Gemini 4 Hydrogen** | 2026-11-12 发布 | **高速高并发轻量先锋 (High-Speed & Efficiency)** | \$1.50 / \$7.50（缓存输入 \$0.075；支持四档思考深度） | **极速原型与交互教学**：1–15 分钟级快速游戏原型、交互式 3D 科普百科、Sim-to-Real 机器人控制脚本，以及作为 Swarm 并行执行工作节点。 |
| **Gemini 4 Argon** | 2026-10-13 公测<br>**2026-12-15 弃用并路由** | **初代创意先锋 (Deprecated → Carbon)** | **已宣布弃用**：2026-12-15 起请求自动路由至 `gemini-4-carbon` 并按 Carbon 计费 | **审美与动效积淀深厚**：1M Token 多模态上下文，社区积累了逾 400 个经过验证的 Three.js 场景、Web 合成器、SVG 动画与开源游戏库（如 `argon-games`）。 |

> **⚠️ 2026 年 12 月最新官方变更速递**：
> 1. **`gemini-4-argon` 正式弃用与自动路由（2026-12-01 公告 / 2026-12-15 生效）**：自 2026 年 12 月 15 日起，Google AI Studio 将移除 Argon 选单，所有发往 `gemini-4-argon` 的 API 请求将自动路由至 `gemini-4-carbon`。由于 Carbon 单轮消耗的思考 Token 更多，迁移老项目时建议显式改为 `gemini-4-neon`（兼顾速度与成本）或 `gemini-4-carbon`，并将 `max_output_tokens` 上调至 `32768`–`65536`。
> 2. **12 月初平台级新能力**：
>    - **`Gemini 4 Live`（`gemini-4-live`，2026-12-02）**：统一实时低延迟语音/视频对话（首响延迟 < 0.39 秒）与可调思考档位（`MINIMAL` / `LOW` / `MEDIUM` / `HIGH`），新增主动画面感知（Proactive Video）与 70+ 语种实时同传。
>    - **会话中途动态指令与工具热插拔（Interactions API `system_input`，2026-12-03）**：支持在多轮生成中途追加系统指令或动态增删工具（`added_tools` / `removed_tools`），且**不破坏已命中的隐式 Prompt Cache**（Carbon / Neon / Hydrogen 原生支持）。
>    - **12 小时 SSD 持久化隐式缓存（Durable Implicit Caching，2026-12-04）**：被内存驱逐的缓存前缀可免费加密保留在 SSD 中长达 12 小时，大幅降低长程多轮 3D 打磨与多智能体回归成本。
> 3. **Prompt Caching 计费与保底 TTL 规则预告（2026-12-11 公告 / 2027-01-12 生效）**：自 2027 年 1 月 12 日起，Gemini 4 全系写入缓存的输入 Token 将按 `1.25x` 基础输入单价计费，同时换取**保底 5 分钟 TTL 存活期**与**读取 95% 折扣（`0.05x`）**；若属于单轮独立生成（One-shot）且无需复用上下文，可在请求中设置 `cache_control: "off"` 回退至标准 `1.0x` 输入单价（Batch API 不受影响）。

---

## 2. 权威评测基准参考

> **数据说明**：以下数据均整理自官方技术博客与第三方公开榜单（Artificial Analysis、WebDev Arena、Vals AI、Mercor、Surge AI 等），反映特定评测快照下的表现。

| 评测基准 (Benchmark) | 评测维度 | Gemini 4 Neon | Gemini 4 Carbon | Gemini 4 Hydrogen / Argon | 同代外部旗舰参考 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Artificial Analysis Intelligence Index v5** | 综合推理能力 | 高推理档紧随第一梯队（平均耗时 ~21m） | **59.4（排名 #1）**（平均耗时 ~36m） | Argon High: 50.4 (#13) | Claude Opus 5.5 Max: 58.4 (#2)<br>GPT-6 Astra Max: 56.9 (#4) |
| **Vals Index** | 多领域真实任务 | **70.9%（总榜 #2）** | — | — | Claude Fable 5.2: 71.3% (#1) |
| **APEX-Agents (Mercor)** | 专业长程 Agent 任务 | **82.9% Pass@1**（均分 88.9%） | — | — | — |
| **Tuesday@Work (Surge AI)** | 职场综合复杂任务 | **71.6** | — | — | Claude Fable 5.2: 71.2 |
| **WebDev Arena** | 人类盲测网页/应用生成 | 顶级梯队（Design Arena 游戏开发 ~1395–1397 Elo） | **1768–1769 Elo（+89 Elo 跃升）** | Argon 奠定高视觉审美基线 | — |
| **Mini-Frontier-Lab (`arXiv:2612.17333`)** | 长程机器学习科研 Agent 前沿通过率 | **3.4%（Antigravity 环境并列前沿第一梯队）** | — | — | Claude Fable 5.2: **3.4%** |
| **CursorBench 4.1** | IDE 真实代码库修改 | **63.7%**（默认档） | — | Hydrogen: **57.3%** | — |
| **SEC-bench Pro / ExploitGym** | 漏洞挖掘与安全修复 | — | **88.2% / 54.8%（均为 SOTA）** | — | — |
| **Rapidata craftBench** | Minecraft 100 题三维代码建造人类盲测（200 万票） | **排名 #1** | **排名 #2** | Argon: **排名 #3** | 30 款主流大模型同场盲测 |
| **SandBase Pelican Test** | 鹈鹕骑车动态 SVG 盲测 | 极高还原度 | **3.81 / 5.0（排名 #1）** | Argon 同 ID 共享榜首 | GPT-6.1 Sol: 3.79 (#2)<br>Claude Opus 5.5: 3.46 (#4) |

---

## 3. 创意场景选型决策矩阵（自己做项目怎么选？）

当你准备动手制作一个新作品时，可以按以下场景直接对号入座：

1. **想在 10–30 分钟内一击（One-shot）做出好玩、高帧率的单 HTML 3D 游戏或 Shader？**
   - **首选 `Gemini 4 Neon`（High / xHigh）**。
   - **原因**：Neon 的生成速度比 Carbon 快约 40%–50%，Token 额度充裕，且对 Three.js、WebGL2、自定义 GLSL 水面/天空/分形 Shader 以及程序化 Web Audio 音效的整合度极高，极少出现半途截断或漏写交互逻辑的情况。
2. **想做「可透视、可剖切、可逐件爆炸拆解」的精密机械、建筑古迹或复杂体素景观？**
   - **首选 `Gemini 4 Carbon`（High）**。
   - **原因**：Carbon 的长链条空间几何推理能力最强，在多齿轮啮合转速比（如陀飞轮腕表、九缸星型发动机）、复杂建筑立面（如巴洛克钟楼、考文垂大教堂、霍格沃茨体素）以及「9 只水豚 + 6 件可用交互道具」这类多约束同屏任务中细节最扎实。
3. **想快速验证创意点子、做交互式教学课件，或用多智能体一次并行生成十几个小工具？**
   - **首选 `Gemini 4 Hydrogen`**（或 `Neon` 默认档）。
   - **原因**：响应延迟最低、单次试错成本极低，适合「先用 Hydrogen 跑通核心玩法循环，再用 Neon / Carbon 精修视觉光影与物理细节」的混合工作流。
4. **想复刻社区早期经典爆款动效、音画同步合成器，或参考成熟 Prompt？**
   - **参考 `Gemini 4 Argon` 案例库，并直接在 `Neon` 或 `Carbon` 上运行复刻**。
   - **原因**：Argon 积累了超过 400 个经过验证的创意 Prompt，绝大多数 Argon 的 Prompt 直接投喂给 Neon 或 Carbon 都能获得更精细的几何结构与更稳定的运行帧率。

---

## 4. 实战避坑与调用注意事项

- **务必拉满 `max_tokens`（防代码截断）**：
  Gemini 4 系列（尤其是 Carbon 与 Neon 高推理档）的内部思考（Thinking Tokens）与最终输出的 HTML/JS 代码共享 `max_tokens` 预算。生成单文件 3D 游戏或复杂 SVG 时，请务必将 `max_tokens` 设为上限（如 `65536`），否则代码可能在 `</html>` 闭合前被截断。
- **善用多轮迭代（Follow-up Prompts）而非迷信纯 One-shot**：
  社区评测用于横向公平对比时多采用「同词一击（One-shot）」，但实际创作中，**1 次基础架构生成 + 2～3 轮针对光影/粒子/手感/音效的定向迭代**，往往能让画面表现力产生质的飞跃（例如社区经典的城堡巨龙火焰从「9 个橙色方块」三轮进化到「逼真体积火焰」）。
- **大中型 3D 项目结合 Antigravity Swarm / Blender MCP**：
  当单文件纯程序化几何体难以表达高精度角色或自然地貌时，可在 Antigravity 中利用多智能体分工，或通过 Blender MCP 先由脚本生成 `.glb` 资产与烘焙贴图，再交由 Three.js 实时驱动。
- **区分单轮一击与多轮 Agent 合理配置 `cache_control`（应对 2027-01-12 缓存新规）**：
  在多轮修改大型单页 HTML 或运行 `/swarm` 时，保留默认缓存即可享受 5 分钟保底 TTL 与 95% 缓存读取折扣；而在批量跑互不共享前缀的独立 One-shot 评测脚本时，显式传入 `cache_control: "off"` 可省去 `1.25x` 缓存写入溢价。

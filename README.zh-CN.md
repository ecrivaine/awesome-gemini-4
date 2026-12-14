<div align="center">

<img src="assets/banner.svg" alt="Awesome Gemini" width="900">

<h3>用 Gemini 4（Neon · Carbon · Hydrogen · Argon）创造的可玩游戏、3D 世界、机械爆炸图与着色器画廊</h3>

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![Works](https://img.shields.io/badge/精选作品-1213-ec4899)](#contents) [![Playable](https://img.shields.io/badge/在线可玩与源码-211-10b981)](#playable-showcase) [![Prompts](https://img.shields.io/badge/真实开源_Prompt-227-f59e0b)](prompts/community-prompts.md) [![Updated](https://img.shields.io/badge/更新日期-2026--12--14-3b82f6)](data/cases.json) [![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey.svg)](LICENSE)

[🇺🇸 English](README.md) · **🇨🇳 简体中文** · [🌐 打开中文交互画廊](https://ecrivaine.github.io/awesome-gemini-4/index.html?lang=zh) · [🧭 模型选型指南](docs/model-guide.md) · [🛠️ Prompt 模板手册](docs/prompt-playbook.md) · [📜 原版 Prompt 库](prompts/community-prompts.md)

</div>

<a id="contents"></a>
## 📑 视觉导航 (Contents)

[⭐ 镇馆必看](#hall-of-fame) · [🕹️ 在线即玩](#playable-showcase) 211 · [⚖️ 同题巅峰对决](#visual-arena) 293 · [🎮 游戏与可玩世界](#games) 171 · [🌍 3D 场景与交互体验](#3d-scenes) 232 · [🧱 体素世界与程序化建筑](#voxels-architecture) 62 · [⚙️ 机械工程、机器人与爆炸剖视图](#mechanical-cutaways) 79 · [✨ Shader 着色器、粒子与生成艺术](#shaders-particles) 77 · [🎬 SVG 矢量、动态图形与代码短片](#svg-motion-film) 156 · [🧰 交互应用、教学实验与智能体工作流](#apps-tools-agents) 143 · [📚 手册与社区生态](#guides-ecosystem)

<table><tr>
<td width="25%" valign="top"><img src="assets/badges/neon.svg" height="16" alt="Neon"> <b><code>10 Ne</code></b><br><sub>高性价比主力全能旗舰：兼顾极快生成速度、充裕额度与顶级单文件 3D 游戏 / GLSL / Swarm 工程质量。</sub><br><sub><a href="catalog/by-model.md#gemini-4-neon"><b>浏览 547 个主模型案例 →</b></a></sub></td>
<td width="25%" valign="top"><img src="assets/badges/carbon.svg" height="16" alt="Carbon"> <b><code>6 C</code></b><br><sub>深度推理与长程复杂结构旗舰：擅长精密机械爆炸图、高密度体素景观、建筑剖面与跨工具确定性管线。</sub><br><sub><a href="catalog/by-model.md#gemini-4-carbon"><b>浏览 331 个主模型案例 →</b></a></sub></td>
<td width="25%" valign="top"><img src="assets/badges/hydrogen.svg" height="16" alt="Hydrogen"> <b><code>1 H</code></b><br><sub>高速低延迟普惠先锋：适合分钟级快速原型验证、交互式 3D 科普教学应用与大规模多智能体并发生成。</sub><br><sub><a href="catalog/by-model.md#gemini-4-hydrogen"><b>浏览 161 个主模型案例 →</b></a></sub></td>
<td width="25%" valign="top"><img src="assets/badges/argon.svg" height="16" alt="Argon"> <b><code>18 Ar</code></b><br><sub>Gemini 4 初代创意编程先锋：社区沉淀了丰富的可玩开源游戏（argon-games）、Three.js 动效与公开 Prompt（注：官方已宣布自 2026-12-15 起将 gemini-4-argon 自动路由至 Carbon，新项目建议迁移至 Neon 或 Carbon）。</sub><br><sub><a href="catalog/by-model.md#gemini-4-argon"><b>浏览 174 个主模型案例 →</b></a></sub></td>
</tr></table>

<a id="hall-of-fame"></a>
## ⭐ 镇馆必看 (Hall of Fame)

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/BeyondTheBoxCN/status/2126564246880223720"><img src="https://pbs.twimg.com/amplify_video_thumb/2125895890963689472/img/aaTEjyz8df3i5nan.jpg" width="100%" alt="Tide Atlas"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/BeyondTheBoxCN/status/2126564246880223720">Tide Atlas</a></b><br>
<sub><a href="https://x.com/BeyondTheBoxCN">@BeyondTheBoxCN</a> · <code>Single HTML</code> <code>Three.js</code> <code>WebGL2</code></sub><br>
<sub>融合巨型黑洞引力视觉与镜面海洋反射的 3D 探索游戏，采用 Three.js + WebGL2 + 自定义 GLSL，单 HTML 离线可玩。</sub><br>
<sub><a href="https://x.com/BeyondTheBoxCN/status/2126564246880223720">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://wrong-nebula.github.io/radiant"><img src="https://pbs.twimg.com/media/HYDNKyDbMAAepWa.jpg" width="100%" alt="Radiant-GI: Real-Time 3-Bounce Global Illumination for Three.js"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://wrong-nebula.github.io/radiant">Radiant-GI: Real-Time 3-Bounce Global Illumination for Three.js</a></b><br>
<sub><a href="https://x.com/WrongNebula">@WrongNebula</a> · <code>Three.js</code> <code>Path Tracing</code> <code>Real-Time GI</code></sub><br>
<sub>零预烘焙、实时 3 次弹射（3-bounce GPU patch path tracing）全局光照引擎 Radiant-GI，由 Gemini 4 Neon 驱动实现，附在线实时 Demo 与完整开源仓库。</sub><br>
<sub><a href="https://wrong-nebula.github.io/radiant"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/WrongNebula/status/2125937329248551253">▶ 原帖视频</a> · <a href="https://github.com/wrong-nebula/radiant">📦 源码</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/caffine_code/status/2124923310597349627"><img src="https://pbs.twimg.com/amplify_video_thumb/2124923168351817728/img/20k4T5VxR2U8nikJ.jpg" width="100%" alt="Live 2,001-Gate Silicon 8-bit CPU Running Breakout in Three.js"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/caffine_code/status/2124923310597349627">Live 2,001-Gate Silicon 8-bit CPU Running Breakout in Three.js</a></b><br>
<sub><a href="https://x.com/caffine_code">@caffine_code</a> · <code>Three.js</code> <code>Rust/WASM</code> <code>2001-Gate CPU</code></sub><br>
<sub>Gemini 4 Neon Extra High 一镜到底构建「从硅片到屏幕」计算机：Rust/WASM 模拟 2,001 个逻辑门的 8-bit CPU 在 Three.js 中运行打砖块，支持无极缩放到晶体管层并实时短路逻辑门引发游戏故障。</sub><br>
<sub><a href="https://x.com/caffine_code/status/2124923310597349627">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/argon-tennis/"><img src="https://raw.githubusercontent.com/ammaarreshi/argon-games/main/docs/screenshots/argon-tennis.png" width="100%" alt="Argon Tennis"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/argon-tennis/">Argon Tennis</a></b><br>
<sub><a href="https://github.com/ammaar">@ammaar</a> · <code>Three.js</code> <code>GLSL</code> <code>Web Audio</code></sub><br>
<sub>高速 3D 街机网球游戏，支持上旋/切削/高吊球物理、慢动作强力发球、1v1 联机，并可通过扫码将手机陀螺仪或摄像头手势变成体感球拍。</sub><br>
<sub><a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/argon-tennis/"><b>🕹️ 立即试玩</b></a> · <a href="https://github.com/ammaarreshi/argon-games/tree/main/argon-tennis">📦 项目仓库</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/noclipepe/status/2115556254101692515"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2115556254101692515.webp" width="100%" alt="Robotic Eye Blinking, Focusing &amp; Exploding into Parts"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/noclipepe/status/2115556254101692515">Robotic Eye Blinking, Focusing &amp; Exploding into Parts</a></b><br>
<sub><a href="https://x.com/noclipepe">@noclipepe</a> · <code>Three.js</code> <code>Exploded View</code> <code>Mechanical</code></sub><br>
<sub>Gemini 4 Carbon 标志性机械代表作：单条提示词约 30 分钟生成，仿生机械眼完成自然眨眼、光圈变焦后，沿轴线平滑爆炸拆解为数十个精密内部零件。</sub><br>
<sub><a href="https://x.com/noclipepe/status/2115556254101692515">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/SahilPanhotra/status/2125128391661871492"><img src="https://pbs.twimg.com/amplify_video_thumb/2125127738973642752/img/ofzDgLs1GAif3AhB.jpg" width="100%" alt="Shima Enaga Bird: 15,000 Custom GLSL Feathers in Single HTML"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/SahilPanhotra/status/2125128391661871492">Shima Enaga Bird: 15,000 Custom GLSL Feathers in Single HTML</a></b><br>
<sub><a href="https://x.com/SahilPanhotra">@SahilPanhotra</a> · <code>Single HTML</code> <code>Custom GLSL</code> <code>Agent Swarm</code></sub><br>
<sub>Antigravity + Gemini 4 Neon `/swarm` 在 644KB 单 HTML 中用纯数学 + 自定义 GLSL 渲染 1.5 万根羽毛（11 万根羽枝）的北海道银喉长尾山雀，含折射玻璃、体积丁达尔光与实时合成鸟鸣。</sub><br>
<sub><a href="https://x.com/SahilPanhotra/status/2125128391661871492">▶ 原帖视频</a> · <a href="https://github.com/SahilPanhotra/shima-enaga-3d">📦 源码</a> · <a href="prompts/community-prompts.md#neon-shima-enaga-glsl-feathers">📝 原版 Prompt (免费)</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/sonuv_dev/status/2126548176022958516"><img src="https://pbs.twimg.com/media/HYMESf9a8AE2au9.jpg" width="100%" alt="Pure GLSL Fractal Experience"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/sonuv_dev/status/2126548176022958516">Pure GLSL Fractal Experience</a></b><br>
<sub><a href="https://x.com/sonuv_dev">@sonuv_dev</a> · <code>Single HTML</code> <code>Pure GLSL</code> <code>Raymarching</code></sub><br>
<sub>单 HTML + 单个原生 GLSL 片元着色器（Fragment Shader），实时渲染无限分形穿梭、液态鎏金 Mandelbulb 与全息铬合金 Gyroids。</sub><br>
<sub><a href="https://x.com/sonuv_dev/status/2126548176022958516">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#neon-pure-glsl-fractal-experience">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/BitSharC/status/2125539554262397400"><img src="https://pbs.twimg.com/amplify_video_thumb/2125539408413851648/img/6DOpMqQ-3-3u9FPo.jpg" width="100%" alt="Sky Islands + Cable Car"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/BitSharC/status/2125539554262397400">Sky Islands + Cable Car</a></b><br>
<sub><a href="https://x.com/BitSharC">@BitSharC</a> · <code>Single HTML</code> <code>Three.js</code> <code>GLSL</code></sub><br>
<sub>单文件 Three.js 场景，包含悬空群岛、实时悬索物理缆车、自定义 GLSL 水体/瀑布/天空着色器与程序化 Web Audio 环境音效。</sub><br>
<sub><a href="https://x.com/BitSharC/status/2125539554262397400">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/IamEmily2050/status/2120605361615073681"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2120605361615073681.webp" width="100%" alt="Nocturne in D Minor — 3-Min 60fps Violin Concert Film"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/IamEmily2050/status/2120605361615073681">Nocturne in D Minor — 3-Min 60fps Violin Concert Film</a></b><br>
<sub><a href="https://x.com/IamEmily2050">@IamEmily2050</a> · <code>Three.js</code> <code>Headless Blender</code> <code>DSP Audio</code></sub><br>
<sub>在 Antigravity 中用 Gemini 4 Carbon 编排无头 Blender + Three.js + Node DSP + FFmpeg 生成的 3 分钟（10,800 帧无缝循环）月光沙龙小提琴独奏电影，琴弓触弦位置与真实采样音频包络精确耦合。</sub><br>
<sub><a href="https://x.com/IamEmily2050/status/2120605361615073681">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#solo-violin-salon-film">📝 原版 Prompt (免费)</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://ai.studio/apps/5f4a38fb-ee77-4099-8db3-8e1c4ea9e5be"><img src="https://media.skillry.dev/gemini-4-argon/2110056144475763072/preview.88f3c3a8dd47.webp" width="100%" alt="Interactive 3D Prehistoric Dinosaur Island"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://ai.studio/apps/5f4a38fb-ee77-4099-8db3-8e1c4ea9e5be">Interactive 3D Prehistoric Dinosaur Island</a></b><br>
<sub><a href="https://x.com/fanxing321">@fanxing321</a> · <code>Single HTML</code> <code>Three.js</code> <code>WebGL</code></sub><br>
<sub>高细节全交互 3D 史前恐龙岛，单文件实现火山地貌、动态水面与多品种恐龙行为动画，附完整 4,100 字工程级 Prompt 与在线试玩。</sub><br>
<sub><a href="https://ai.studio/apps/5f4a38fb-ee77-4099-8db3-8e1c4ea9e5be"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/fanxing321/status/2110056144475763072">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#dinosaur-island-threejs">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/0xBakeer/status/2126341156888092678"><img src="https://pbs.twimg.com/amplify_video_thumb/2126340616720121856/img/VcIpIy3Bz7DG9Lwv.jpg" width="100%" alt="5-Planet 3D Stewardship Game"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/0xBakeer/status/2126341156888092678">5-Planet 3D Stewardship Game</a></b><br>
<sub><a href="https://x.com/0xBakeer">@0xBakeer</a> · <code>Single HTML</code> <code>Three.js</code> <code>PBR Shader</code></sub><br>
<sub>单 HTML、零外部图片/音频、100% 程序化 Three.js + PBR Shader + Web Audio 构建的五行星生态经营管理游戏。</sub><br>
<sub><a href="https://x.com/0xBakeer/status/2126341156888092678">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/grand-theft-argon/"><img src="https://raw.githubusercontent.com/ammaarreshi/argon-games/main/docs/screenshots/grand-theft-argon.png" width="100%" alt="Grand Theft Argon"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/grand-theft-argon/">Grand Theft Argon</a></b><br>
<sub><a href="https://x.com/ammaar">@ammaar</a> · <code>Three.js</code> <code>Cel-Shading</code> <code>Procedural World</code></sub><br>
<sub>1986 霓虹漫画描边（Cel-shaded）风格的程序化无限流式 3D 开放世界动作游戏，可驾驶跑车、快艇、直升机并体验六星警匪追逐。</sub><br>
<sub><a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/grand-theft-argon/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/ammaar/status/2110057934516342918">▶ 原帖视频</a> · <a href="https://github.com/ammaarreshi/argon-games/tree/main/grand-theft-argon">📦 源码</a></sub>
</td>
</tr>
</table>

<a id="playable-showcase"></a>
## 🕹️ 在线即玩与开源精选 (Playable Right Now)

点击缩略图或「🕹️ 立即试玩」即可直接在浏览器中运行，无需配置环境。

<table>
<tr>
<td width="33%" valign="top">
<a href="https://neon-scramble.ai.studio"><img src="https://seo-single-frontend-1300249583.cos.ap-hongkong.myqcloud.com/artifacts/d897e92d3665b69e69e0a8560d0ea1bba746d109e40dc770068750bf47bb1e77/kit/gm-neon-08.webp" width="100%" alt="Neon Scramble"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://neon-scramble.ai.studio">Neon Scramble</a></b><br>
<sub><a href="https://x.com/Google">@Google</a> · <code>OpenStreetMap</code> <code>3D</code> <code>Runner</code></sub><br>
<sub>Google 将涩谷的街道、铁路和建筑轮廓从 OpenStreetMap 导入跑酷地图，玩家操控街景小人穿过十字路口。</sub><br>
<sub><a href="https://neon-scramble.ai.studio"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/Google/status/2123548127080656938">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://glass-works.ai/cameras"><img src="https://glass-works.ai/assets/cameras/503cx-v2.webp" width="100%" alt="GlassWorks Film Cameras"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://glass-works.ai/cameras">GlassWorks Film Cameras</a></b><br>
<sub><a href="https://x.com/trondw">@trondw</a> · <code>Three.js</code> <code>Optics</code> <code>Procedural Modeling</code></sub><br>
<sub>九款胶片相机和配套镜头按毫米尺度程序化建模。可检查机身、光圈与快门的联动，作者同时公开了源码。</sub><br>
<sub><a href="https://glass-works.ai/cameras"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/trondw/status/2126375249201783194">▶ 原帖视频</a> · <a href="https://github.com/TrondW/glassworks-cameras">📦 源码</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/anxuanng/status/2110819776281079978"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2110819776281079978.webp" width="100%" alt="Two Lighthouses in a Storm"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/anxuanng/status/2110819776281079978">Two Lighthouses in a Storm</a></b><br>
<sub><a href="https://x.com/anxuanng">@anxuanng</a> · <code>Blender</code> <code>Three.js</code> <code>Ocean</code></sub><br>
<sub>Argon 和 Opus 用 Blender 建模，再在 Three.js 中渲染风暴里的灯塔、通往海岬的小径和海浪。作者已公开两版代码。</sub><br>
<sub><a href="https://x.com/anxuanng/status/2110819776281079978">▶ 原帖视频</a> · <a href="https://github.com/Harrydtt/3d-builds/tree/main/works/2026-10-15-battle-lighthouse">📦 源码</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://codevember-2026-day-14.andrewvoirol.com/"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-hydrogen/main/previews/2122000359602196495.webp" width="100%" alt="Tension: A Rubber Band Ball"></a><br>
<img src="assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://codevember-2026-day-14.andrewvoirol.com/">Tension: A Rubber Band Ball</a></b><br>
<sub><a href="https://x.com/AI_Andrew">@AI_Andrew</a> · <code>WebGPU</code> <code>Three.js</code> <code>Soft Body</code></sub><br>
<sub>拖动一团互相缠绕的彩色橡皮筋，观察绷紧和松开时的形变。作品来自 Andrew Voirol 的 Codevember 第十四天。</sub><br>
<sub><a href="https://codevember-2026-day-14.andrewvoirol.com/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/AI_Andrew/status/2122000359602196495">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://vestigial-ruins.ai.studio"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2111932070079701238.webp" width="100%" alt="Vestigia: Five Ruins in 3D"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://vestigial-ruins.ai.studio">Vestigia: Five Ruins in 3D</a></b><br>
<sub><a href="https://x.com/soumyadesign">@soumyadesign</a> · <code>Three.js</code> <code>WebGL2</code> <code>GLSL</code></sub><br>
<sub>五处历史遗迹可以旋转查看。每座建筑附六个空间标注，SVG 信息层与 WebGL2 模型相互对应。</sub><br>
<sub><a href="https://vestigial-ruins.ai.studio"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/soumyadesign/status/2111932070079701238">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://spite.github.io/codevember-2026/13/"><img src="https://raw.githubusercontent.com/spite/codevember-2026/main/screenshots/13.jpg" width="100%" alt="Codevember 13: Labyrinth"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://spite.github.io/codevember-2026/13/">Codevember 13: Labyrinth</a></b><br>
<sub><a href="https://github.com/spite">@spite</a> · <code>Three.js</code> <code>WebGL2</code> <code>Maze</code></sub><br>
<sub>把滚珠迷宫刻到球体、圆环等十四种封闭曲面上，转动模型寻找通路。 Carbon 负责初版，Opus 5.5 完成后续制作。</sub><br>
<sub><a href="https://spite.github.io/codevember-2026/13/"><b>🕹️ 立即试玩</b></a> · <a href="https://github.com/spite/codevember-2026/blob/main/13/README.md">📦 项目仓库</a> · <a href="https://github.com/spite/codevember-2026/tree/main/13">📦 源码</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://luminabench.com/games/lumina-fighter-jets/"><img src="https://pbs.twimg.com/amplify_video_thumb/2123752394026569728/img/ZAO63gcgMrKdYGx9.jpg" width="100%" alt="Gemini 4 Neon Fighter Jets Game"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://luminabench.com/games/lumina-fighter-jets/">Gemini 4 Neon Fighter Jets Game</a></b><br>
<sub><a href="https://x.com/LuminaBench">@LuminaBench</a> · <code>Single HTML</code> <code>Three.js</code> <code>Zero Assets</code></sub><br>
<sub>单 HTML 文件、零外部资源、Three.js 一击完成的 3D 喷气式战斗机空战游戏，全程约 30 分钟生成。</sub><br>
<sub><a href="https://luminabench.com/games/lumina-fighter-jets/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/LuminaBench/status/2123778055860523447">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://feeling-free.wasmer.app/"><img src="https://pbs.twimg.com/amplify_video_thumb/2126559691723730944/img/vl7lCKS2buoMds0m.jpg" width="100%" alt="Video-to-Game Demo"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://feeling-free.wasmer.app/">Video-to-Game Demo</a></b><br>
<sub><a href="https://x.com/thebuggeddev">@thebuggeddev</a> · <code>Multimodal</code> <code>Three.js</code> <code>Video-to-Game</code></sub><br>
<sub>利用 Gemini 4 Neon 的多模态空间理解能力，直接将一段实拍/演示视频还原为可实时操作的 Three.js 3D 游戏。</sub><br>
<sub><a href="https://feeling-free.wasmer.app/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/thebuggeddev/status/2126560362988527728">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://wavedash.com/games/overwound"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2124815129057611854.webp" width="100%" alt="Perspective-Shifting Game"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://wavedash.com/games/overwound">Perspective-Shifting Game</a></b><br>
<sub><a href="https://x.com/chongdashu">@chongdashu</a> · <code>Three.js</code> <code>2.5D Hybrid</code> <code>Perspective Shift</code></sub><br>
<sub>支持侧视（2D 横版）与正视（3D 纵深）无缝切换解谜的 2D Sprite + 3D 环境混合创意游戏（类似《纸片马里奥》/《FEZ》机制）。</sub><br>
<sub><a href="https://wavedash.com/games/overwound"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/chongdashu/status/2124815129057611854">▶ 原帖视频</a></sub>
</td>
</tr>
</table>

<p align="center"><b><a href="catalog/playable-demos.md">查看全部 211 个在线可玩与独立开源作品 →</a></b></p>
<div align="right"><a href="#contents">↑ 返回目录</a></div>

<a id="visual-arena"></a>
## ⚖️ 同题巅峰对决 (Visual Model Arena)

双栏大图直观对比 **Neon / Carbon / Hydrogen / Argon** 与 **Claude Fable 5.2 / Opus 5.5、GPT-6.2** 在同一条 Prompt 下的实机画面、耗时与成本差异。

<table>
<tr>
<td width="50%" valign="top">
<a href="https://x.com/srikanthvaluri/status/2126385471421026546"><img src="https://pbs.twimg.com/amplify_video_thumb/2126384487567417344/img/xoTb4E-0wV6APm9y.jpg" width="100%" alt="Baroque Clock Tower Comparison (Carbon vs Neon vs Hydrogen)"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <img src="assets/badges/neon.svg" height="15" alt="Neon"> <img src="assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://x.com/srikanthvaluri/status/2126385471421026546">Baroque Clock Tower Comparison (Carbon vs Neon vs Hydrogen)</a></b><br>
<sub><a href="https://x.com/srikanthvaluri">@srikanthvaluri</a> · <code>Three.js</code> <code>Cross-Model</code> <code>Architecture</code></sub><br>
<sub>Gemini 4 家族内部同题大考：Carbon / Neon / Hydrogen 在同一 Prompt 下构建华丽巴洛克 3D 钟楼的几何精细度、材质光影与耗时对比。</sub><br>
<sub><a href="https://x.com/srikanthvaluri/status/2126385471421026546">▶ 原帖视频</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://x.com/JamesMalsawm/status/2126141458763665525"><img src="https://pbs.twimg.com/amplify_video_thumb/2125979325615009792/img/ckJUz8ICznZVWCt4.jpg" width="100%" alt="Claude Opus 5.5 vs Gemini 4 Neon WebGPU Benchmark"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/JamesMalsawm/status/2126141458763665525">Claude Opus 5.5 vs Gemini 4 Neon WebGPU Benchmark</a></b><br>
<sub><a href="https://x.com/JamesMalsawm">@JamesMalsawm</a> · <code>WebGPU</code> <code>Cost &amp; Speed Benchmark</code></sub><br>
<sub>同题从零构建交互式 WebGPU 体验硬核实测：Claude Opus 5.5 耗时 54 分 05 秒（成本 $13.45），Gemini 4 Neon 仅耗时 5 分 32 秒（成本 $0.077，省 174 倍）。</sub><br>
<sub><a href="https://x.com/JamesMalsawm/status/2126141458763665525">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://x.com/thebuggeddev/status/2124387668461236268"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2124387668461236268.webp" width="100%" alt="Carbon vs Neon Procedural Fire Lookout Tower (WebGPU)"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/thebuggeddev/status/2124387668461236268">Carbon vs Neon Procedural Fire Lookout Tower (WebGPU)</a></b><br>
<sub><a href="https://x.com/thebuggeddev">@thebuggeddev</a> · <code>WebGPU</code> <code>Image-to-3D</code> <code>Procedural</code></sub><br>
<sub>同任务同迭代次数对比：把水彩插画转成程序化 3D 森林火警瞭望塔 WebGPU 场景——Neon 更快更省且色彩构图更忠实原图，Carbon 建筑结构更完整但耗时更长。</sub><br>
<sub><a href="https://x.com/thebuggeddev/status/2124387668461236268">▶ 原帖视频</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://x.com/ottollm/status/2116577106238873765"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2116577106238873765.webp" width="100%" alt="9 Capybaras Hot Spring Onsen (Carbon vs Claude Opus 5.5)"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/ottollm/status/2116577106238873765">9 Capybaras Hot Spring Onsen (Carbon vs Claude Opus 5.5)</a></b><br>
<sub><a href="https://x.com/ottollm">@ottollm</a> · <code>Three.js</code> <code>One-Shot Benchmark</code> <code>Physics</code></sub><br>
<sub>社区经典定量剧本盲测（「温泉里 9 只水豚 + 6 件可用道具 + 气泡升空收尾，一击无修改」）：Carbon 自然分布 9 只水豚各司其职并完整搭建日式温泉池，对比 Opus 5.5。</sub><br>
<sub><a href="https://x.com/ottollm/status/2116577106238873765">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://dromexa.app/versus/cafe-racer/"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2115802517942497491.webp" width="100%" alt="Café Racer X-Ray, Cutaway &amp; Explode (Carbon vs Opus 5.5)"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://dromexa.app/versus/cafe-racer/">Café Racer X-Ray, Cutaway &amp; Explode (Carbon vs Opus 5.5)</a></b><br>
<sub><a href="https://x.com/dromexa">@dromexa</a> · <code>Three.js</code> <code>Exploded View</code> <code>One-Shot</code></sub><br>
<sub>同一提示词要求「可 X 光透视、剖切、逐件爆炸平铺的复古改装摩托车」：直观对比 Gemini 4 Carbon 与 Claude Opus 5.5 的车架发动机造型还原度。</sub><br>
<sub><a href="https://dromexa.app/versus/cafe-racer/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/dromexa/status/2115802517942497491">▶ 原帖视频</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://x.com/olezhavich/status/2116606788241969445"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2116606788241969445.webp" width="100%" alt="9-Cylinder Radial Aircraft Engine Cutaway (4-Model Battle)"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/olezhavich/status/2116606788241969445">9-Cylinder Radial Aircraft Engine Cutaway (4-Model Battle)</a></b><br>
<sub><a href="https://x.com/olezhavich">@olezhavich</a> · <code>Three.js</code> <code>Mechanical Kinematics</code> <code>4-Model Eval</code></sub><br>
<sub>四模型同测「九缸星型航空发动机动态剖视图」：对比 Gemini 4 Carbon（画面最锐利精致）、Argon（光影氛围最佳）、Claude Opus 5.5（进排气管道工程感）与 GPT-6.1 Sol 的点火连杆运动。</sub><br>
<sub><a href="https://x.com/olezhavich/status/2116606788241969445">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#comp-9-cylinder-radial-engine">📝 原版 Prompt (免费)</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://x.com/IndependentEco/status/2123169526619758996"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/posters/case-59-1-8644c701cdea.jpg" width="100%" alt="Sword &amp; Shield 3D Combat Scene (Neon vs Claude Fable 5.2)"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/IndependentEco/status/2123169526619758996">Sword &amp; Shield 3D Combat Scene (Neon vs Claude Fable 5.2)</a></b><br>
<sub><a href="https://x.com/IndependentEco">@IndependentEco</a> · <code>Three.js</code> <code>Combat Prototype</code> <code>Fable Comparison</code></sub><br>
<sub>近战冷兵器剑盾挥砍与格挡游戏原型实测：同屏对比 Gemini 4 Neon 与 Claude Fable 5.2 的角色动作打击感与镜头震动反馈。</sub><br>
<sub><a href="https://x.com/IndependentEco/status/2123169526619758996">▶ 原帖视频</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://x.com/teddyaisi/status/2123627618146959641"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/daily/2026-11-20/posters/case-100-1-201a20be9461.jpg" width="100%" alt="Kyoto Dawn Torii &amp; Bamboo Grove Walkthrough (Neon vs Astra)"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/teddyaisi/status/2123627618146959641">Kyoto Dawn Torii &amp; Bamboo Grove Walkthrough (Neon vs Astra)</a></b><br>
<sub><a href="https://x.com/teddyaisi">@teddyaisi</a> · <code>Three.js</code> <code>Volumetric Fog</code> <code>Walkthrough</code></sub><br>
<sub>20 秒黎明晨雾中的京都千本鸟居与竹林第一人称 Three.js 漫游对比：上下分屏展示 Gemini 4 Neon 与 GPT-6.2 Astra 的丁达尔体积光与地面材质。</sub><br>
<sub><a href="https://x.com/teddyaisi/status/2123627618146959641">▶ 原帖视频</a></sub>
</td>
</tr>
</table>

<details>
<summary><b>展开更多同题对决精选 (21 组)</b></summary>

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/anxuanng/status/2110819776281079978"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2110819776281079978.webp" width="100%" alt="Two Lighthouses in a Storm"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/anxuanng/status/2110819776281079978">Two Lighthouses in a Storm</a></b><br>
<sub><a href="https://x.com/anxuanng">@anxuanng</a> · <code>Blender</code> <code>Three.js</code> <code>Ocean</code></sub><br>
<sub>Argon 和 Opus 用 Blender 建模，再在 Three.js 中渲染风暴里的灯塔、通往海岬的小径和海浪。作者已公开两版代码。</sub><br>
<sub><a href="https://x.com/anxuanng/status/2110819776281079978">▶ 原帖视频</a> · <a href="https://github.com/Harrydtt/3d-builds/tree/main/works/2026-10-15-battle-lighthouse">📦 源码</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/SPAC89/status/2123171830739632189"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/posters/case-27-1-c7804af5b07a.jpg" width="100%" alt="3D Gear Train Across Models &amp; Reasoning Levels"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/SPAC89/status/2123171830739632189">3D Gear Train Across Models &amp; Reasoning Levels</a></b><br>
<sub><a href="https://x.com/SPAC89">@SPAC89</a> · <code>Three.js</code> <code>Gear Mesh</code> <code>Reasoning Levels</code></sub><br>
<sub>横向对比 Gemini 4 Neon、Carbon 与 GPT-6.2 Astra / Sol 在不同推理强度档位下的 3D 多级齿轮系啮合精度。</sub><br>
<sub><a href="https://x.com/SPAC89/status/2123171830739632189">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/Super_Nius/status/2123162610254442796"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/posters/case-15-1-444e97e2290b.jpg" width="100%" alt="Pelican Cycling Across Neon, Hydrogen, Astra &amp; Sol"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <img src="assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://x.com/Super_Nius/status/2123162610254442796">Pelican Cycling Across Neon, Hydrogen, Astra &amp; Sol</a></b><br>
<sub><a href="https://x.com/Super_Nius">@Super_Nius</a> · <code>SVG / Three.js</code> <code>Pelican Benchmark</code></sub><br>
<sub>经典「鹈鹕骑自行车」测试在 Gemini 4 Neon、Hydrogen 与 GPT-6.2 Astra / Sol 四款模型上的同屏动作流畅度与车架结构对比。</sub><br>
<sub><a href="https://x.com/Super_Nius/status/2123162610254442796">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/0xRhinoX/status/2115891194383200515"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2115891194383200515.webp" width="100%" alt="Rainbow Jelly Cut, Nail &amp; Torch (Carbon vs Opus 5.5)"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/0xRhinoX/status/2115891194383200515">Rainbow Jelly Cut, Nail &amp; Torch (Carbon vs Opus 5.5)</a></b><br>
<sub><a href="https://x.com/0xRhinoX">@0xRhinoX</a> · <code>Three.js</code> <code>Soft-Body Physics</code> <code>Caustics</code></sub><br>
<sub>多物理动词压力测试（「可切割、钉入、喷枪炙烤的彩虹果冻」）：Carbon 耗时 32 分钟（$4.30）实现彩色焦散投影，对比 Opus 5.5（80 分钟 / $14.00）。</sub><br>
<sub><a href="https://x.com/0xRhinoX/status/2115891194383200515">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/petergyang/status/2123620968568676457"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/daily/2026-11-20/posters/case-102-1-50188e47a613.jpg" width="100%" alt="Shibuya Crossing at Night (Neon vs Claude Opus 5.5)"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/petergyang/status/2123620968568676457">Shibuya Crossing at Night (Neon vs Claude Opus 5.5)</a></b><br>
<sub><a href="https://x.com/petergyang">@petergyang</a> · <code>Three.js</code> <code>Urban Night</code> <code>Reflections</code></sub><br>
<sub>东京涩谷十字路口雨夜霓虹街景同题对比：展示 Gemini 4 Neon 与 Claude Opus 5.5 在建筑广告牌发光、湿滑路面反射与行人车流调度上的差异。</sub><br>
<sub><a href="https://x.com/petergyang/status/2123620968568676457">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/DesignArena/status/2123220446074253768"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/posters/case-50-1-d867d8d5e6d7.jpg" width="100%" alt="Alpine Ski Hut One-Pass (Neon vs Argon)"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/DesignArena/status/2123220446074253768">Alpine Ski Hut One-Pass (Neon vs Argon)</a></b><br>
<sub><a href="https://x.com/DesignArena">@DesignArena</a> · <code>Three.js</code> <code>Snow Shader</code> <code>Generation Leap</code></sub><br>
<sub>DesignArena 发布的阿尔卑斯雪山木屋单次直出并排对比，直观展现 Gemini 4 Neon 相比初代 Argon 在积雪屋顶细节与木质暖光上的进化。</sub><br>
<sub><a href="https://x.com/DesignArena/status/2123220446074253768">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/semichenkko/status/2116198626187706722"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2116198626187706722.webp" width="100%" alt="Voxel Castle &amp; Dragon Across 4 Follow-Up Prompts"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/semichenkko/status/2116198626187706722">Voxel Castle &amp; Dragon Across 4 Follow-Up Prompts</a></b><br>
<sub><a href="https://x.com/semichenkko">@semichenkko</a> · <code>Three.js</code> <code>Iterative Prompting</code> <code>Particle Fire</code></sub><br>
<sub>极具启发性的多轮迭代实录：展示同一座城堡巨龙场景在连续 4 轮追问提示下，龙息火焰如何从最初的「9 个橙色方块」蜕变为震撼的动态粒子烈焰。</sub><br>
<sub><a href="https://x.com/semichenkko/status/2116198626187706722">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#comp-castle-dragon-iterative-prompts">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/leo114119/status/2124746198141849605"><img src="https://pbs.twimg.com/amplify_video_thumb/2124745788014333952/img/MZOgsqRT85BAttLg.jpg" width="100%" alt="GLM 5.4 vs Gemini 4 Hydrogen Glass Mechanical Peacock SVG"></a><br>
<img src="assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://x.com/leo114119/status/2124746198141849605">GLM 5.4 vs Gemini 4 Hydrogen Glass Mechanical Peacock SVG</a></b><br>
<sub><a href="https://x.com/leo114119">@leo114119</a> · <code>SVG Animation</code> <code>Cross-Model Benchmark</code></sub><br>
<sub>同题「琉璃机械孔雀开屏」SVG 前端动画对比：GLM 5.4 耗时约 1 小时呈现出逼真琉璃金属光影质感，Gemini 4 Hydrogen 仅需数分钟极速出片但画面偏扁平设计感。</sub><br>
<sub><a href="https://x.com/leo114119/status/2124746198141849605">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/blmario669/status/2126124715924431185"><img src="assets/banner.svg" width="100%" alt="山海经归墟禁地：Neon、Astra 与 Opus"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/blmario669/status/2126124715924431185">山海经归墟禁地：Neon、Astra 与 Opus</a></b><br>
<sub><a href="https://x.com/blmario669">@blmario669</a> · <code>Benchmark</code> <code>3D</code></sub><br>
<sub>Neon、Astra 6.1 与 Opus 5.5 按同一份分镜，用代码做血月禁地里的巨角异兽短片，比雾气、鳞甲裂纹和巨物尺度。</sub><br>
<sub><a href="https://x.com/blmario669/status/2126124715924431185">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#comp-shanhaijing-guixu-3d-film-arena">📝 原版 Prompt (免费)</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://lab.finiyang.com/#forbidden-tower:split"><img src="assets/banner.svg" width="100%" alt="故宫角楼：Astra vs Neon 斗拱爆炸"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://lab.finiyang.com/#forbidden-tower:split">故宫角楼：Astra vs Neon 斗拱爆炸</a></b><br>
<sub><a href="https://x.com/FiniYang">@FiniYang</a> · <code>Benchmark</code> <code>3D</code></sub><br>
<sub>Astra 与 Neon 零外部模型复刻故宫角楼，一边塞进约 257 万三角面的博物馆图鉴，一边做飞雪宫灯和榫卯斗拱爆炸拆解，网页里可同屏旋转。</sub><br>
<sub><a href="https://lab.finiyang.com/#forbidden-tower:split"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/FiniYang/status/2126224946619888016">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/aijoey/status/2127076289823813762"><img src="assets/banner.svg" width="100%" alt="Cutaway Espresso Machine: Neon vs Opus"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/aijoey/status/2127076289823813762">Cutaway Espresso Machine: Neon vs Opus</a></b><br>
<sub><a href="https://x.com/aijoey">@aijoey</a> · <code>Three.js</code></sub><br>
<sub>Neon 与 Opus 5.5 同题用 Three.js 做可玩的博物馆级透明剖视意式咖啡机和微型吧台，机器内部的管路和机构才是主角。</sub><br>
<sub><a href="https://x.com/aijoey/status/2127076289823813762">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#comp-cutaway-espresso-machine-neon-vs-opus">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/xsj0413/status/2126898164896850228"><img src="assets/banner.svg" width="100%" alt="大闹天宫纯代码四模对决"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/xsj0413/status/2126898164896850228">大闹天宫纯代码四模对决</a></b><br>
<sub><a href="https://x.com/xsj0413">@xsj0413</a> · <code>Benchmark</code> <code>3D</code></sub><br>
<sub>Neon、Astra、Opus 5.5 与 Sonnet 各用纯代码一次直出 60 秒《大闹天宫》，画面、配乐和卡点全部自己写，禁止图像和视频生成模型。</sub><br>
<sub><a href="https://x.com/xsj0413/status/2126898164896850228">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#comp-havoc-in-heaven-code-film-4-models">📝 原版 Prompt (免费)</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/teddyaisi/status/2129068450081292694"><img src="assets/banner.svg" width="100%" alt="Comparison of models building a brass clockwork orrery"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/teddyaisi/status/2129068450081292694">Comparison of models building a brass clockwork orrery</a></b><br>
<sub><a href="https://x.com/teddyaisi">@teddyaisi</a> · <code>WebGPU</code> <code>TSL</code> <code>Three.js</code></sub><br>
<sub>四款旗舰模型（Gemini 4 Neon $11.27 / Carbon $11.84 / Claude Opus 5.5 $41.57 / GPT-6.2 Astra $19.05）经 3 轮视觉反馈使用 Three.js WebGPU 与 TSL 着色语言构建「午夜雷雨维多利亚天文台内的写实黄铜发条太阳系仪」巅峰对决。</sub><br>
<sub><a href="https://x.com/teddyaisi/status/2129068450081292694">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#comp-victorian-brass-clockwork-orrery-webgpu-tsl">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/teddyaisi/status/2129454770297688133"><img src="assets/banner.svg" width="100%" alt="Model comparison generating 3D Gaussian splatting diorama"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/teddyaisi/status/2129454770297688133">Model comparison generating 3D Gaussian splatting diorama</a></b><br>
<sub><a href="https://x.com/teddyaisi">@teddyaisi</a> · <code>3DGS</code></sub><br>
<sub>零网格、零 `.ply` 扫描文件与零外部贴图条件下，同题对比 Gemini 4 Neon、Carbon、Claude Opus 5.5 与 GPT-6.2 Astra 从零手写实时 3D 高斯泼溅（15 万–36 万颗程序化高斯点）叠加 400×400 拜耳抖动像素风渲染「雨夜拉面小巷微缩景箱」。</sub><br>
<sub><a href="https://x.com/teddyaisi/status/2129454770297688133">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#comp-rainy-ramen-alley-from-scratch-3dgs-bayer-dither">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/muku_sns/status/2123350518856597619"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2123350518856597619.webp" width="100%" alt="Tokyo Station in the Snow"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/muku_sns/status/2123350518856597619">Tokyo Station in the Snow</a></b><br>
<sub><a href="https://x.com/muku_sns">@muku_sns</a> · <code>Three.js</code> <code>Single HTML</code> <code>Architecture</code></sub><br>
<sub>四个模型各交付一份单文件 Three.js 东京站雪景，比较车站立面、积雪和夜间窗灯。</sub><br>
<sub><a href="https://x.com/muku_sns/status/2123350518856597619">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/anxuanng/status/2110713337407574314"><img src="https://raw.githubusercontent.com/Harrydtt/3d-builds/main/works/2026-10-11-spider-opus-vs-argon/poster.jpg" width="100%" alt="Steam Spider Walk Cycle"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/anxuanng/status/2110713337407574314">Steam Spider Walk Cycle</a></b><br>
<sub><a href="https://x.com/anxuanng">@anxuanng</a> · <code>Blender</code> <code>Three.js</code> <code>Inverse Kinematics</code></sub><br>
<sub>同一张参考图交给 Argon 和 Opus，分别在 Blender 搭建蒸汽机械蜘蛛，再用 Three.js 和逆向运动学驱动步态。</sub><br>
<sub><a href="https://x.com/anxuanng/status/2110713337407574314">▶ 原帖视频</a> · <a href="https://github.com/Harrydtt/3d-builds/tree/main/works/2026-10-11-spider-opus-vs-argon">📦 源码</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/WalterVoell/status/2132457453652410421"><img src="https://pbs.twimg.com/amplify_video_thumb/2132455807857967105/img/egNov7qVRKHuXAGW.jpg" width="100%" alt="WebGPU Godzilla Boss Fight: GPT-6.3 Astra vs Antigravity Gemini 4 Swarm"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <img src="assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://x.com/WalterVoell/status/2132457453652410421">WebGPU Godzilla Boss Fight: GPT-6.3 Astra vs Antigravity Gemini 4 Swarm</a></b><br>
<sub><a href="https://x.com/WalterVoell">@WalterVoell</a> · <code>WebGPU</code> <code>Antigravity Swarm</code> <code>3D Game</code></sub><br>
<sub>同一提示词、零手动修 Bug 对比 GPT-6.3 Astra 与 Antigravity Gemini 4 多智能体集群（2×Neon + 6×Hydrogen）生成的马斯特里赫特城市 WebGPU 哥斯拉 Boss 战，具备约 60 FPS 实时反射与完整战术 HUD。</sub><br>
<sub><a href="https://x.com/WalterVoell/status/2132457453652410421">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/Doctorarii/status/2132292481337200847"><img src="https://pbs.twimg.com/amplify_video_thumb/2132290080169402368/img/pgsbYvwgqhWE8lzL.jpg" width="100%" alt="One-Shot Blender Game Monster Sculpt, Rig &amp; Export: Astra 6.3 vs Carbon vs Fable 5.2"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/Doctorarii/status/2132292481337200847">One-Shot Blender Game Monster Sculpt, Rig &amp; Export: Astra 6.3 vs Carbon vs Fable 5.2</a></b><br>
<sub><a href="https://x.com/Doctorarii">@Doctorarii</a> · <code>Blender</code> <code>Rigging</code> <code>Benchmark</code></sub><br>
<sub>仅凭一张怪物设定图与单句原版提示词，对比 GPT-6.3 Astra、Gemini 4 Carbon 与 Claude Fable 5.2 在 Blender 中一次性雕刻、贴图、骨骼绑定并导出游戏可用怪物资产；Carbon 耗时约 26 分钟并交付 4 段动作动画（附公开原版提示词）。</sub><br>
<sub><a href="https://x.com/Doctorarii/status/2132292481337200847">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#comp-one-shot-blender-monster-rig-astra-carbon-fable">📝 原版 Prompt (免费)</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://kostikoneuro.github.io/neon-vs-opus-gta/"><img src="assets/banner.svg" width="100%" alt="6-Stage Open-World Browser GTA Challenge: Gemini 4 Neon vs Claude Opus 5.5"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://kostikoneuro.github.io/neon-vs-opus-gta/">6-Stage Open-World Browser GTA Challenge: Gemini 4 Neon vs Claude Opus 5.5</a></b><br>
<sub><a href="https://github.com/KostiKoNeuro">@KostiKoNeuro</a> · <code>Three.js</code> <code>Open World</code> <code>Playable Benchmark</code></sub><br>
<sub>六阶段连续迭代开放世界网页版 GTA 同题对决（从零建 3D 城市、行人车流、犯罪追缉玩法、按玩家吐槽修 Bug、小地图本地化到游戏内实机预告片），每阶段仅一条提示词无人工提示，全部六个阶段均支持浏览器直接试玩并开源提示词与代码。</sub><br>
<sub><a href="https://kostikoneuro.github.io/neon-vs-opus-gta/"><b>🕹️ 立即试玩</b></a> · <a href="https://github.com/KostiKoNeuro/neon-vs-opus-gta">📦 项目仓库</a> · <a href="https://github.com/KostiKoNeuro/neon-vs-opus-gta/tree/main/06-trailer/neon">📦 源码</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://kostikoneuro.github.io/gemini-carbon-vs-fable-5-2/"><img src="assets/banner.svg" width="100%" alt="Arcade Racer, Voxel Night-Market &amp; Intro (2:1): Gemini 4 Carbon vs Claude Fable 5.2"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://kostikoneuro.github.io/gemini-carbon-vs-fable-5-2/">Arcade Racer, Voxel Night-Market &amp; Intro (2:1): Gemini 4 Carbon vs Claude Fable 5.2</a></b><br>
<sub><a href="https://github.com/KostiKoNeuro">@KostiKoNeuro</a> · <code>Three.js</code> <code>Voxel Diorama</code> <code>Playable Benchmark</code></sub><br>
<sub>Gemini 4 Carbon 与 Claude Fable 5.2 单次提示词零修改三项盲测（80 年代霓虹街机赛车、深圳夜市 3D 体素微缩漫游、10 秒频道片头），Carbon 以 2:1 获胜（拿下赛车与体素夜市），全套作品均可在浏览器直接试玩并开源。</sub><br>
<sub><a href="https://kostikoneuro.github.io/gemini-carbon-vs-fable-5-2/"><b>🕹️ 立即试玩</b></a> · <a href="https://github.com/KostiKoNeuro/gemini-carbon-vs-fable-5-2">📦 项目仓库</a> · <a href="https://github.com/KostiKoNeuro/gemini-carbon-vs-fable-5-2/tree/main/prompts">📦 源码</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://kostikoneuro.github.io/ai-horror-games/episode-2-five-nights/gemini-4-argon/"><img src="https://raw.githubusercontent.com/KostiKoNeuro/ai-horror-games/main/media/ep2_argon.jpg" width="100%" alt="Five Nights Survival Horror Challenge ($25 / 3h): Gemini 4 Argon vs Opus 5.5 vs Kimi K3.1"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://kostikoneuro.github.io/ai-horror-games/episode-2-five-nights/gemini-4-argon/">Five Nights Survival Horror Challenge ($25 / 3h): Gemini 4 Argon vs Opus 5.5 vs Kimi K3.1</a></b><br>
<sub><a href="https://github.com/KostiKoNeuro">@KostiKoNeuro</a> · <code>Survival Horror</code> <code>Web Audio</code> <code>Playable Benchmark</code></sub><br>
<sub>限定每款模型 25 美元预算与 3 小时独立构建全离线《玩具熊的五夜后宫》风格万圣节披萨店恐怖生存网页游戏（含监控切换、双门电力消耗与 3 个差异化 AI 玩偶行为树，程序化或自生成全部音画资产），可直接在线试玩 Gemini 4 Argon 完整关卡并查看源码。</sub><br>
<sub><a href="https://kostikoneuro.github.io/ai-horror-games/episode-2-five-nights/gemini-4-argon/"><b>🕹️ 立即试玩</b></a> · <a href="https://github.com/KostiKoNeuro/ai-horror-games">📦 项目仓库</a> · <a href="https://github.com/KostiKoNeuro/ai-horror-games/tree/main/episode-2-five-nights/gemini-4-argon">📦 源码</a></sub>
</td>
</tr>
</table>

</details>

<p align="center"><b><a href="catalog/comparisons.md">查看全部 293 组跨模型实测与榜单 →</a></b></p>
<div align="right"><a href="#contents">↑ 返回目录</a></div>

<a id="games"></a>
## 🎮 游戏与可玩世界 (Games & Playable Worlds)

单文件零依赖 3D/2D 网页游戏、街机射击、竞速、策略塔防、物理沙盒与完整开源游戏合集。

<table>
<tr>
<td width="33%" valign="top">
<a href="https://neon-scramble.ai.studio"><img src="https://seo-single-frontend-1300249583.cos.ap-hongkong.myqcloud.com/artifacts/d897e92d3665b69e69e0a8560d0ea1bba746d109e40dc770068750bf47bb1e77/kit/gm-neon-08.webp" width="100%" alt="Neon Scramble"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://neon-scramble.ai.studio">Neon Scramble</a></b><br>
<sub><a href="https://x.com/Google">@Google</a> · <code>OpenStreetMap</code> <code>3D</code> <code>Runner</code></sub><br>
<sub>Google 将涩谷的街道、铁路和建筑轮廓从 OpenStreetMap 导入跑酷地图，玩家操控街景小人穿过十字路口。</sub><br>
<sub><a href="https://neon-scramble.ai.studio"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/Google/status/2123548127080656938">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://spite.github.io/codevember-2026/13/"><img src="https://raw.githubusercontent.com/spite/codevember-2026/main/screenshots/13.jpg" width="100%" alt="Codevember 13: Labyrinth"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://spite.github.io/codevember-2026/13/">Codevember 13: Labyrinth</a></b><br>
<sub><a href="https://github.com/spite">@spite</a> · <code>Three.js</code> <code>WebGL2</code> <code>Maze</code></sub><br>
<sub>把滚珠迷宫刻到球体、圆环等十四种封闭曲面上，转动模型寻找通路。 Carbon 负责初版，Opus 5.5 完成后续制作。</sub><br>
<sub><a href="https://spite.github.io/codevember-2026/13/"><b>🕹️ 立即试玩</b></a> · <a href="https://github.com/spite/codevember-2026/blob/main/13/README.md">📦 项目仓库</a> · <a href="https://github.com/spite/codevember-2026/tree/main/13">📦 源码</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://luminabench.com/games/lumina-fighter-jets/"><img src="https://pbs.twimg.com/amplify_video_thumb/2123752394026569728/img/ZAO63gcgMrKdYGx9.jpg" width="100%" alt="Gemini 4 Neon Fighter Jets Game"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://luminabench.com/games/lumina-fighter-jets/">Gemini 4 Neon Fighter Jets Game</a></b><br>
<sub><a href="https://x.com/LuminaBench">@LuminaBench</a> · <code>Single HTML</code> <code>Three.js</code> <code>Zero Assets</code></sub><br>
<sub>单 HTML 文件、零外部资源、Three.js 一击完成的 3D 喷气式战斗机空战游戏，全程约 30 分钟生成。</sub><br>
<sub><a href="https://luminabench.com/games/lumina-fighter-jets/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/LuminaBench/status/2123778055860523447">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/0xBakeer/status/2126341156888092678"><img src="https://pbs.twimg.com/amplify_video_thumb/2126340616720121856/img/VcIpIy3Bz7DG9Lwv.jpg" width="100%" alt="5-Planet 3D Stewardship Game"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/0xBakeer/status/2126341156888092678">5-Planet 3D Stewardship Game</a></b><br>
<sub><a href="https://x.com/0xBakeer">@0xBakeer</a> · <code>Single HTML</code> <code>Three.js</code> <code>PBR Shader</code></sub><br>
<sub>单 HTML、零外部图片/音频、100% 程序化 Three.js + PBR Shader + Web Audio 构建的五行星生态经营管理游戏。</sub><br>
<sub><a href="https://x.com/0xBakeer/status/2126341156888092678">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/BeyondTheBoxCN/status/2126564246880223720"><img src="https://pbs.twimg.com/amplify_video_thumb/2125895890963689472/img/aaTEjyz8df3i5nan.jpg" width="100%" alt="Tide Atlas"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/BeyondTheBoxCN/status/2126564246880223720">Tide Atlas</a></b><br>
<sub><a href="https://x.com/BeyondTheBoxCN">@BeyondTheBoxCN</a> · <code>Single HTML</code> <code>Three.js</code> <code>WebGL2</code></sub><br>
<sub>融合巨型黑洞引力视觉与镜面海洋反射的 3D 探索游戏，采用 Three.js + WebGL2 + 自定义 GLSL，单 HTML 离线可玩。</sub><br>
<sub><a href="https://x.com/BeyondTheBoxCN/status/2126564246880223720">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://feeling-free.wasmer.app/"><img src="https://pbs.twimg.com/amplify_video_thumb/2126559691723730944/img/vl7lCKS2buoMds0m.jpg" width="100%" alt="Video-to-Game Demo"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://feeling-free.wasmer.app/">Video-to-Game Demo</a></b><br>
<sub><a href="https://x.com/thebuggeddev">@thebuggeddev</a> · <code>Multimodal</code> <code>Three.js</code> <code>Video-to-Game</code></sub><br>
<sub>利用 Gemini 4 Neon 的多模态空间理解能力，直接将一段实拍/演示视频还原为可实时操作的 Three.js 3D 游戏。</sub><br>
<sub><a href="https://feeling-free.wasmer.app/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/thebuggeddev/status/2126560362988527728">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://wavedash.com/games/overwound"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2124815129057611854.webp" width="100%" alt="Perspective-Shifting Game"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://wavedash.com/games/overwound">Perspective-Shifting Game</a></b><br>
<sub><a href="https://x.com/chongdashu">@chongdashu</a> · <code>Three.js</code> <code>2.5D Hybrid</code> <code>Perspective Shift</code></sub><br>
<sub>支持侧视（2D 横版）与正视（3D 纵深）无缝切换解谜的 2D Sprite + 3D 环境混合创意游戏（类似《纸片马里奥》/《FEZ》机制）。</sub><br>
<sub><a href="https://wavedash.com/games/overwound"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/chongdashu/status/2124815129057611854">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/argon-tennis/"><img src="https://raw.githubusercontent.com/ammaarreshi/argon-games/main/docs/screenshots/argon-tennis.png" width="100%" alt="Argon Tennis"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/argon-tennis/">Argon Tennis</a></b><br>
<sub><a href="https://github.com/ammaar">@ammaar</a> · <code>Three.js</code> <code>GLSL</code> <code>Web Audio</code></sub><br>
<sub>高速 3D 街机网球游戏，支持上旋/切削/高吊球物理、慢动作强力发球、1v1 联机，并可通过扫码将手机陀螺仪或摄像头手势变成体感球拍。</sub><br>
<sub><a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/argon-tennis/"><b>🕹️ 立即试玩</b></a> · <a href="https://github.com/ammaarreshi/argon-games/tree/main/argon-tennis">📦 项目仓库</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/grand-theft-argon/"><img src="https://raw.githubusercontent.com/ammaarreshi/argon-games/main/docs/screenshots/grand-theft-argon.png" width="100%" alt="Grand Theft Argon"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/grand-theft-argon/">Grand Theft Argon</a></b><br>
<sub><a href="https://x.com/ammaar">@ammaar</a> · <code>Three.js</code> <code>Cel-Shading</code> <code>Procedural World</code></sub><br>
<sub>1986 霓虹漫画描边（Cel-shaded）风格的程序化无限流式 3D 开放世界动作游戏，可驾驶跑车、快艇、直升机并体验六星警匪追逐。</sub><br>
<sub><a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/grand-theft-argon/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/ammaar/status/2110057934516342918">▶ 原帖视频</a> · <a href="https://github.com/ammaarreshi/argon-games/tree/main/grand-theft-argon">📦 源码</a></sub>
</td>
</tr>
</table>

<details>
<summary><b>展开本分类更多精选卡片 (+25)</b></summary>

<table>
<tr>
<td width="33%" valign="top">
<a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/argon-valley/"><img src="https://raw.githubusercontent.com/ammaarreshi/argon-games/main/docs/screenshots/argon-valley.png" width="100%" alt="Argon Valley"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/argon-valley/">Argon Valley</a></b><br>
<sub><a href="https://x.com/ammaar">@ammaar</a> · <code>Three.js</code> <code>Vertex Shader</code> <code>Life Sim</code></sub><br>
<sub>治愈系 3D 海岛山谷生活模拟游戏，采用自定义滚筒弯曲世界（Curved-World）顶点着色器，支持垂钓、捕虫、砍树合成与四时段光影切换。</sub><br>
<sub><a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/argon-valley/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/ammaar/status/2110057930020303246">▶ 原帖视频</a> · <a href="https://github.com/ammaarreshi/argon-games/tree/main/argon-valley">📦 源码</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/argon-airspace/"><img src="https://raw.githubusercontent.com/ammaarreshi/argon-games/main/docs/screenshots/argon-airspace.png" width="100%" alt="Argon Airspace"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/argon-airspace/">Argon Airspace</a></b><br>
<sub><a href="https://x.com/ammaar">@ammaar</a> · <code>Three.js</code> <code>Spline Physics</code> <code>Web Audio</code></sub><br>
<sub>1950 年代复古航空管制策略游戏，支持拖拽绘制平滑 Catmull-Rom 样条进近航线、TCAS 防撞告警、侧风天气与机舱广播语音。</sub><br>
<sub><a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/argon-airspace/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/ammaar/status/2110057940527018259">▶ 原帖视频</a> · <a href="https://github.com/ammaarreshi/argon-games/tree/main/argon-airspace">📦 源码</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/argon-towers/"><img src="https://raw.githubusercontent.com/ammaarreshi/argon-games/main/docs/screenshots/argon-towers.png" width="100%" alt="Argon Towers"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/argon-towers/">Argon Towers</a></b><br>
<sub><a href="https://x.com/ammaar">@ammaar</a> · <code>Three.js</code> <code>Dynamic A*</code> <code>Tower Defense</code></sub><br>
<sub>支持自由筑墙迷宫（Open-field Mazing）的 2.5D 战术塔防游戏，每次放置炮塔均实时重算动态 A* 寻路并提供防封死路径预览，含 100 波海陆空攻势。</sub><br>
<sub><a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/argon-towers/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/ammaar/status/2110057936579973350">▶ 原帖视频</a> · <a href="https://github.com/ammaarreshi/argon-games/tree/main/argon-towers">📦 源码</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/the-corridor/"><img src="https://raw.githubusercontent.com/ammaarreshi/argon-games/main/docs/screenshots/the-corridor.png" width="100%" alt="The Corridor"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/the-corridor/">The Corridor</a></b><br>
<sub><a href="https://x.com/ammaar">@ammaar</a> · <code>Three.js</code> <code>Post-Processing GLSL</code> <code>PBR Lighting</code></sub><br>
<sub>写实心理恐怖第一人称解谜游戏（致敬 *P.T.*），基于自定义 35mm 监控胶片色散颗粒后处理 Shader 与手电筒 PBR 阴影锥，含 5 轮异变走廊循环。</sub><br>
<sub><a href="https://argon-tennis-sandbox-170440.uc.r.appspot.com/the-corridor/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/ammaar/status/2110057932658254195">▶ 原帖视频</a> · <a href="https://github.com/ammaarreshi/argon-games/tree/main/the-corridor">📦 源码</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/antigravity/status/2123176067380711725"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/posters/case-60-1-aabeaf2b1557.jpg" width="100%" alt="Synthwave 3D Mini-Golf"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/antigravity/status/2123176067380711725">Synthwave 3D Mini-Golf</a></b><br>
<sub><a href="https://x.com/antigravity">@antigravity</a> · <code>Three.js</code> <code>Antigravity Swarm</code> <code>Physics</code></sub><br>
<sub>Google Antigravity 官方展示案例：使用 Gemini 4 Neon 配合 Swarm 多智能体从单条提示词一次性构建的合成器浪潮（Synthwave）霓虹 3D 迷你高尔夫游戏。</sub><br>
<sub><a href="https://x.com/antigravity/status/2123176067380711725">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/GlitterPixely/status/2123235794747891968"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/posters/case-65-1-df9397699125.jpg" width="100%" alt="Gaussian Splatting Bakery Platformer"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/GlitterPixely/status/2123235794747891968">Gaussian Splatting Bakery Platformer</a></b><br>
<sub><a href="https://x.com/GlitterPixely">@GlitterPixely</a> · <code>WebGPU</code> <code>C++20</code> <code>3DGS</code></sub><br>
<sub>用 Gemini 4 Neon 将 C++20 与 WebGPU 3D 高斯泼溅（3D Gaussian Splatting）渲染引擎改造为可跳跃闯关的四塔烘焙坊平台动作游戏。</sub><br>
<sub><a href="https://x.com/GlitterPixely/status/2123235794747891968">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#neon-gaussian-splatting-platformer">📝 原版 Prompt (免费)</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/vamsibatchuk/status/2122509308797579477"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2122509308797579477.webp" width="100%" alt="Tactical FPS Browser Game"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/vamsibatchuk/status/2122509308797579477">Tactical FPS Browser Game</a></b><br>
<sub><a href="https://x.com/vamsibatchuk">@vamsibatchuk</a> · <code>Three.js</code> <code>WebGL</code> <code>FPS</code></sub><br>
<sub>由 Gemini 4 Carbon 纯代码编写的网页端第一人称战术射击游戏，包含武器持握视角、射击后坐力、掩体关卡与战术 HUD。</sub><br>
<sub><a href="https://x.com/vamsibatchuk/status/2122509308797579477">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://play-mahjong.ai.studio"><img src="https://media.skillry.dev/gemini-4-argon/2110051476253102492/preview.4655dcf9614f.webp" width="100%" alt="WebGL Mahjong with Tile Physics"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://play-mahjong.ai.studio">WebGL Mahjong with Tile Physics</a></b><br>
<sub><a href="https://x.com/soumyadesign">@soumyadesign</a> · <code>WebGL</code> <code>Three.js</code> <code>Physics</code></sub><br>
<sub>在 Google AI Studio 中构建的 3D 物理麻将游戏，支持真实的牌面清漆材质反射与清脆碰撞交互。</sub><br>
<sub><a href="https://play-mahjong.ai.studio"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/soumyadesign/status/2110051476253102492">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://perigee-sycamore-court-2608.netlify.app/"><img src="https://media.skillry.dev/gemini-4-argon/2110179213487534366/preview.52e53c5adb9b.webp" width="100%" alt="Imminence — Atmospheric Sci-Fi Game"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://perigee-sycamore-court-2608.netlify.app/">Imminence — Atmospheric Sci-Fi Game</a></b><br>
<sub><a href="https://x.com/emollick">@emollick</a> · <code>Single HTML</code> <code>Three.js</code> <code>Narrative</code></sub><br>
<sub>Ethan Mollick 用一句话模糊意境提示词（「巨型未知存在降临郊区，关于迫近感的游戏」）生成的沉浸式氛围探索游戏，支持在线试玩。</sub><br>
<sub><a href="https://perigee-sycamore-court-2608.netlify.app/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/emollick/status/2110179213487534366">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#argon-imminence-game">📝 原版 Prompt (免费)</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/MathiBarea/status/2125016726224212386"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/daily/2026-11-24/posters/case-261-1-62412c1ed0e3.jpg" width="100%" alt="Torchlit 3D Dungeon Explorer"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/MathiBarea/status/2125016726224212386">Torchlit 3D Dungeon Explorer</a></b><br>
<sub><a href="https://x.com/MathiBarea">@MathiBarea</a> · <code>Three.js</code> <code>Dynamic Lighting</code> <code>AI Takeover</code></sub><br>
<sub>支持 AI 自动探索与玩家随时手动接管切换的 Three.js 火把地牢冒险原型，含动态点光源照明与宝箱掉落机制。</sub><br>
<sub><a href="https://x.com/MathiBarea/status/2125016726224212386">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://taj-vice.sahilpanhotra.workers.dev"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/model-repo-media/awesome-gemini-4-hydrogen-use-cases/hydrogen-20261117/media/2121909681514074328-1-poster-50008d63d16b.jpg" width="100%" alt="TAJ VICE in a Single HTML File"></a><br>
<img src="assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://taj-vice.sahilpanhotra.workers.dev">TAJ VICE in a Single HTML File</a></b><br>
<sub><a href="https://x.com/SahilPanhotra">@SahilPanhotra</a> · <code>Single HTML</code> <code>Three.js</code> <code>Arcade</code></sub><br>
<sub>使用 Gemini 4 Hydrogen 快速生成的单 HTML 街机驾驶动作游戏《TAJ VICE》，展示轻量高速模型在完整游戏闭环上的表现。</sub><br>
<sub><a href="https://taj-vice.sahilpanhotra.workers.dev"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/SahilPanhotra/status/2121909681514074328">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://kevintngo.github.io/dungeon-game/"><img src="https://pbs.twimg.com/amplify_video_thumb/2125000303015854081/img/WQHNiPC7xl1m9yXb.jpg" width="100%" alt="100KB Single-HTML Shader Dungeon Game"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://kevintngo.github.io/dungeon-game/">100KB Single-HTML Shader Dungeon Game</a></b><br>
<sub><a href="https://x.com/kevin_t_ngo">@kevin_t_ngo</a> · <code>Single HTML</code> <code>GLSL Shader</code> <code>100KB</code></sub><br>
<sub>Gemini 4 Neon 基于 Loktar 提示词打造的 100KB 单 HTML 纯着色器渲染地牢探索游戏，零外部贴图模型，浏览器即点即玩。</sub><br>
<sub><a href="https://kevintngo.github.io/dungeon-game/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/kevin_t_ngo/status/2125001629850345678">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://frogferry.chirostudio.xyz/"><img src="https://pbs.twimg.com/amplify_video_thumb/2125937082686152704/img/6uoR-yby86Fn3eRy.jpg" width="100%" alt="Three.js WebGPU Frog Ferry Game"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://frogferry.chirostudio.xyz/">Three.js WebGPU Frog Ferry Game</a></b><br>
<sub><a href="https://x.com/chirovisuals">@chirovisuals</a> · <code>Three.js</code> <code>WebGPU</code> <code>Playable Game</code></sub><br>
<sub>Gemini 4 Neon 基于 Three.js + WebGPU 独立烹制的治愈系青蛙渡船可玩小游戏，支持水面波浪交互与浏览器在线试玩（X 点赞超 500）。</sub><br>
<sub><a href="https://frogferry.chirostudio.xyz/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/chirovisuals/status/2125938305430688004">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/caffine_code/status/2124923310597349627"><img src="https://pbs.twimg.com/amplify_video_thumb/2124923168351817728/img/20k4T5VxR2U8nikJ.jpg" width="100%" alt="Live 2,001-Gate Silicon 8-bit CPU Running Breakout in Three.js"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/caffine_code/status/2124923310597349627">Live 2,001-Gate Silicon 8-bit CPU Running Breakout in Three.js</a></b><br>
<sub><a href="https://x.com/caffine_code">@caffine_code</a> · <code>Three.js</code> <code>Rust/WASM</code> <code>2001-Gate CPU</code></sub><br>
<sub>Gemini 4 Neon Extra High 一镜到底构建「从硅片到屏幕」计算机：Rust/WASM 模拟 2,001 个逻辑门的 8-bit CPU 在 Three.js 中运行打砖块，支持无极缩放到晶体管层并实时短路逻辑门引发游戏故障。</sub><br>
<sub><a href="https://x.com/caffine_code/status/2124923310597349627">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://aphelion.pplx.app"><img src="assets/banner.svg" width="100%" alt="Aphelion Station browser arena shooter"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://aphelion.pplx.app">Aphelion Station browser arena shooter</a></b><br>
<sub><a href="https://x.com/AravSrinivas">@AravSrinivas</a> · <code>Three.js</code> <code>GLSL</code> <code>Raymarching</code></sub><br>
<sub>Perplexity 多智能体做出的类雷神之锤浏览器竞技射击：空间站到露天甲板，四把能量武器。Fable 5.2 负责编排，Gemini 4 Neon 子代理写实时着色器（体积等离子弹、螺旋尾迹轨道束、火箭烟、光线行进火球与热畸变、分叉电弧、会冷却的焦痕）。可直接游玩。</sub><br>
<sub><a href="https://aphelion.pplx.app"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/AravSrinivas/status/2127435993674641499">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://aistudio.google.com/social_preview/apps/bundled/chamonix_ski_sim/"><img src="assets/banner.svg" width="100%" alt="Chamonix Ski Simulator"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://aistudio.google.com/social_preview/apps/bundled/chamonix_ski_sim/">Chamonix Ski Simulator</a></b><br>
<sub><a href="https://x.com/GoogleDeepMind">@GoogleDeepMind</a> · <code>Shader</code> <code>Antigravity</code></sub><br>
<sub>Gemini 4 Neon 在 Antigravity 里按真实勃朗峰地形写出可玩滑雪模拟：零预制模型、自定义着色器，雪面切削和雪崩都在浏览器里实时渲染。</sub><br>
<sub><a href="https://aistudio.google.com/social_preview/apps/bundled/chamonix_ski_sim/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/GoogleDeepMind/status/2123826572385833119">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://shadow-war-1.cloud.run/"><img src="assets/banner.svg" width="100%" alt="Shadow Arena"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://shadow-war-1.cloud.run/">Shadow Arena</a></b><br>
<sub><a href="https://x.com/KrivOnee">@KrivOnee</a> · <code>Web Game</code> <code>Interactive</code></sub><br>
<sub>Gemini 4 Neon 做的浏览器 2D 动漫火柴人格斗 Shadow Arena，8 名元素英雄、3v3 快打、8 队锦标赛和 15 关剧情，不用下载。</sub><br>
<sub><a href="https://shadow-war-1.cloud.run/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/KrivOnee/status/2127508106892755325">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/0xBakeer/status/2126408216669986995"><img src="assets/banner.svg" width="100%" alt="Eternal Cylinder Herd Escape"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/0xBakeer/status/2126408216669986995">Eternal Cylinder Herd Escape</a></b><br>
<sub><a href="https://x.com/0xBakeer">@0xBakeer</a> · <code>WebGL</code> <code>GLSL</code> <code>Web Audio</code></sub><br>
<sub>单文件 WebGL 把《永恒圆柱》和 After Us 焊在一起：玄武岩钛巨柱追击、实时变异、Trebhum 兽群与草地复苏，全 PBR、4K 阴影、自定义 GLSL 和 Web Audio，零外部资产。</sub><br>
<sub><a href="https://x.com/0xBakeer/status/2126408216669986995">▶ 原帖视频</a> · <a href="https://gist.github.com/0xBakeer/e9aa643c2350d0b7d47df998efd918f2">📦 源码</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://aistudio.google.com/social_preview/apps/bundled/wizard-chess-3d"><img src="assets/banner.svg" width="100%" alt="Wizard Chess 3D"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://aistudio.google.com/social_preview/apps/bundled/wizard-chess-3d">Wizard Chess 3D</a></b><br>
<sub><a href="https://x.com/GoogleAIStudio">@GoogleAIStudio</a> · <code>Web Game</code> <code>Interactive</code></sub><br>
<sub>官方捆绑的三维巫师棋，棋子在立体棋盘上走动，带魔法感的对局场面。</sub><br>
<sub><a href="https://aistudio.google.com/social_preview/apps/bundled/wizard-chess-3d"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/GoogleAIStudio/status/2110458816852549782">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/witcheer/status/2131418742315737583"><img src="assets/banner.svg" width="100%" alt="Single-file isometric city builder"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/witcheer/status/2131418742315737583">Single-file isometric city builder</a></b><br>
<sub><a href="https://x.com/witcheer">@witcheer</a> · <code>SVG</code></sub><br>
<sub>使用 Gemini 4 Neon 单条提示词直出的零外部文件、纯内联 SVG 图标单页等距视角（8×8 网格）微缩城市建造器：初始自带行驶小车与城镇街道，支持放置高塔、房屋、公园、水域与道路，并具备点亮车灯窗光的昼夜开关与晴/雨/雪三态天气循环。</sub><br>
<sub><a href="https://x.com/witcheer/status/2131418742315737583">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#neon-single-file-8x8-isometric-city-builder">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://plamen0606.itch.io/bitbound-isles"><img src="https://seo-single-frontend-1300249583.cos.ap-hongkong.myqcloud.com/artifacts/9c6f910b6a242ca9917bdaeb097496e9ba93e88057365d077f6a702624a02115/kit/neon-g020.webp" width="100%" alt="Bitbound Isles"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://plamen0606.itch.io/bitbound-isles">Bitbound Isles</a></b><br>
<sub><a href="https://x.com/Plamskiii">@Plamskiii</a> · <code>Pixel Art</code> <code>Arcade</code></sub><br>
<sub>俯视角像素冒险游戏。作者公布的更新版包含十二个关卡、新的强化道具和无尽模式。</sub><br>
<sub><a href="https://plamen0606.itch.io/bitbound-isles"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/Plamskiii/status/2126313410891809215">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://poke-kart.pages.dev/"><img src="https://seo-single-frontend-1300249583.cos.ap-hongkong.myqcloud.com/artifacts/d897e92d3665b69e69e0a8560d0ea1bba746d109e40dc770068750bf47bb1e77/kit/gm-neon-n015.webp" width="100%" alt="PokéKart GP"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://poke-kart.pages.dev/">PokéKart GP</a></b><br>
<sub><a href="https://x.com/MozeTech">@MozeTech</a> · <code>Kart Racing</code> <code>3D</code> <code>Browser Game</code></sub><br>
<sub>作者发布的同人浏览器赛车，角色驾驶卡丁车穿过两个地区的赛道，镜头从后方紧跟车辆。</sub><br>
<sub><a href="https://poke-kart.pages.dev/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/MozeTech/status/2123635630118998044">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://backyard-rascals.vercel.app"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2110367201786314935.webp" width="100%" alt="Backyard Rascals"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://backyard-rascals.vercel.app">Backyard Rascals</a></b><br>
<sub><a href="https://x.com/chongdashu">@chongdashu</a> · <code>Multiplayer</code> <code>3D</code> <code>Cursor</code></sub><br>
<sub>两队卡通动物在后院展开三对三夺旗赛。作者在 Cursor 中使用 Argon 制作，并公开了多人游戏入口。</sub><br>
<sub><a href="https://backyard-rascals.vercel.app"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/chongdashu/status/2110367201786314935">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/CyberSlopFM/status/2132469310362927567"><img src="https://pbs.twimg.com/amplify_video_thumb/2132469138027397120/img/OBMEFlXAiEQ4hf2R.jpg" width="100%" alt="APEX FUJI: SAKURA GP — Browser 3D F1 Strategy Game"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/CyberSlopFM/status/2132469310362927567">APEX FUJI: SAKURA GP — Browser 3D F1 Strategy Game</a></b><br>
<sub><a href="https://x.com/CyberSlopFM">@CyberSlopFM</a> · <code>Three.js</code> <code>WebGL2</code> <code>GLSL</code></sub><br>
<sub>使用 Gemini 4 Neon 端到端构建的浏览器 3D F1 赛车策略游戏《APEX FUJI: SAKURA GP》，基于 Three.js/WebGL2 与自定义 GLSL 实现富士山樱花赛道、动态雨战与维修区实时策略 HUD。</sub><br>
<sub><a href="https://x.com/CyberSlopFM/status/2132469310362927567">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://lightwire.chirostudio.xyz/"><img src="https://pbs.twimg.com/amplify_video_thumb/2132459187514806272/img/wJBgOae7Pdp_4zsb.jpg" width="100%" alt="Lightwire — Playable Three.js Weekend Browser Game"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://lightwire.chirostudio.xyz/">Lightwire — Playable Three.js Weekend Browser Game</a></b><br>
<sub><a href="https://x.com/chirovisuals">@chirovisuals</a> · <code>Three.js</code> <code>Tripo MCP</code> <code>Web Game</code></sub><br>
<sub>创作者使用 Gemini 4 Neon 搭配 Tripo 3.5 MCP 与 Three.js 在周末开发完成的免费在线可玩三维浏览器游戏《Lightwire》。</sub><br>
<sub><a href="https://lightwire.chirostudio.xyz/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/chirovisuals/status/2132460663901413860">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top"></td>
<td width="33%" valign="top"></td>
</tr>
</table>

</details>

<p align="center"><b><a href="catalog/games.md">查看「游戏与可玩世界」全部 171 个视觉卡片 →</a></b></p>
<div align="right"><a href="#contents">↑ 返回目录</a></div>

<a id="3d-scenes"></a>
## 🌍 3D 场景与交互体验 (3D Scenes & Interactive Experiences)

基于 Three.js、WebGL2、WebGPU 与 Blender 构建的自然景观、太空漫游、历史复原与沉浸式数字空间。

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/BitSharC/status/2125539554262397400"><img src="https://pbs.twimg.com/amplify_video_thumb/2125539408413851648/img/6DOpMqQ-3-3u9FPo.jpg" width="100%" alt="Sky Islands + Cable Car"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/BitSharC/status/2125539554262397400">Sky Islands + Cable Car</a></b><br>
<sub><a href="https://x.com/BitSharC">@BitSharC</a> · <code>Single HTML</code> <code>Three.js</code> <code>GLSL</code></sub><br>
<sub>单文件 Three.js 场景，包含悬空群岛、实时悬索物理缆车、自定义 GLSL 水体/瀑布/天空着色器与程序化 Web Audio 环境音效。</sub><br>
<sub><a href="https://x.com/BitSharC/status/2125539554262397400">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/gaming_simone/status/2126574233056932072"><img src="https://pbs.twimg.com/amplify_video_thumb/2126572449789837312/img/9bvlBvfuKAzqb5Ut.jpg" width="100%" alt="Dragon Ball Z Snake Road"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/gaming_simone/status/2126574233056932072">Dragon Ball Z Snake Road</a></b><br>
<sub><a href="https://x.com/gaming_simone">@gaming_simone</a> · <code>Three.js</code> <code>WebGL</code> <code>Anime Scene</code></sub><br>
<sub>使用 Gemini 4 Neon 制作的《龙珠 Z》经典场景「蛇之道」Three.js 可漫游 3D 版本，还原金色云海与蜿蜒巨龙栈道。</sub><br>
<sub><a href="https://x.com/gaming_simone/status/2126574233056932072">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/GoogleAI/status/2123168242797809944"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/posters/case-57-1-b7fab25c354f.jpg" width="100%" alt="Alan Turing&#x27;s 1936 Study Reconstruction"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/GoogleAI/status/2123168242797809944">Alan Turing&#x27;s 1936 Study Reconstruction</a></b><br>
<sub><a href="https://x.com/GoogleAI">@GoogleAI</a> · <code>Three.js</code> <code>Antigravity Swarm</code> <code>Archival 3D</code></sub><br>
<sub>Google 官方演示：结合 Gemini 4 Neon 与 Antigravity Swarm，根据历史档案照片重建可交互漫游的艾伦·图灵 1936 年剑桥书房。</sub><br>
<sub><a href="https://x.com/GoogleAI/status/2123168242797809944">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/agenticjay/status/2123172043533508664"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/posters/case-28-1-91d62f30b2e1.jpg" width="100%" alt="10 Interactive 3D Effects in a 27 KB HTML File"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/agenticjay/status/2123172043533508664">10 Interactive 3D Effects in a 27 KB HTML File</a></b><br>
<sub><a href="https://x.com/agenticjay">@agenticjay</a> · <code>Single HTML</code> <code>27KB</code> <code>WebGL</code></sub><br>
<sub>Google 团队成员展示用 Gemini 4 Neon 在单个仅 27 KB 的极简 HTML 文件中打包实现 10 种截然不同的交互式 3D 视觉特效。</sub><br>
<sub><a href="https://x.com/agenticjay/status/2123172043533508664">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://ai.studio/apps/5f4a38fb-ee77-4099-8db3-8e1c4ea9e5be"><img src="https://media.skillry.dev/gemini-4-argon/2110056144475763072/preview.88f3c3a8dd47.webp" width="100%" alt="Interactive 3D Prehistoric Dinosaur Island"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://ai.studio/apps/5f4a38fb-ee77-4099-8db3-8e1c4ea9e5be">Interactive 3D Prehistoric Dinosaur Island</a></b><br>
<sub><a href="https://x.com/fanxing321">@fanxing321</a> · <code>Single HTML</code> <code>Three.js</code> <code>WebGL</code></sub><br>
<sub>高细节全交互 3D 史前恐龙岛，单文件实现火山地貌、动态水面与多品种恐龙行为动画，附完整 4,100 字工程级 Prompt 与在线试玩。</sub><br>
<sub><a href="https://ai.studio/apps/5f4a38fb-ee77-4099-8db3-8e1c4ea9e5be"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/fanxing321/status/2110056144475763072">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#dinosaur-island-threejs">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/DrstaOne/status/2114279721911652451"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2114279721911652451.webp" width="100%" alt="Demon Slayer Infinite Castle 3D"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/DrstaOne/status/2114279721911652451">Demon Slayer Infinite Castle 3D</a></b><br>
<sub><a href="https://x.com/DrstaOne">@DrstaOne</a> · <code>Three.js</code> <code>Procedural Architecture</code> <code>Lighting</code></sub><br>
<sub>使用 Gemini 4 Carbon 纯代码构建的《鬼灭之刃》无限城多层错位木构建筑群与暖色灯笼纵深运镜场景。</sub><br>
<sub><a href="https://x.com/DrstaOne/status/2114279721911652451">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/mwjoffe/status/2120217910425866255"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2120217910425866255.webp" width="100%" alt="Interactive Space with Playable 1780 Piano"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/mwjoffe/status/2120217910425866255">Interactive Space with Playable 1780 Piano</a></b><br>
<sub><a href="https://x.com/mwjoffe">@mwjoffe</a> · <code>Three.js</code> <code>Web Audio</code> <code>Interactive 3D</code></sub><br>
<sub>兼具室内古典光影氛围与真实键位发声交互的 1780 年古董钢琴 3D 体验空间。</sub><br>
<sub><a href="https://x.com/mwjoffe/status/2120217910425866255">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/simonw/status/2120258951594037732"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2120258951594037732.webp" width="100%" alt="Giant Mech Stomping Through NYC (OpenStreetMap)"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/simonw/status/2120258951594037732">Giant Mech Stomping Through NYC (OpenStreetMap)</a></b><br>
<sub><a href="https://x.com/simonw">@simonw</a> · <code>Three.js</code> <code>OpenStreetMap</code> <code>Procedural Animation</code></sub><br>
<sub>Simon Willison 测试案例：让扬克斯（Yonkers）化身巨型机甲站起，并基于真实 OpenStreetMap 地理数据横跨曼哈顿、皇后区与布鲁克林。</sub><br>
<sub><a href="https://x.com/simonw/status/2120258951594037732">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#yonkers-mech-nyc-osm">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/KanaWorks_AI/status/2125773511738511621"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2125773511738511621.webp" width="100%" alt="Procedural Kyoto Moss Garden in Godot"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/KanaWorks_AI/status/2125773511738511621">Procedural Kyoto Moss Garden in Godot</a></b><br>
<sub><a href="https://x.com/KanaWorks_AI">@KanaWorks_AI</a> · <code>Godot 4.7</code> <code>SDF</code> <code>GLSL Compute</code></sub><br>
<sub>纯代码在 Godot 4.7 里生成京都枯山水苔庭：SDF 画线自动变拱形石桥、衰减弹簧石头弹跳落地、120Hz GLSL 浅水波模拟与 20 层苔藓实时生长，零外部 3D 模型。</sub><br>
<sub><a href="https://x.com/KanaWorks_AI/status/2125773511738511621">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#kyoto-moss-garden-godot">📝 原版 Prompt (免费)</a></sub>
</td>
</tr>
</table>

<details>
<summary><b>展开本分类更多精选卡片 (+15)</b></summary>

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/SamuelAlbanie/status/2123174398064570622"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/posters/case-31-1-49c120f1aa13.jpg" width="100%" alt="Voyager 1 Flight &amp; Jupiter Flyby"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/SamuelAlbanie/status/2123174398064570622">Voyager 1 Flight &amp; Jupiter Flyby</a></b><br>
<sub><a href="https://x.com/SamuelAlbanie">@SamuelAlbanie</a> · <code>Three.js</code> <code>Space Viz</code> <code>One-Shot</code></sub><br>
<sub>单条提示词生成的旅行者 1 号（Voyager 1）深空探测 3D 演示，完整涵盖发射入轨、木星引力弹弓掠过与探测器高增益天线特写。</sub><br>
<sub><a href="https://x.com/SamuelAlbanie/status/2123174398064570622">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/pankajkumar_dev/status/2116533017934241886"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2116533017934241886.webp" width="100%" alt="Lantern River Night 3D Scene"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/pankajkumar_dev/status/2116533017934241886">Lantern River Night 3D Scene</a></b><br>
<sub><a href="https://x.com/pankajkumar_dev">@pankajkumar_dev</a> · <code>Three.js</code> <code>Bloom</code> <code>Water Reflection</code></sub><br>
<sub>漫天孔明灯与水面波光倒影交织的电影级夜景河道 3D 场景，展现 Carbon-H 在天空渐变色温与体积辉光上的高审美表现。</sub><br>
<sub><a href="https://x.com/pankajkumar_dev/status/2116533017934241886">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://nachoiannella.github.io/furlab-3d/"><img src="https://media.skillry.dev/gemini-4-argon/2110183006161756230/preview.8b5381505f31.webp" width="100%" alt="FurLab 3D — Real-Time Shell Fur Renderer"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://nachoiannella.github.io/furlab-3d/">FurLab 3D — Real-Time Shell Fur Renderer</a></b><br>
<sub><a href="https://x.com/niachito">@niachito</a> · <code>Three.js</code> <code>Fur Shader</code> <code>Interactive</code></sub><br>
<sub>实时 3D 毛发与绒毛材质交互实验室，支持调节毛发长度、密度、风力摆动与梳毛方向，提供 GitHub Pages 在线体验。</sub><br>
<sub><a href="https://nachoiannella.github.io/furlab-3d/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/niachito/status/2110183006161756230">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/_satyam_ai/status/2110097633922662752"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2110097633922662752.webp" width="100%" alt="Rotating Torus Space Station in 4K"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/_satyam_ai/status/2110097633922662752">Rotating Torus Space Station in 4K</a></b><br>
<sub><a href="https://x.com/_satyam_ai">@_satyam_ai</a> · <code>Three.js</code> <code>PBR</code> <code>Sci-Fi</code></sub><br>
<sub>环绕地球运行的硬科幻大型旋转环形空间站，包含辐条通道、中央对接港、太阳能阵列与地球大气边缘辉光。</sub><br>
<sub><a href="https://x.com/_satyam_ai/status/2110097633922662752">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#rotating-torus-space-station">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/alexmichael/status/2120193855333273753"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2120193855333273753.webp" width="100%" alt="Real-Time 3D Underwater Atlantis"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/alexmichael/status/2120193855333273753">Real-Time 3D Underwater Atlantis</a></b><br>
<sub><a href="https://x.com/alexmichael">@alexmichael</a> · <code>Three.js</code> <code>Caustics</code> <code>Volumetric Light</code></sub><br>
<sub>在浏览器中实时运行的海底亚特兰蒂斯遗迹场景，具备水下体积光束（God Rays）、焦散波纹与鱼群环游效果。</sub><br>
<sub><a href="https://x.com/alexmichael/status/2120193855333273753">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/itsfazley/status/2125076953350697343"><img src="https://pbs.twimg.com/media/HXu65nRasAEvwdG.jpg" width="100%" alt="26MB / 527k-Line Single-HTML Kingdom (Neon Swarm)"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/itsfazley/status/2125076953350697343">26MB / 527k-Line Single-HTML Kingdom (Neon Swarm)</a></b><br>
<sub><a href="https://x.com/itsfazley">@itsfazley</a> · <code>Single HTML</code> <code>Agent Swarm</code> <code>527k LOC</code></sub><br>
<sub>Gemini 4 Neon High 配合多智能体 Swarm 协作生成的 26MB、52.7 万行代码单 HTML 中世纪王国巨型场景，建筑群细节与昼夜光影变化极其震撼。</sub><br>
<sub><a href="https://x.com/itsfazley/status/2125076953350697343">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/SahilPanhotra/status/2125128391661871492"><img src="https://pbs.twimg.com/amplify_video_thumb/2125127738973642752/img/ofzDgLs1GAif3AhB.jpg" width="100%" alt="Shima Enaga Bird: 15,000 Custom GLSL Feathers in Single HTML"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/SahilPanhotra/status/2125128391661871492">Shima Enaga Bird: 15,000 Custom GLSL Feathers in Single HTML</a></b><br>
<sub><a href="https://x.com/SahilPanhotra">@SahilPanhotra</a> · <code>Single HTML</code> <code>Custom GLSL</code> <code>Agent Swarm</code></sub><br>
<sub>Antigravity + Gemini 4 Neon `/swarm` 在 644KB 单 HTML 中用纯数学 + 自定义 GLSL 渲染 1.5 万根羽毛（11 万根羽枝）的北海道银喉长尾山雀，含折射玻璃、体积丁达尔光与实时合成鸟鸣。</sub><br>
<sub><a href="https://x.com/SahilPanhotra/status/2125128391661871492">▶ 原帖视频</a> · <a href="https://github.com/SahilPanhotra/shima-enaga-3d">📦 源码</a> · <a href="prompts/community-prompts.md#neon-shima-enaga-glsl-feathers">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/DanjiTosaka/status/2124556313309118965"><img src="https://pbs.twimg.com/amplify_video_thumb/2124555541020110848/img/KRa-rY1F9SrRuBpV.jpg" width="100%" alt="Tengu Forest · Kurama-yama Sanctuary (1.5MB Offline HTML)"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/DanjiTosaka/status/2124556313309118965">Tengu Forest · Kurama-yama Sanctuary (1.5MB Offline HTML)</a></b><br>
<sub><a href="https://x.com/DanjiTosaka">@DanjiTosaka</a> · <code>Offline HTML</code> <code>Three.js r170</code> <code>SDF</code></sub><br>
<sub>Antigravity + Gemini 4 Neon 生成的 1.5MB 100% 离线单 HTML「天狗之森·鞍马山圣域」：程序化 SDF 佛像、水面实时反射、多氛围切换与 WebCodecs 4K60 导出，附作者公开原版 Prompt。</sub><br>
<sub><a href="https://x.com/DanjiTosaka/status/2124556313309118965">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#tengu-forest-kurama-sanctuary">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/yixiang6688/status/2127591909258584370"><img src="assets/banner.svg" width="100%" alt="Interactive browser CD collection"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/yixiang6688/status/2127591909258584370">Interactive browser CD collection</a></b><br>
<sub><a href="https://x.com/yixiang6688">@yixiang6688</a> · <code>Three.js</code> <code>WebGL</code> <code>GLSL</code></sub><br>
<sub>浏览器里的互动 CD 架：Skewed、Wave、Shelf、Arc 四种排布，可取下盒、360° 旋转并把盖打开 180°。盒盖有折射通道，碟背用自定义 WebGL 着色器做彩虹位移，纸脊有褪色和磨损。底座来自 Tripo，Gemini Neon 通过 MCP 在 Blender 里修铰链和倒角，Three.js 负责排布与实时渲染。</sub><br>
<sub><a href="https://x.com/yixiang6688/status/2127591909258584370">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://tiplab.org/softmatter/"><img src="https://pbs.twimg.com/media/HYZVUcfawAADMs8.jpg" width="100%" alt="Soft Matter Fracture exhibit"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://tiplab.org/softmatter/">Soft Matter Fracture exhibit</a></b><br>
<sub><a href="https://x.com/DavidZ11966088">@DavidZ11966088</a> · <code>Physics</code></sub><br>
<sub>软物质虚拟展厅的第一件展品是可交互的足底剥离实验，物理模拟分层断裂，并配有精油滴管和皮面标本档案。</sub><br>
<sub><a href="https://tiplab.org/softmatter/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/DavidZ11966088/status/2127481703262515532">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://webgpu-virtual-mesh.neuralcolumn.com"><img src="assets/banner.svg" width="100%" alt="WebGPU Virtualized Geometry"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://webgpu-virtual-mesh.neuralcolumn.com">WebGPU Virtualized Geometry</a></b><br>
<sub><a href="https://x.com/ericflo">@ericflo</a> · <code>WebGPU</code></sub><br>
<sub>Eric Florenzano 使用 Gemini 4 Neon 在浏览器中构建的类虚幻 Nanite 大规模 WebGPU 虚拟微多边形几何渲染引擎，支持海量三角面片集群的视锥/屏幕误差剔除与流式调度，并开源完整仓库与在线交互演示。</sub><br>
<sub><a href="https://webgpu-virtual-mesh.neuralcolumn.com"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/ericflo/status/2129085785773338991">▶ 原帖视频</a> · <a href="https://github.com/ericflo/webgpu-virtual-mesh">📦 源码</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/DadWhoBuilds/status/2131016000971698407"><img src="assets/banner.svg" width="100%" alt="Neon swarm moonlit Taj Mahal"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/DadWhoBuilds/status/2131016000971698407">Neon swarm moonlit Taj Mahal</a></b><br>
<sub><a href="https://x.com/DadWhoBuilds">@DadWhoBuilds</a> · <code>GLSL</code> <code>Shader</code> <code>Antigravity</code></sub><br>
<sub>在 Antigravity 中仅凭一张概念图驱动 Gemini 4 Neon（High）并行 `/swarm` 构建的月夜大理石泰姬陵实时浏览器场景：多智能体分别负责 1.45 万颗繁星银河与流星、倒影水池喷泉、自定义 GLSL 着色器与浏览器实机验收。</sub><br>
<sub><a href="https://x.com/DadWhoBuilds/status/2131016000971698407">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://sunlit.bananadogstudios.com/?autoplay=1"><img src="assets/banner.svg" width="100%" alt="Sunlit Ink"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://sunlit.bananadogstudios.com/?autoplay=1">Sunlit Ink</a></b><br>
<sub><a href="https://x.com/PixiJS">@PixiJS</a> · <code>WebGPU</code> <code>PixiJS 3D</code></sub><br>
<sub>获 PixiJS 官方推荐的《Sunlit Ink》交互式水墨阳光传送门三维体验：由创作者使用 Gemini 4 Neon 基于 PixiJS 3D 与 WebGPU 构建，支持浏览器直开体验跨空间视差传送门。</sub><br>
<sub><a href="https://sunlit.bananadogstudios.com/?autoplay=1"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/PixiJS/status/2131481898140496288">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://spite.github.io/codevember-2026/17/"><img src="https://raw.githubusercontent.com/spite/codevember-2026/main/screenshots/17.jpg" width="100%" alt="Codevember 17: Kelp"></a><br>
<img src="assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://spite.github.io/codevember-2026/17/">Codevember 17: Kelp</a></b><br>
<sub><a href="https://github.com/spite">@spite</a> · <code>Three.js</code> <code>Underwater</code> <code>Simulation</code></sub><br>
<sub>从礁石间向上看，多种海带随水流摆动。阳光穿过水面的叶冠，在水下形成光束。 Hydrogen 负责初版，Opus 5.5 完成后续制作。</sub><br>
<sub><a href="https://spite.github.io/codevember-2026/17/"><b>🕹️ 立即试玩</b></a> · <a href="https://github.com/spite/codevember-2026/blob/main/17/README.md">📦 项目仓库</a> · <a href="https://github.com/spite/codevember-2026/tree/main/17">📦 源码</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/SanjayBuildsAI/status/2132431947121004578"><img src="https://pbs.twimg.com/amplify_video_thumb/2132430304149487616/img/NbuB6vxnlM9ZW_os.jpg" width="100%" alt="Polychrome 4K Parthenon Reconstruction in Blender (438 BCE)"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/SanjayBuildsAI/status/2132431947121004578">Polychrome 4K Parthenon Reconstruction in Blender (438 BCE)</a></b><br>
<sub><a href="https://x.com/SanjayBuildsAI">@SanjayBuildsAI</a> · <code>Blender</code> <code>4K 3D</code> <code>Historical Reconstruction</code></sub><br>
<sub>使用 Gemini 4 Neon 与 Blender 将帕特农神庙从风化白石废墟复原为公元前 438 年彩绘盛景的 4K 三维漫游：完整呈现朱砂红、埃及蓝、金箔浮雕、开启的青铜大门以及映在橄榄油池中的金象牙雅典娜神像。</sub><br>
<sub><a href="https://x.com/SanjayBuildsAI/status/2132431947121004578">▶ 原帖视频</a></sub>
</td>
</tr>
</table>

</details>

<p align="center"><b><a href="catalog/3d-scenes.md">查看「3D 场景与交互体验」全部 232 个视觉卡片 →</a></b></p>
<div align="right"><a href="#contents">↑ 返回目录</a></div>

<a id="voxels-architecture"></a>
## 🧱 体素世界与程序化建筑 (Voxel Worlds & Procedural Architecture)

高精度体素微缩景观（城堡、宝塔、浮空岛、霍格沃茨）、程序化城市街区、建筑剖面与方块生存沙盒。

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/cfenghub/status/2128004458382823567"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-hydrogen/main/previews/2128004458382823567.webp" width="100%" alt="Twilight Floating Island"></a><br>
<img src="assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://x.com/cfenghub/status/2128004458382823567">Twilight Floating Island</a></b><br>
<sub><a href="https://x.com/cfenghub">@cfenghub</a> · <code>Three.js</code> <code>3DGS</code> <code>Pixel Art</code></sub><br>
<sub>Three.js 搭出风车、房屋和灯塔，约 21 万个高斯点塑造光影。像素调色板让暮色中的浮岛有了复古质感。</sub><br>
<sub><a href="https://x.com/cfenghub/status/2128004458382823567">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://vestigial-ruins.ai.studio"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2111932070079701238.webp" width="100%" alt="Vestigia: Five Ruins in 3D"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://vestigial-ruins.ai.studio">Vestigia: Five Ruins in 3D</a></b><br>
<sub><a href="https://x.com/soumyadesign">@soumyadesign</a> · <code>Three.js</code> <code>WebGL2</code> <code>GLSL</code></sub><br>
<sub>五处历史遗迹可以旋转查看。每座建筑附六个空间标注，SVG 信息层与 WebGL2 模型相互对应。</sub><br>
<sub><a href="https://vestigial-ruins.ai.studio"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/soumyadesign/status/2111932070079701238">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/dummerspast39/status/2112989454239416450"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-carbon-guide-and-use-cases/posters/2112989347301519360-42c02806db71.jpg" width="100%" alt="Hogwarts Voxel Castle Build"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/dummerspast39/status/2112989454239416450">Hogwarts Voxel Castle Build</a></b><br>
<sub><a href="https://x.com/dummerspast39">@dummerspast39</a> · <code>Three.js</code> <code>Voxel</code> <code>InstancedMesh</code></sub><br>
<sub>由 Gemini 4 Carbon 构建的宏大霍格沃茨魔法学校体素群像，完整还原悬崖底座、主塔楼、大厅礼堂与周边湖泊。</sub><br>
<sub><a href="https://x.com/dummerspast39/status/2112989454239416450">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/SamuelAlbanie/status/2123174412488716605"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/posters/case-36-1-72acb7ce83d2.jpg" width="100%" alt="King&#x27;s College Chapel 3D Cutaway"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/SamuelAlbanie/status/2123174412488716605">King&#x27;s College Chapel 3D Cutaway</a></b><br>
<sub><a href="https://x.com/SamuelAlbanie">@SamuelAlbanie</a> · <code>Three.js</code> <code>Architectural Cutaway</code></sub><br>
<sub>剑桥国王学院礼拜堂（King&#x27;s College Chapel）交互式 3D 建筑模型，支持在哥特式外立面与内部扇形拱顶剖视图之间一键切换。</sub><br>
<sub><a href="https://x.com/SamuelAlbanie/status/2123174412488716605">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/Adidotdev/status/2120158160074002823"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2120158160074002823.webp" width="100%" alt="Standalone HTML Voxel City with Trains &amp; Airships"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/Adidotdev/status/2120158160074002823">Standalone HTML Voxel City with Trains &amp; Airships</a></b><br>
<sub><a href="https://x.com/Adidotdev">@Adidotdev</a> · <code>Single HTML</code> <code>Three.js</code> <code>Voxel</code></sub><br>
<sub>单 HTML 文件实现的蒸汽朋克立体体素城市，包含穿城行驶的铁道列车、空中巡航飞艇与多层级街区建筑。</sub><br>
<sub><a href="https://x.com/Adidotdev/status/2120158160074002823">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/SPAC89/status/2112849450993336595"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-carbon-guide-and-use-cases/posters/2112848304245481472-1988e3f7ab74.jpg" width="100%" alt="Sky Railway Voxel City"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/SPAC89/status/2112849450993336595">Sky Railway Voxel City</a></b><br>
<sub><a href="https://x.com/SPAC89">@SPAC89</a> · <code>Three.js</code> <code>Voxel</code> <code>Diorama</code></sub><br>
<sub>云端高架铁道与体素都市结合的微缩沙盘景观，列车沿跨空拱桥在浮岛楼宇间穿梭。</sub><br>
<sub><a href="https://x.com/SPAC89/status/2112849450993336595">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/Lentils80/status/2123226306351661099"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/posters/case-51-1-e38a5f2c5e9e.jpg" width="100%" alt="Voxel Fantasy Castle (Neon xHigh)"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/Lentils80/status/2123226306351661099">Voxel Fantasy Castle (Neon xHigh)</a></b><br>
<sub><a href="https://x.com/Lentils80">@Lentils80</a> · <code>Three.js</code> <code>Voxel</code> <code>Neon xHigh</code></sub><br>
<sub>开启 Gemini 4 Neon xHigh 高推理档生成的幻想风格体素城堡群，城墙垛口、护城河桥与高低塔楼层次极其丰富。</sub><br>
<sub><a href="https://x.com/Lentils80/status/2123226306351661099">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/SamuelAlbanie/status/2123174416154759418"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/posters/case-37-1-56962c64e01c.jpg" width="100%" alt="River Valley Multi-Arch Viaduct &amp; Train"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/SamuelAlbanie/status/2123174416154759418">River Valley Multi-Arch Viaduct &amp; Train</a></b><br>
<sub><a href="https://x.com/SamuelAlbanie">@SamuelAlbanie</a> · <code>Three.js</code> <code>Procedural Terrain</code> <code>Architecture</code></sub><br>
<sub>跨越翠绿河谷的多拱石砌铁路高架桥 3D 场景，配有行驶中的蒸汽列车与多机位观察视角切换。</sub><br>
<sub><a href="https://x.com/SamuelAlbanie/status/2123174416154759418">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/choblin29/status/2120189430782734608"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2120189430782734608.webp" width="100%" alt="Interactive 3D Exhibition of Eiffel Tower Construction"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/choblin29/status/2120189430782734608">Interactive 3D Exhibition of Eiffel Tower Construction</a></b><br>
<sub><a href="https://x.com/choblin29">@choblin29</a> · <code>Three.js</code> <code>Historical Architecture</code> <code>Timeline</code></sub><br>
<sub>分阶段还原 1887–1889 年埃菲尔铁塔钢结构建造历程的交互式 3D 数字展厅。</sub><br>
<sub><a href="https://x.com/choblin29/status/2120189430782734608">▶ 原帖视频</a></sub>
</td>
</tr>
</table>

<details>
<summary><b>展开本分类更多精选卡片 (+9)</b></summary>

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/LeslieNooteboom/status/2120204269173563872"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2120204269173563872.webp" width="100%" alt="Cinematic Walkthrough of Coventry Cathedral"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/LeslieNooteboom/status/2120204269173563872">Cinematic Walkthrough of Coventry Cathedral</a></b><br>
<sub><a href="https://x.com/LeslieNooteboom">@LeslieNooteboom</a> · <code>Three.js</code> <code>Architecture</code> <code>Cinematic Camera</code></sub><br>
<sub>考文垂大教堂（Coventry Cathedral）遗址与哥特式花窗拱廊的电影级 3D 漫游复原。</sub><br>
<sub><a href="https://x.com/LeslieNooteboom/status/2120204269173563872">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/JeudryPena28376/status/2110190016097866107"><img src="https://media.skillry.dev/gemini-4-argon/2110190016097866107/preview.4c7e2cb662b4.webp" width="100%" alt="Browser Minecraft Survival Clone"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/JeudryPena28376/status/2110190016097866107">Browser Minecraft Survival Clone</a></b><br>
<sub><a href="https://x.com/JeudryPena28376">@JeudryPena28376</a> · <code>Three.js</code> <code>Voxel Terrain</code> <code>Survival</code></sub><br>
<sub>在浏览器中直接运行的 Minecraft 生存模式复刻，支持无限随机种子多生物群系地形、合成系统与昼夜循环，附完整 Prompt。</sub><br>
<sub><a href="https://x.com/JeudryPena28376/status/2110190016097866107">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#minecraft-browser-survival">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/yohakujpn/status/2121146464466604147"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/model-repo-media/awesome-gemini-4-hydrogen-use-cases/hydrogen-20261117/media/2121146464466604147-1-poster-34aeeb54a6af.jpg" width="100%" alt="Cities: Skylines-Style 3D City Builder"></a><br>
<img src="assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://x.com/yohakujpn/status/2121146464466604147">Cities: Skylines-Style 3D City Builder</a></b><br>
<sub><a href="https://x.com/yohakujpn">@yohakujpn</a> · <code>Three.js</code> <code>City Builder</code> <code>Simulation</code></sub><br>
<sub>受《城市：天际线》启发用 Gemini 4 Hydrogen 快速构建的道路规划与分区建城交互工具。</sub><br>
<sub><a href="https://x.com/yohakujpn/status/2121146464466604147">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/npaka123/status/2110115515331129364"><img src="https://media.skillry.dev/gemini-4-argon/2110115515331129364/preview.531fa2b7461b.webp" width="100%" alt="Procedural Japanese Shrine via Blender 5.x Python"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/npaka123/status/2110115515331129364">Procedural Japanese Shrine via Blender 5.x Python</a></b><br>
<sub><a href="https://x.com/npaka123">@npaka123</a> · <code>Blender Python</code> <code>GLB Export</code> <code>Procedural</code></sub><br>
<sub>仅使用 Blender 标准 Python API 全程序化生成鸟居、社殿、石板路与石灯笼并自动导出 GLB 资产的脚本范例。</sub><br>
<sub><a href="https://x.com/npaka123/status/2110115515331129364">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#blender-japanese-shrine">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/doe_naps/status/2124548607064064494"><img src="https://pbs.twimg.com/amplify_video_thumb/2124523850654531585/img/bqv5Hfxp8rEbvEFv.jpg" width="100%" alt="St. Paul&#x27;s Cathedral Procedural Single HTML + Neon Aurora"></a><br>
<img src="assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/doe_naps/status/2124548607064064494">St. Paul&#x27;s Cathedral Procedural Single HTML + Neon Aurora</a></b><br>
<sub><a href="https://x.com/doe_naps">@doe_naps</a> · <code>Single HTML</code> <code>Procedural Architecture</code> <code>GLSL Aurora</code></sub><br>
<sub>跨模型接力杰作：Gemini 4 Hydrogen 先用 6,742 行单 HTML 程序化精雕伦敦圣保罗大教堂穹顶与柱廊，随后由 Neon 叠加自定义极光天幕与树木着色器。</sub><br>
<sub><a href="https://x.com/doe_naps/status/2124548607064064494">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/sonuv_dev/status/2127245344522322125"><img src="assets/banner.svg" width="100%" alt="Self-building voxel metropolis"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/sonuv_dev/status/2127245344522322125">Self-building voxel metropolis</a></b><br>
<sub><a href="https://x.com/sonuv_dev">@sonuv_dev</a> · <code>Three.js</code> <code>Voxel</code> <code>Procedural City</code></sub><br>
<sub>单文件 Three.js r128 体素城市：空的双岛长出拱桥、吊车、楼宇、车流、行人和船，并从白天过渡到黄昏。没有外部模型和贴图。作者在紧随其后的回复里贴出了完整提示词。</sub><br>
<sub><a href="https://x.com/sonuv_dev/status/2127245344522322125">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#neon-self-building-voxel-metropolis">📝 原版 Prompt (免费)</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/IamEmily2050/status/2128527073589473636"><img src="assets/banner.svg" width="100%" alt="Saltcrown Voxel City"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/IamEmily2050/status/2128527073589473636">Saltcrown Voxel City</a></b><br>
<sub><a href="https://x.com/IamEmily2050">@IamEmily2050</a> · <code>Voxel</code> <code>Antigravity</code></sub><br>
<sub>在 Antigravity 中使用 Gemini 4 Neon High 纯代码构筑的 1.8 公里见方盐滩奇幻体素王城《Saltcrown》：包含 1,253 万个体素方块、3,513 个流式区块、盐柱长堤与高耸宫殿，点亮 2,860 盏火把与窗户光源并以 4K 渲染输出。</sub><br>
<sub><a href="https://x.com/IamEmily2050/status/2128527073589473636">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://labs.drashya.in/ashaval-neon/"><img src="https://seo-single-frontend-1300249583.cos.ap-hongkong.myqcloud.com/artifacts/6c2ae26f052aebe4186329cb6a392e7d4fcb2eb6c81a91e481b8970cc405ff62/kit/neon-g027.webp" width="100%" alt="Ashaval in Vermilion and Gold"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://labs.drashya.in/ashaval-neon/">Ashaval in Vermilion and Gold</a></b><br>
<sub><a href="https://x.com/drashyakuruwa">@drashyakuruwa</a> · <code>Interactive Architecture</code> <code>3D</code></sub><br>
<sub>从一幅描绘艾哈迈达巴德的画作重建可步行街区，保留朱红与金色基调，并能切换另外两种氛围。</sub><br>
<sub><a href="https://labs.drashya.in/ashaval-neon/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/drashyakuruwa/status/2123785995661529315">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/cfenghub/status/2117463779315462501"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2117463779315462501.webp" width="100%" alt="Life on a Floating Voxel Island"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/cfenghub/status/2117463779315462501">Life on a Floating Voxel Island</a></b><br>
<sub><a href="https://x.com/cfenghub">@cfenghub</a> · <code>Three.js</code> <code>Voxel</code> <code>Simulation</code></sub><br>
<sub>岛上居民会在下雨时找屋檐、饥饿时去吃饭，热气球经过时还会抬头。天气和日夜在单页体素世界中轮转。</sub><br>
<sub><a href="https://x.com/cfenghub/status/2117463779315462501">▶ 原帖视频</a></sub>
</td>
</tr>
</table>

</details>

<p align="center"><b><a href="catalog/voxels-architecture.md">查看「体素世界与程序化建筑」全部 62 个视觉卡片 →</a></b></p>
<div align="right"><a href="#contents">↑ 返回目录</a></div>

<a id="mechanical-cutaways"></a>
## ⚙️ 机械工程、机器人与爆炸剖视图 (Mechanical Engineering, Robotics & Cutaways)

支持透视（X-Ray）、剖切（Cutaway）与逐件爆炸拆解（Exploded View）的精密钟表、航空/汽车引擎、古机械与机器人仿真。

<table>
<tr>
<td width="33%" valign="top">
<a href="https://glass-works.ai/cameras"><img src="https://glass-works.ai/assets/cameras/503cx-v2.webp" width="100%" alt="GlassWorks Film Cameras"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://glass-works.ai/cameras">GlassWorks Film Cameras</a></b><br>
<sub><a href="https://x.com/trondw">@trondw</a> · <code>Three.js</code> <code>Optics</code> <code>Procedural Modeling</code></sub><br>
<sub>九款胶片相机和配套镜头按毫米尺度程序化建模。可检查机身、光圈与快门的联动，作者同时公开了源码。</sub><br>
<sub><a href="https://glass-works.ai/cameras"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/trondw/status/2126375249201783194">▶ 原帖视频</a> · <a href="https://github.com/TrondW/glassworks-cameras">📦 源码</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/noclipepe/status/2115556254101692515"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2115556254101692515.webp" width="100%" alt="Robotic Eye Blinking, Focusing &amp; Exploding into Parts"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/noclipepe/status/2115556254101692515">Robotic Eye Blinking, Focusing &amp; Exploding into Parts</a></b><br>
<sub><a href="https://x.com/noclipepe">@noclipepe</a> · <code>Three.js</code> <code>Exploded View</code> <code>Mechanical</code></sub><br>
<sub>Gemini 4 Carbon 标志性机械代表作：单条提示词约 30 分钟生成，仿生机械眼完成自然眨眼、光圈变焦后，沿轴线平滑爆炸拆解为数十个精密内部零件。</sub><br>
<sub><a href="https://x.com/noclipepe/status/2115556254101692515">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/noahvisualsx/status/2120319133254557926"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2120319133254557926.webp" width="100%" alt="3D Grand Complication Tourbillon Watch"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/noahvisualsx/status/2120319133254557926">3D Grand Complication Tourbillon Watch</a></b><br>
<sub><a href="https://x.com/noahvisualsx">@noahvisualsx</a> · <code>WebGL2</code> <code>PBR</code> <code>Horology</code></sub><br>
<sub>基于 WebGL2 实时渲染的大复杂功能陀飞轮机械腕表，展现蓝宝石表镜折射、金属倒角拉丝与多层擒纵轮系精密联动。</sub><br>
<sub><a href="https://x.com/noahvisualsx/status/2120319133254557926">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/lemomo_ai/status/2110187446906613901"><img src="https://media.skillry.dev/gemini-4-argon/2110187446906613901/preview.dcc7fc44f1fa.webp" width="100%" alt="Interactive Exploded Automatic Mechanical Watch"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/lemomo_ai/status/2110187446906613901">Interactive Exploded Automatic Mechanical Watch</a></b><br>
<sub><a href="https://x.com/lemomo_ai">@lemomo_ai</a> · <code>Single HTML</code> <code>Three.js</code> <code>Exploded View</code></sub><br>
<sub>单文件 `index.html` 实现的可交互、可逐层拆解自动上链机械腕表 3D 模型，附极具参考价值的 1,000 字中文工程约束 Prompt。</sub><br>
<sub><a href="https://x.com/lemomo_ai/status/2110187446906613901">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#exploded-mechanical-watch">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/SamuelAlbanie/status/2123174403038982379"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/posters/case-33-1-e80ac8cce5ad.jpg" width="100%" alt="Babbage&#x27;s Difference Engine No. 2"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/SamuelAlbanie/status/2123174403038982379">Babbage&#x27;s Difference Engine No. 2</a></b><br>
<sub><a href="https://x.com/SamuelAlbanie">@SamuelAlbanie</a> · <code>Three.js</code> <code>Mechanical Simulation</code> <code>Historical</code></sub><br>
<sub>巴贝奇 2 号差分机（Difference Engine No. 2）交互式 3D 机械仿真，同步展示多列黄铜十进制齿轮柱啮合与计算数值读数面板。</sub><br>
<sub><a href="https://x.com/SamuelAlbanie/status/2123174403038982379">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/SamuelAlbanie/status/2123174406419828813"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/posters/case-34-1-8f404bea04c4.jpg" width="100%" alt="Antikythera Mechanism 3D Reconstruction"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/SamuelAlbanie/status/2123174406419828813">Antikythera Mechanism 3D Reconstruction</a></b><br>
<sub><a href="https://x.com/SamuelAlbanie">@SamuelAlbanie</a> · <code>Three.js</code> <code>Gear Kinematics</code> <code>Cutaway</code></sub><br>
<sub>古希腊安提基特拉机械（Antikythera Mechanism）3D 交互复原，支持在海底出土残骸态、内部重建青铜齿轮组与天文历法表盘之间切换。</sub><br>
<sub><a href="https://x.com/SamuelAlbanie/status/2123174406419828813">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://thtbee.github.io/waggles/kestrel-k1/"><img src="https://media.skillry.dev/gemini-4-argon/2110390964028330106/preview.608fd92657c6.webp" width="100%" alt="Kestrel K1 Futuristic Humanoid Robot"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://thtbee.github.io/waggles/kestrel-k1/">Kestrel K1 Futuristic Humanoid Robot</a></b><br>
<sub><a href="https://x.com/thtbee_">@thtbee_</a> · <code>Three.js</code> <code>Blender</code> <code>Exploded View</code></sub><br>
<sub>结合 Three.js 与 Blender 迭代构建的未来派双足人形机器人交互检视器，支持全身装甲爆炸拆解视图与多种预设姿态切换，附在线试玩与源码。</sub><br>
<sub><a href="https://thtbee.github.io/waggles/kestrel-k1/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/thtbee_/status/2110390964028330106">▶ 原帖视频</a> · <a href="https://github.com/thtbee/waggles">📦 源码</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/SamuelAlbanie/status/2123174409284260270"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/posters/case-35-1-acc3f3a6f94a.jpg" width="100%" alt="3D Aerodynamic Visual Wind Tunnel"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/SamuelAlbanie/status/2123174409284260270">3D Aerodynamic Visual Wind Tunnel</a></b><br>
<sub><a href="https://x.com/SamuelAlbanie">@SamuelAlbanie</a> · <code>Three.js</code> <code>Fluid Streamlines</code> <code>Physics</code></sub><br>
<sub>交互式 3D 空气动力学风洞实验室，实时可视化彩色烟流线绕过不同几何截面与机翼迎角时的层流与湍流分离。</sub><br>
<sub><a href="https://x.com/SamuelAlbanie/status/2123174409284260270">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/RoundtableSpace/status/2115794531136258115"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2115794531136258115.webp" width="100%" alt="Interactive 3D Helicopter Engineering Viewer"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/RoundtableSpace/status/2115794531136258115">Interactive 3D Helicopter Engineering Viewer</a></b><br>
<sub><a href="https://x.com/RoundtableSpace">@RoundtableSpace</a> · <code>Three.js</code> <code>Aerospace</code> <code>Cutaway</code></sub><br>
<sub>支持旋翼倾斜盘、涡轴发动机舱与机身结构分层检视的交互式 3D 直升机工程查看器。</sub><br>
<sub><a href="https://x.com/RoundtableSpace/status/2115794531136258115">▶ 原帖视频</a></sub>
</td>
</tr>
</table>

<details>
<summary><b>展开本分类更多精选卡片 (+14)</b></summary>

<table>
<tr>
<td width="33%" valign="top">
<a href="https://seraphimserapis.github.io/Argon-18-Nitrogen-Pro-Demo/"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2110041849767383472.webp" width="100%" alt="Argon 18 Nitrogen Pro Road Bike Demo"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://seraphimserapis.github.io/Argon-18-Nitrogen-Pro-Demo/">Argon 18 Nitrogen Pro Road Bike Demo</a></b><br>
<sub><a href="https://x.com/SeraAndroid">@SeraAndroid</a> · <code>Three.js</code> <code>Product 3D</code></sub><br>
<sub>碳纤维气动公路车 Argon 18 Nitrogen Pro 的交互式 3D 产品展示页，支持在线自由旋转检视车架几何与传动套件。</sub><br>
<sub><a href="https://seraphimserapis.github.io/Argon-18-Nitrogen-Pro-Demo/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/SeraAndroid/status/2110041849767383472">▶ 原帖视频</a> · <a href="https://github.com/SeraphimSerapis/Argon-18-Nitrogen-Pro-Demo">📦 源码</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/thebuggeddev/status/2123170821250400282"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2123170821250400282.webp" width="100%" alt="Robotic Quadruped Animated from Single Image"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/thebuggeddev/status/2123170821250400282">Robotic Quadruped Animated from Single Image</a></b><br>
<sub><a href="https://x.com/thebuggeddev">@thebuggeddev</a> · <code>Image-to-3D</code> <code>Three.js</code> <code>IK Gait</code></sub><br>
<sub>仅输入单张静态参考图，由 Gemini 4 Neon 反推机械关节结构并生成具备逆运动学（IK）步态行走动画的 3D 四足机器狗。</sub><br>
<sub><a href="https://x.com/thebuggeddev/status/2123170821250400282">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://sidramiconi.com/atp-synthase/"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2121745863827697687.webp" width="100%" alt="Manipulable 3D Mitochondrial Molecular Motor"></a><br>
<img src="assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://sidramiconi.com/atp-synthase/">Manipulable 3D Mitochondrial Molecular Motor</a></b><br>
<sub><a href="https://x.com/SidraMiconi">@SidraMiconi</a> · <code>Three.js</code> <code>Bio-Nanomechanics</code> <code>Education</code></sub><br>
<sub>用 Gemini 4 Hydrogen 构建的可交互操控线粒体 ATP 合酶分子马达 3D 生物纳米机械模型，直观演示质子梯度驱动转子合成过程。</sub><br>
<sub><a href="https://sidramiconi.com/atp-synthase/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/SidraMiconi/status/2121745863827697687">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/thebuggeddev/status/2126004214560383328"><img src="https://pbs.twimg.com/amplify_video_thumb/2126003187874512896/img/S58idkTVvQHP2nlz.jpg" width="100%" alt="Mechanical Octopus with 135-Bone IK &amp; Cosserat Physics"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/thebuggeddev/status/2126004214560383328">Mechanical Octopus with 135-Bone IK &amp; Cosserat Physics</a></b><br>
<sub><a href="https://x.com/thebuggeddev">@thebuggeddev</a> · <code>Three.js</code> <code>WebGPU</code> <code>Cosserat Physics</code></sub><br>
<sub>Gemini 4 Neon 在 Three.js WebGPU 中实现的硬核仿生机械章鱼：135 骨骼程序化绑定、地形自适应逆运动学（IK）、Cosserat 弹性杆游泳物理与 9 阶段触手抓取系统。</sub><br>
<sub><a href="https://x.com/thebuggeddev/status/2126004214560383328">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/thebuggeddev/status/2127396006254006300"><img src="assets/banner.svg" width="100%" alt="Interactive Zeitmaschine mechanical sim"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/thebuggeddev/status/2127396006254006300">Interactive Zeitmaschine mechanical sim</a></b><br>
<sub><a href="https://x.com/thebuggeddev">@thebuggeddev</a> · <code>Three.js</code> <code>WebGPU</code> <code>Blender</code></sub><br>
<sub>把一张标题为「Bauanleitung: Die Zeitmaschine」的德国复古蓝图做成可交互机械模拟：39 个动画转轴、啮合齿轮、蒸汽热力、活塞、压力表和控件。蒸汽、热畸变和声音都是程序生成的。约两万行，bpy 配合 Three.js WebGPU。</sub><br>
<sub><a href="https://x.com/thebuggeddev/status/2127396006254006300">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/teddyaisi/status/2121786734124175574"><img src="assets/banner.svg" width="100%" alt="Rose-Gold Tourbillon Macro"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <img src="assets/badges/argon.svg" height="15" alt="Argon"> <img src="assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://x.com/teddyaisi/status/2121786734124175574">Rose-Gold Tourbillon Macro</a></b><br>
<sub><a href="https://x.com/teddyaisi">@teddyaisi</a> · <code>Three.js</code></sub><br>
<sub>同一份 Three.js 简报交给 Carbon、Argon 和 Hydrogen：表内微距、旋转的玫瑰金陀飞轮框架，以及一张会胀缩的蓝钢游丝。</sub><br>
<sub><a href="https://x.com/teddyaisi/status/2121786734124175574">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/kimmonismus/status/2120940734090276969"><img src="assets/banner.svg" width="100%" alt="VANTA CORE 可拆解装置"></a><br>
<img src="assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://x.com/kimmonismus/status/2120940734090276969">VANTA CORE 可拆解装置</a></b><br>
<sub><a href="https://x.com/kimmonismus">@kimmonismus</a> · <code>Three.js</code> <code>Shader</code></sub><br>
<sub>虚构装置 VANTA CORE 的交互剖视：Three.js 材质加着色器驱动的核心，滑杆把六组部件拉开，方便逐层检视。</sub><br>
<sub><a href="https://x.com/kimmonismus/status/2120940734090276969">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/AI_Insta07/status/2121167304037642446"><img src="assets/banner.svg" width="100%" alt="Exploded Butterfly"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/AI_Insta07/status/2121167304037642446">Exploded Butterfly</a></b><br>
<sub><a href="https://x.com/AI_Insta07">@AI_Insta07</a> · <code>Three.js</code></sub><br>
<sub>一张蝴蝶照片被 Argon Medium 拆成 15 个部件的 Three.js 解剖：翅膀扇动、悬停、爆炸分解，还能在自然、混合和线框之间切换。</sub><br>
<sub><a href="https://x.com/AI_Insta07/status/2121167304037642446">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/Motion_Viz/status/2127393962034119006"><img src="assets/banner.svg" width="100%" alt="Porsche 911 GT3 engine teardown in Blender"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/Motion_Viz/status/2127393962034119006">Porsche 911 GT3 engine teardown in Blender</a></b><br>
<sub><a href="https://x.com/Motion_Viz">@Motion_Viz</a> · <code>Blender</code></sub><br>
<sub>使用 Gemini 4 Neon 驱动 Blender 5.3 构建的 1,232 零件保时捷 911 GT3 4.0L 水平对置六缸发动机逐层拆解动画，严格遵循 102×81.5mm 缸径冲程、138mm 钛合金连杆、双滚子正时链条与六独立节气门工程规格，在 720 帧内沿真实装配轴线完成爆炸展开。</sub><br>
<sub><a href="https://x.com/Motion_Viz/status/2127393962034119006">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/alohaproxy/status/2122609183837049037"><img src="assets/banner.svg" width="100%" alt="Sci-Fi Mech Assembling and Launching in Three.js"></a><br>
<img src="assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://x.com/alohaproxy/status/2122609183837049037">Sci-Fi Mech Assembling and Launching in Three.js</a></b><br>
<sub><a href="https://x.com/alohaproxy">@alohaproxy</a> · <code>Three.js</code></sub><br>
<sub>由 Gemini 4 Hydrogen 在 5 分钟内单次生成的 Three.js 电影级科幻机甲自组装升空动画：装甲模块逐件飞入咬合锁死、胸口反应堆充能点亮，随后伴随等离子推进尾焰与地面冲击波拔地冲天。</sub><br>
<sub><a href="https://x.com/alohaproxy/status/2122609183837049037">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#hydrogen-sci-fi-mech-piece-by-piece-assembly-launch">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/_AndrewBiernat/status/2123586091173413201"><img src="https://seo-single-frontend-1300249583.cos.ap-hongkong.myqcloud.com/artifacts/6c2ae26f052aebe4186329cb6a392e7d4fcb2eb6c81a91e481b8970cc405ff62/kit/neon-g024.webp" width="100%" alt="A 1968 Spectrometer Revisited"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/_AndrewBiernat/status/2123586091173413201">A 1968 Spectrometer Revisited</a></b><br>
<sub><a href="https://x.com/_AndrewBiernat">@_AndrewBiernat</a> · <code>3D</code> <code>Blueprints</code> <code>Science Visualization</code></sub><br>
<sub>作者将家人保存的 1968 年仪器图纸交给 Neon，把当年为 NASA 制造的光谱仪做成可交互的立体模型。</sub><br>
<sub><a href="https://x.com/_AndrewBiernat/status/2123586091173413201">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/FiniYang/status/2122303514907214287"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-hydrogen/main/previews/2122303514907214287.webp" width="100%" alt="Steam Locomotive in 68 Parts"></a><br>
<img src="assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://x.com/FiniYang/status/2122303514907214287">Steam Locomotive in 68 Parts</a></b><br>
<sub><a href="https://x.com/FiniYang">@FiniYang</a> · <code>Three.js</code> <code>Exploded View</code> <code>Kinematics</code></sub><br>
<sub>沿装配方向拆开蒸汽机车的 68 个程序化零件，观察连杆、阀动机构以及锅炉内的铜管。</sub><br>
<sub><a href="https://x.com/FiniYang/status/2122303514907214287">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://sam1983aing.github.io/senna-800kg/"><img src="https://raw.githubusercontent.com/Sam1983Aing/senna-800kg/main/media/senna-hero.jpg" width="100%" alt="Senna 800KG"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://sam1983aing.github.io/senna-800kg/">Senna 800KG</a></b><br>
<sub><a href="https://github.com/Sam1983Aing">@Sam1983Aing</a> · <code>Three.js</code> <code>Scroll Animation</code> <code>Automotive</code></sub><br>
<sub>滚动页面让镜头沿风洞里的汽车移动，查看气流轨迹、透视车身并更换车漆。作者记录了 Argon 参与的首轮设计。</sub><br>
<sub><a href="https://sam1983aing.github.io/senna-800kg/"><b>🕹️ 立即试玩</b></a> · <a href="https://github.com/Sam1983Aing/senna-800kg">📦 项目仓库</a> · <a href="https://github.com/Sam1983Aing/senna-800kg/tree/main/src">📦 源码</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/TheCodeOfJoel/status/2132471922067665281"><img src="https://pbs.twimg.com/amplify_video_thumb/2132380773382823936/img/p-qmTjZSE9Qhvsym.jpg" width="100%" alt="Bambu Station L One-Shot 3D Hardware Model &amp; Blender Animation"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/TheCodeOfJoel/status/2132471922067665281">Bambu Station L One-Shot 3D Hardware Model &amp; Blender Animation</a></b><br>
<sub><a href="https://x.com/TheCodeOfJoel">@TheCodeOfJoel</a> · <code>Blender</code> <code>Antigravity</code> <code>3D Modeling</code></sub><br>
<sub>在 Antigravity 中驱动 Gemini 4 Carbon 仅凭参考照片在约 15 分钟内一次性完成 Bambu Station L 硬件工业建模与 Blender 机械开合动画渲染。</sub><br>
<sub><a href="https://x.com/TheCodeOfJoel/status/2132471922067665281">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top"></td>
</tr>
</table>

</details>

<p align="center"><b><a href="catalog/mechanical-cutaways.md">查看「机械工程、机器人与爆炸剖视图」全部 79 个视觉卡片 →</a></b></p>
<div align="right"><a href="#contents">↑ 返回目录</a></div>

<a id="shaders-particles"></a>
## ✨ Shader 着色器、粒子与生成艺术 (Shaders, Particles & Generative Art)

纯 GLSL 片元着色器、光线步进（Raymarching）黑洞与分形、万级发光粒子变形、流体软体物理与算法生成艺术。

<table>
<tr>
<td width="33%" valign="top">
<a href="https://codevember-2026-day-14.andrewvoirol.com/"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-hydrogen/main/previews/2122000359602196495.webp" width="100%" alt="Tension: A Rubber Band Ball"></a><br>
<img src="assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://codevember-2026-day-14.andrewvoirol.com/">Tension: A Rubber Band Ball</a></b><br>
<sub><a href="https://x.com/AI_Andrew">@AI_Andrew</a> · <code>WebGPU</code> <code>Three.js</code> <code>Soft Body</code></sub><br>
<sub>拖动一团互相缠绕的彩色橡皮筋，观察绷紧和松开时的形变。作品来自 Andrew Voirol 的 Codevember 第十四天。</sub><br>
<sub><a href="https://codevember-2026-day-14.andrewvoirol.com/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/AI_Andrew/status/2122000359602196495">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/sonuv_dev/status/2126548176022958516"><img src="https://pbs.twimg.com/media/HYMESf9a8AE2au9.jpg" width="100%" alt="Pure GLSL Fractal Experience"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/sonuv_dev/status/2126548176022958516">Pure GLSL Fractal Experience</a></b><br>
<sub><a href="https://x.com/sonuv_dev">@sonuv_dev</a> · <code>Single HTML</code> <code>Pure GLSL</code> <code>Raymarching</code></sub><br>
<sub>单 HTML + 单个原生 GLSL 片元着色器（Fragment Shader），实时渲染无限分形穿梭、液态鎏金 Mandelbulb 与全息铬合金 Gyroids。</sub><br>
<sub><a href="https://x.com/sonuv_dev/status/2126548176022958516">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#neon-pure-glsl-fractal-experience">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/srikanthvaluri/status/2126568347878002939"><img src="https://pbs.twimg.com/amplify_video_thumb/2126568009787666432/img/UKXpaoTjsIbZ0an6.jpg" width="100%" alt="18,000 Glowing Particle Morphing Shapes"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/srikanthvaluri/status/2126568347878002939">18,000 Glowing Particle Morphing Shapes</a></b><br>
<sub><a href="https://x.com/srikanthvaluri">@srikanthvaluri</a> · <code>Three.js</code> <code>GPU Particles</code> <code>Morphing</code></sub><br>
<sub>由 Gemini 4 Neon 生成的 18,000 个发光粒子在多种复杂 3D 几何拓扑形状之间丝滑插值变形的实时视觉演示。</sub><br>
<sub><a href="https://x.com/srikanthvaluri/status/2126568347878002939">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/White1637402/status/2115819588382568478"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2115819588382568478.webp" width="100%" alt="Real-Time Kerr Black Hole Raymarching in WebGL2"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/White1637402/status/2115819588382568478">Real-Time Kerr Black Hole Raymarching in WebGL2</a></b><br>
<sub><a href="https://x.com/White1637402">@White1637402</a> · <code>WebGL2</code> <code>GLSL</code> <code>Relativistic Raymarching</code></sub><br>
<sub>使用 WebGL2 实时光线步进（Raymarching）模拟旋转克尔黑洞（Kerr Metric）的非对称光子环、吸积盘相对论多普勒增亮与时空拖拽效应。</sub><br>
<sub><a href="https://x.com/White1637402/status/2115819588382568478">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/essjaykay755/status/2110294802189463868"><img src="https://media.skillry.dev/gemini-4-argon/2110294802189463868/preview.1489da92741a.webp" width="100%" alt="Cinematic Gargantua Black Hole Shader"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/essjaykay755/status/2110294802189463868">Cinematic Gargantua Black Hole Shader</a></b><br>
<sub><a href="https://x.com/essjaykay755">@essjaykay755</a> · <code>Single HTML</code> <code>Three.js</code> <code>GLSL</code></sub><br>
<sub>致敬《星际穿越》卡冈图雅的单文件 Three.js + 自定义 GLSL 黑洞渲染器，支持实时调节吸积盘色温与引力透镜扭曲，附完整 Prompt。</sub><br>
<sub><a href="https://x.com/essjaykay755/status/2110294802189463868">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#gargantua-black-hole">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/Adidotdev/status/2110079828531794317"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2110079828531794317.webp" width="100%" alt="Jelly-Physics Resin Block Miniature Island"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/Adidotdev/status/2110079828531794317">Jelly-Physics Resin Block Miniature Island</a></b><br>
<sub><a href="https://x.com/Adidotdev">@Adidotdev</a> · <code>React</code> <code>Three.js</code> <code>Custom GLSL</code></sub><br>
<sub>封存在透明环氧树脂方块中的微缩悬崖海滩景观，具备真实折射质感与随鼠标拨动果冻般Q弹晃动的软体水面着色器，附中文 Prompt。</sub><br>
<sub><a href="https://x.com/Adidotdev/status/2110079828531794317">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#resin-miniature-island">📝 原版 Prompt (免费)</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/dummerspast39/status/2116470583097438519"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2116470583097438519.webp" width="100%" alt="Single-Shader Coca-Cola Bottle"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/dummerspast39/status/2116470583097438519">Single-Shader Coca-Cola Bottle</a></b><br>
<sub><a href="https://x.com/dummerspast39">@dummerspast39</a> · <code>Three.js</code> <code>SDF Shader</code> <code>Refraction</code></sub><br>
<sub>不依赖外部 3D 模型，完全通过 SDF 着色器数学建模渲染经典弧形玻璃可乐瓶身、内部碳酸气泡与冷凝水珠折射。</sub><br>
<sub><a href="https://x.com/dummerspast39/status/2116470583097438519">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/majidmanzarpour/status/2123654802626220217"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/daily/2026-11-22-backfill/posters/case-109-1-06e38f5f5820.jpg" width="100%" alt="Procedural Kaiju Creature in Three.js TSL"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/majidmanzarpour/status/2123654802626220217">Procedural Kaiju Creature in Three.js TSL</a></b><br>
<sub><a href="https://x.com/majidmanzarpour">@majidmanzarpour</a> · <code>Three.js TSL</code> <code>WebGPU</code> <code>Procedural Creature</code></sub><br>
<sub>利用 Three.js Shading Language（TSL）完全程序化生成巨型怪兽（Kaiju）的鳞甲材质、背鳍生物发光与体积雾气。</sub><br>
<sub><a href="https://x.com/majidmanzarpour/status/2123654802626220217">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/shpotes/status/2110222482632286672"><img src="https://media.skillry.dev/gemini-4-argon/2110222482632286672/preview.61c5c8c84f81.webp" width="100%" alt="Translucent Gummy Bears Physics Toy"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/shpotes/status/2110222482632286672">Translucent Gummy Bears Physics Toy</a></b><br>
<sub><a href="https://x.com/shpotes">@shpotes</a> · <code>Single HTML</code> <code>Three.js</code> <code>SSS Material</code></sub><br>
<sub>单文件实现的次表面散射（SSS）半透明彩虹软糖熊桌面玩具，支持抓取挤压形变与果冻弹性碰撞，附 2,100 字详细 Prompt。</sub><br>
<sub><a href="https://x.com/shpotes/status/2110222482632286672">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#gummy-bears-physics">📝 原版 Prompt (免费)</a></sub>
</td>
</tr>
</table>

<details>
<summary><b>展开本分类更多精选卡片 (+10)</b></summary>

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/fofrAI/status/2110045963951956250"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2110045963951956250.webp" width="100%" alt="Fourier Epicycles — Mona Lisa Slow Reveal"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/fofrAI/status/2110045963951956250">Fourier Epicycles — Mona Lisa Slow Reveal</a></b><br>
<sub><a href="https://x.com/fofrAI">@fofrAI</a> · <code>Canvas 2D</code> <code>Fourier Transform</code> <code>Math Art</code></sub><br>
<sub>利用数百个旋转傅里叶本轮（Fourier Epicycles）级联一笔绘出《蒙娜丽莎》的数学可视化短片，附通用占位符模板 Prompt。</sub><br>
<sub><a href="https://x.com/fofrAI/status/2110045963951956250">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#fourier-epicycles-template">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://sam1983aing.github.io/ticket-tear/"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2113098378942828632.webp" width="100%" alt="Tearable Concert Ticket with Holographic Foil"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://sam1983aing.github.io/ticket-tear/">Tearable Concert Ticket with Holographic Foil</a></b><br>
<sub><a href="https://x.com/SammmAing">@SammmAing</a> · <code>Three.js</code> <code>Holographic Shader</code> <code>Cloth Tear</code></sub><br>
<sub>具备随视角变换全息镭射烫金着色器（Holographic Foil Shader）与沿虚线物理撕票手感的高质感交互式演出门票。</sub><br>
<sub><a href="https://sam1983aing.github.io/ticket-tear/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/SammmAing/status/2113098378942828632">▶ 原帖视频</a> · <a href="https://github.com/Sam1983Aing/ticket-tear">📦 源码</a> · <a href="prompts/community-prompts.md#argon-holographic-tearable-ticket">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/majidmanzarpour/status/2126145225965863286"><img src="https://pbs.twimg.com/amplify_video_thumb/2126145009820811264/img/SMkrlXKafnP6VJgb.jpg" width="100%" alt="Three.js 20 AAA Spell VFX in Pure Code"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/majidmanzarpour/status/2126145225965863286">Three.js 20 AAA Spell VFX in Pure Code</a></b><br>
<sub><a href="https://x.com/majidmanzarpour">@majidmanzarpour</a> · <code>Three.js</code> <code>Custom VFX</code> <code>Particles</code></sub><br>
<sub>用 Gemini 4 Neon 纯代码在 Three.js 里做出 20 种 AAA 级法术视觉特效（法阵能量环、冲击波爆炸、元素粒子流等），作者后续还开源了配套 Three.js 游戏技能包。</sub><br>
<sub><a href="https://x.com/majidmanzarpour/status/2126145225965863286">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://wrong-nebula.github.io/radiant"><img src="https://pbs.twimg.com/media/HYDNKyDbMAAepWa.jpg" width="100%" alt="Radiant-GI: Real-Time 3-Bounce Global Illumination for Three.js"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://wrong-nebula.github.io/radiant">Radiant-GI: Real-Time 3-Bounce Global Illumination for Three.js</a></b><br>
<sub><a href="https://x.com/WrongNebula">@WrongNebula</a> · <code>Three.js</code> <code>Path Tracing</code> <code>Real-Time GI</code></sub><br>
<sub>零预烘焙、实时 3 次弹射（3-bounce GPU patch path tracing）全局光照引擎 Radiant-GI，由 Gemini 4 Neon 驱动实现，附在线实时 Demo 与完整开源仓库。</sub><br>
<sub><a href="https://wrong-nebula.github.io/radiant"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/WrongNebula/status/2125937329248551253">▶ 原帖视频</a> · <a href="https://github.com/wrong-nebula/radiant">📦 源码</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/sonuv_dev/status/2125135912082571730"><img src="https://pbs.twimg.com/amplify_video_thumb/2125135078946922496/img/YkRU53jFkhb02bIK.jpg" width="100%" alt="Interactive Mediterranean Pool with Real-Time Caustics"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/sonuv_dev/status/2125135912082571730">Interactive Mediterranean Pool with Real-Time Caustics</a></b><br>
<sub><a href="https://x.com/sonuv_dev">@sonuv_dev</a> · <code>Single HTML</code> <code>Three.js</code> <code>GLSL Caustics</code></sub><br>
<sub>Gemini 4 Neon 在单个 HTML 文件中用 Three.js + 自定义水体着色器打造的交互式地中海泳池：实时水波折射、池底动态焦散（Caustics）、抛洒花朵漂浮物理与程序化水声。</sub><br>
<sub><a href="https://x.com/sonuv_dev/status/2125135912082571730">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/sonuv_dev/status/2126656628292505653"><img src="assets/banner.svg" width="100%" alt="EMBER // ASCII interactive portrait"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/sonuv_dev/status/2126656628292505653">EMBER // ASCII interactive portrait</a></b><br>
<sub><a href="https://x.com/sonuv_dev">@sonuv_dev</a> · <code>Canvas 2D</code> <code>ASCII</code> <code>Web Audio</code></sub><br>
<sub>单文件、无依赖的 2D Canvas 互动 ASCII 肖像：六种实时视觉模式、弹簧物理光标、色散冲击波、片假名解码雨和孔版纸质感，并带程序化音效。作者在自己的回复里贴出了完整提示词。</sub><br>
<sub><a href="https://x.com/sonuv_dev/status/2126656628292505653">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#neon-ember-ascii-interactive-portrait">📝 原版 Prompt (免费)</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/Vexo200/status/2126747785533780311"><img src="assets/banner.svg" width="100%" alt="20 procedural Three.js game spells"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/Vexo200/status/2126747785533780311">20 procedural Three.js game spells</a></b><br>
<sub><a href="https://x.com/Vexo200">@Vexo200</a> · <code>Three.js</code> <code>GLSL</code> <code>VFX</code></sub><br>
<sub>Gemini 4 Neon 纯代码生成的 20 个 Three.js 法术：黑洞、火墙、锁链笼、冰刺、巨手等，程序化网格加 GLSL，粒子只作点缀。角色来自 Tripo。作者在帖中给出技能提示词，并在回复里指向 threejs-game-skills 仓库。</sub><br>
<sub><a href="https://x.com/Vexo200/status/2126747785533780311">▶ 原帖视频</a> · <a href="https://github.com/majidmanzarpour/threejs-game-skills">🛠️ 共用技能库</a> · <a href="prompts/community-prompts.md#neon-20-procedural-threejs-game-spells">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/hakimieiqbal/status/2128461103122325979"><img src="assets/banner.svg" width="100%" alt="600 Procedural Combat VFX"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/hakimieiqbal/status/2128461103122325979">600 Procedural Combat VFX</a></b><br>
<sub><a href="https://x.com/hakimieiqbal">@hakimieiqbal</a> · <code>GLSL</code> <code>Shader</code></sub><br>
<sub>使用 Gemini 4 Neon 以纯代码批量构建的 600 余种实时游戏战斗视觉特效库，涵盖刀光斩击、雷火冰元素魔法、首领范围预警与地面裂隙粒子，配套可逐条慢放重播的交互审片工作台（零预渲染视频）。</sub><br>
<sub><a href="https://x.com/hakimieiqbal/status/2128461103122325979">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/meby_central/status/2123034440763146262"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-hydrogen/main/previews/2123034440763146262.webp" width="100%" alt="Depth of Field under Motion"></a><br>
<img src="assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://x.com/meby_central/status/2123034440763146262">Depth of Field under Motion</a></b><br>
<sub><a href="https://x.com/meby_central">@meby_central</a> · <code>WebGPU</code> <code>Three.js</code> <code>TSL</code></sub><br>
<sub>作者在 Three.js 和 WebGPU 路径追踪器中让降噪参数跟随弥散圈变化，展示移动时景深边缘的稳定性。</sub><br>
<sub><a href="https://x.com/meby_central/status/2123034440763146262">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/ottershrine/status/2131845293037523261"><img src="https://pbs.twimg.com/amplify_video_thumb/2131843004608716800/img/BdouKdFrNhxjiSnc.jpg" width="100%" alt="Meshless Relit 2D Room From Four Aligned PBR Maps"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/ottershrine/status/2131845293037523261">Meshless Relit 2D Room From Four Aligned PBR Maps</a></b><br>
<sub><a href="https://x.com/ottershrine">@ottershrine</a> · <code>GLSL</code> <code>PBR Relighting</code> <code>2.5D Shader</code></sub><br>
<sub>零三维网格的预渲染背景实时打光方案：利用 Nano Banana 3 生成严格对齐的颜色、深度、法线与粗糙度四张贴图，由 Gemini 4 Neon 编写自定义着色器管线，实现全分辨率手电筒动态光影与深度扫描特效。</sub><br>
<sub><a href="https://x.com/ottershrine/status/2131845293037523261">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top"></td>
<td width="33%" valign="top"></td>
</tr>
</table>

</details>

<p align="center"><b><a href="catalog/shaders-particles.md">查看「Shader 着色器、粒子与生成艺术」全部 77 个视觉卡片 →</a></b></p>
<div align="right"><a href="#contents">↑ 返回目录</a></div>

<a id="svg-motion-film"></a>
## 🎬 SVG 矢量、动态图形与代码短片 (SVG, Motion Graphics & Code Films)

精密交互式 SVG 矢量绘图、无缝循环运动学动画、动态排版 Showreel，以及确定性 60fps 音画同步代码电影。

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/itsfazley/status/2130232918354358637"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-hydrogen/main/previews/2130232918354358637.webp" width="100%" alt="Midnight Viaduct in ASCII"></a><br>
<img src="assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://x.com/itsfazley/status/2130232918354358637">Midnight Viaduct in ASCII</a></b><br>
<sub><a href="https://x.com/itsfazley">@itsfazley</a> · <code>Canvas</code> <code>ASCII</code> <code>Single HTML</code></sub><br>
<sub>深夜的蒸汽机车驶过石拱桥。单个 Canvas 用字符画出车灯光束、转动的连杆和水面倒影。</sub><br>
<sub><a href="https://x.com/itsfazley/status/2130232918354358637">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/IamEmily2050/status/2120605361615073681"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2120605361615073681.webp" width="100%" alt="Nocturne in D Minor — 3-Min 60fps Violin Concert Film"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/IamEmily2050/status/2120605361615073681">Nocturne in D Minor — 3-Min 60fps Violin Concert Film</a></b><br>
<sub><a href="https://x.com/IamEmily2050">@IamEmily2050</a> · <code>Three.js</code> <code>Headless Blender</code> <code>DSP Audio</code></sub><br>
<sub>在 Antigravity 中用 Gemini 4 Carbon 编排无头 Blender + Three.js + Node DSP + FFmpeg 生成的 3 分钟（10,800 帧无缝循环）月光沙龙小提琴独奏电影，琴弓触弦位置与真实采样音频包络精确耦合。</sub><br>
<sub><a href="https://x.com/IamEmily2050/status/2120605361615073681">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#solo-violin-salon-film">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/vamsibatchuk/status/2123170948568535488"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/posters/case-25-1-3927f6ba8991.jpg" width="100%" alt="Keats&#x27;s &#x27;To Autumn&#x27; Animated in Vanilla JS"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/vamsibatchuk/status/2123170948568535488">Keats&#x27;s &#x27;To Autumn&#x27; Animated in Vanilla JS</a></b><br>
<sub><a href="https://x.com/GeokenAI">@GeokenAI</a> (原作: @GeokenAI) · <code>Vanilla JS</code> <code>Canvas 2D</code> <code>Generative Poetry</code></sub><br>
<sub>纯原生 JavaScript 编写的济慈名诗《秋颂》（*To Autumn*）诗意粒子与手绘笔触动态视觉化作品（由 @vamsibatchuk 发帖分享并致谢创作者 @GeokenAI）。</sub><br>
<sub><a href="https://x.com/vamsibatchuk/status/2123170948568535488">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://ai.studio/apps/222fea70-e8f5-4ab6-8fbc-4977978a415d"><img src="https://media.skillry.dev/gemini-4-argon/2110049836204687857/preview.dbcb7a4b27f7.webp" width="100%" alt="Disney 3D Animation Principles 8s Seamless Loop"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://ai.studio/apps/222fea70-e8f5-4ab6-8fbc-4977978a415d">Disney 3D Animation Principles 8s Seamless Loop</a></b><br>
<sub><a href="https://x.com/fanxing321">@fanxing321</a> · <code>Single HTML</code> <code>Three.js</code> <code>Motion Design</code></sub><br>
<sub>单 HTML 演绎挤压拉伸、预备动作、跟随重叠等经典动画十二法则的 8 秒无缝循环 3D 短片，附在线预览与 4,200 字完整分镜 Prompt。</sub><br>
<sub><a href="https://ai.studio/apps/222fea70-e8f5-4ab6-8fbc-4977978a415d"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/fanxing321/status/2110049836204687857">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#3d-animation-principles-loop">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/xiaolinnihao/status/2110139482091741428"><img src="https://media.skillry.dev/gemini-4-argon/2110139482091741428/preview.57e7ab1ec188.webp" width="100%" alt="Deep-Sea Octopus Reel-to-Reel Tape DJ"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/xiaolinnihao/status/2110139482091741428">Deep-Sea Octopus Reel-to-Reel Tape DJ</a></b><br>
<sub><a href="https://x.com/xiaolinnihao">@xiaolinnihao</a> · <code>SVG / Canvas</code> <code>Multi-Limb Animation</code></sub><br>
<sub>深海珊瑚礁 DJ 台前的呆萌章鱼动画：8 条触手各自独立执行导带、推拉均衡器、拧旋钮与敲击鼓垫等不同机械动作，附原版中文 Prompt。</sub><br>
<sub><a href="https://x.com/xiaolinnihao/status/2110139482091741428">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#octopus-reel-to-reel-dj">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://ai.studio/apps/9c035576-7c25-4f44-8d2d-99d99a306f20"><img src="https://media.skillry.dev/gemini-4-argon/2110054004650852659/preview.dbd07744a72c.webp" width="100%" alt="Room → MacBook → M4 Chip → Atom → Quark Zoom"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://ai.studio/apps/9c035576-7c25-4f44-8d2d-99d99a306f20">Room → MacBook → M4 Chip → Atom → Quark Zoom</a></b><br>
<sub><a href="https://x.com/fanxing321">@fanxing321</a> · <code>Canvas / WebGL</code> <code>Infinite Zoom</code></sub><br>
<sub>纯代码生成的连续数量级微距推进动画：从书房桌面一路潜入 MacBook 内部 M4 芯片晶体管、原子核直至夸克尺度，支持在线观看。</sub><br>
<sub><a href="https://ai.studio/apps/9c035576-7c25-4f44-8d2d-99d99a306f20"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/fanxing321/status/2110054004650852659">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#room-to-quark-zoom">📝 原版 Prompt (免费)</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/dummerspast39/status/2112999200472596959"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2112999200472596959.webp" width="100%" alt="Photorealistic Cola Can Vector SVG"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/dummerspast39/status/2112999200472596959">Photorealistic Cola Can Vector SVG</a></b><br>
<sub><a href="https://x.com/dummerspast39">@dummerspast39</a> · <code>SVG</code> <code>Vector Gradients</code></sub><br>
<sub>纯内联 SVG 矢量渐变与高光路径绘制的写实金属易拉罐，展示 Gemini 4 Carbon 在复杂贝塞尔曲线与高光过渡上的惊人精度。</sub><br>
<sub><a href="https://x.com/dummerspast39/status/2112999200472596959">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/marcthecreatorr/status/2112894985267761333"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-carbon-guide-and-use-cases/posters/2112894899636862976-279e5a90cd0e.jpg" width="100%" alt="Interactive PS5 DualSense Controller SVG"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/marcthecreatorr/status/2112894985267761333">Interactive PS5 DualSense Controller SVG</a></b><br>
<sub><a href="https://x.com/marcthecreatorr">@marcthecreatorr</a> · <code>Interactive SVG</code> <code>CSS/JS</code></sub><br>
<sub>支持按键点击高亮、摇杆偏移与自适应扳机状态反馈的高还原度 PS5 DualSense 手柄交互式 SVG。</sub><br>
<sub><a href="https://x.com/marcthecreatorr/status/2112894985267761333">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/thebuggeddev/status/2124916161083314420"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/daily/2026-11-24/posters/case-256-1-8e764746331c.jpg" width="100%" alt="Scroll-Driven 3D Origami Folding Carousel"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/thebuggeddev/status/2124916161083314420">Scroll-Driven 3D Origami Folding Carousel</a></b><br>
<sub><a href="https://x.com/thebuggeddev">@thebuggeddev</a> · <code>Three.js</code> <code>Scroll Animation</code> <code>Origami</code></sub><br>
<sub>随页面滚动驱动平坦纸张实时折叠变形为纸船、蝴蝶与鲸鱼等立体折纸造型的交互式创意轮播网页。</sub><br>
<sub><a href="https://x.com/thebuggeddev/status/2124916161083314420">▶ 原帖视频</a></sub>
</td>
</tr>
</table>

<details>
<summary><b>展开本分类更多精选卡片 (+3)</b></summary>

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/leo114119/status/2115823149849714738"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2115823149849714738.webp" width="100%" alt="15-Second Pure SVG Motion Design Showreel"></a><br>
<img src="assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/leo114119/status/2115823149849714738">15-Second Pure SVG Motion Design Showreel</a></b><br>
<sub><a href="https://x.com/leo114119">@leo114119</a> · <code>Pure SVG</code> <code>Motion Graphics</code> <code>Kinetic Type</code></sub><br>
<sub>100% 纯 SVG 生成的 15 秒高密度几何转场与动态排版作品集短片（Showreel），附激发模型极限表现力的简短 Prompt。</sub><br>
<sub><a href="https://x.com/leo114119/status/2115823149849714738">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#showreel-15s-motion-design">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://share.gemini.google/imypiaPVQtWm"><img src="https://media.skillry.dev/gemini-4-argon/2110223926974640423/preview.788974015e1a.webp" width="100%" alt="Pelican Driving a Convertible Sports Car SVG"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://share.gemini.google/imypiaPVQtWm">Pelican Driving a Convertible Sports Car SVG</a></b><br>
<sub><a href="https://x.com/suandao_island">@suandao_island</a> · <code>Single HTML</code> <code>Inline SVG</code> <code>2D Animation</code></sub><br>
<sub>趣味升级版鹈鹕测试：单文件 SVG 绘制戴墨镜鹈鹕驾驶敞篷跑车疾驰的流畅循环 2D 动画，附 Gemini Share 在线链接。</sub><br>
<sub><a href="https://share.gemini.google/imypiaPVQtWm"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/suandao_island/status/2110223926974640423">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#argon-pelican-sports-car-svg">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://www.rege-dev.xyz/lab/word-fold"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2112082421063819273.webp" width="100%" alt="Word Fold"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://www.rege-dev.xyz/lab/word-fold">Word Fold</a></b><br>
<sub><a href="https://x.com/rege_dev">@rege_dev</a> · <code>Kinetic Typography</code> <code>Motion Design</code></sub><br>
<sub>把文字折叠、翻转和展开做成连续的动态排版试验。作者的实验页附有动画文件和配套技能。</sub><br>
<sub><a href="https://www.rege-dev.xyz/lab/word-fold"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/rege_dev/status/2112082421063819273">▶ 原帖视频</a></sub>
</td>
</tr>
</table>

</details>

<p align="center"><b><a href="catalog/svg-motion-film.md">查看「SVG 矢量、动态图形与代码短片」全部 156 个视觉卡片 →</a></b></p>
<div align="right"><a href="#contents">↑ 返回目录</a></div>

<a id="apps-tools-agents"></a>
## 🧰 交互应用、教学实验与智能体工作流 (Interactive Apps, Simulators & Agent Workflows)

Web 音乐合成器、电子电路与计算机模拟器、交互式 3D 科普课件、浏览器桌面系统，以及 Antigravity Swarm 多智能体协同案例。

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/SamuelAlbanie/status/2123174394889687151"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/posters/case-2-1-7cb8c5a2b86d.jpg" width="100%" alt="Logic-Gate to Circuit Board &amp; Retro Terminal Simulator"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/SamuelAlbanie/status/2123174394889687151">Logic-Gate to Circuit Board &amp; Retro Terminal Simulator</a></b><br>
<sub><a href="https://x.com/SamuelAlbanie">@SamuelAlbanie</a> · <code>Single HTML</code> <code>Electronics Sim</code> <code>UI</code></sub><br>
<sub>单条提示词无修直出的多层硬件电子仿真器：可从底层逻辑门电平信号一路向上检视到 PCB 电路板走线与复古荧光终端显示。</sub><br>
<sub><a href="https://x.com/SamuelAlbanie/status/2123174394889687151">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://argonsynth.netlify.app/"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2110109640419926325.webp" width="100%" alt="ArgonSynth — Playable Jupiter / Moog Web Synthesizer"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://argonsynth.netlify.app/">ArgonSynth — Playable Jupiter / Moog Web Synthesizer</a></b><br>
<sub><a href="https://x.com/maxescu">@maxescu</a> · <code>Web Audio API</code> <code>Synthesizer</code> <code>Interactive UI</code></sub><br>
<sub>致敬传奇模拟合成器 Roland Jupiter 与 Moog 的全功能 Web Audio 在线合成器工作站，旋钮阻尼、振荡器滤波包络与音序器均可真实演奏。</sub><br>
<sub><a href="https://argonsynth.netlify.app/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/maxescu/status/2110109640419926325">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/IamEmily2050/status/2110519826091495925"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2110519826091495925.webp" width="100%" alt="Playable 3D Analogue Synthesiser &amp; Turntable Studio"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/IamEmily2050/status/2110519826091495925">Playable 3D Analogue Synthesiser &amp; Turntable Studio</a></b><br>
<sub><a href="https://x.com/IamEmily2050">@IamEmily2050</a> · <code>Three.js</code> <code>Web Audio</code> <code>3D UI</code></sub><br>
<sub>全 3D 建模的可弹奏模拟合成器与黑胶唱机音乐工作室，兼具拟物金属旋钮光影与实时音频合成。</sub><br>
<sub><a href="https://x.com/IamEmily2050/status/2110519826091495925">▶ 原帖视频</a> · <a href="https://github.com/Emily2040/chrono-analogue-1974-synth-studio">📦 源码</a> · <a href="prompts/community-prompts.md#argon-3d-analogue-synth-turntable-studio">📝 原版 Prompt (免费)</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/IamEmily2050/status/2114948683888214414"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2114948683888214414.webp" width="100%" alt="1949 MONIAC Hydraulic Analog Computer Simulation"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/IamEmily2050/status/2114948683888214414">1949 MONIAC Hydraulic Analog Computer Simulation</a></b><br>
<sub><a href="https://x.com/IamEmily2050">@IamEmily2050</a> · <code>Three.js</code> <code>Fluid Economics</code> <code>Historical Sim</code></sub><br>
<sub>复刻 1949 年著名流体经济学模拟计算机 MONIAC 的交互式仿真，通过彩色水流、阀门与储水槽直观模拟宏观经济资金循环。</sub><br>
<sub><a href="https://x.com/IamEmily2050/status/2114948683888214414">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#argon-1949-moniac-hydraulic-computer">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/techartist_/status/2120957446202253803"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/model-repo-media/awesome-gemini-3.6-flash-guide-and-use-cases/hydrogen-20261113/media/U026-poster.jpg" width="100%" alt="Romeo and Juliet Interactive 3D Paper Theatre"></a><br>
<img src="assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://x.com/techartist_/status/2120957446202253803">Romeo and Juliet Interactive 3D Paper Theatre</a></b><br>
<sub><a href="https://x.com/techartist_">@techartist_</a> · <code>Three.js</code> <code>Paper Craft Shader</code> <code>EdTech</code></sub><br>
<sub>用 Gemini 4 Hydrogen 将莎士比亚《罗密欧与朱丽叶》转化为多层立体剪纸剧场（3D Paper Theatre）交互式文学学习体验。</sub><br>
<sub><a href="https://x.com/techartist_/status/2120957446202253803">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="http://cell-biology.ai.studio"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/model-repo-media/awesome-gemini-4-hydrogen-use-cases/hydrogen-20261117/media/2121354542344466565-1-poster-6a06a050f91c.jpg" width="100%" alt="WebGL2 Interactive Human Cell Encyclopedia"></a><br>
<img src="assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="http://cell-biology.ai.studio">WebGL2 Interactive Human Cell Encyclopedia</a></b><br>
<sub><a href="https://x.com/soumyadesign">@soumyadesign</a> · <code>WebGL2</code> <code>Biology 3D</code> <code>Interactive Learning</code></sub><br>
<sub>基于 WebGL2 构建的半透明人体细胞三维交互百科全书，可点击探索细胞核、线粒体、高尔基体与内质网结构及功能解析。</sub><br>
<sub><a href="http://cell-biology.ai.studio"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/soumyadesign/status/2121354542344466565">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://jquave.github.io/paintr/"><img src="https://media.skillry.dev/gemini-4-argon/2110209224383013053/preview.0842d7b055c2.webp" width="100%" alt="Paintr — Browser 3D Model Painting App"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://jquave.github.io/paintr/">Paintr — Browser 3D Model Painting App</a></b><br>
<sub><a href="https://x.com/jquave">@jquave</a> · <code>Three.js</code> <code>3D Texture Paint</code> <code>Web App</code></sub><br>
<sub>直接在浏览器中对 3D 模型表面进行实时笔刷绘制与材质上色的轻量级创作工具，提供 GitHub Pages 在线体验。</sub><br>
<sub><a href="https://jquave.github.io/paintr/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/jquave/status/2110209224383013053">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://ai.studio/apps/2fe7f912-10cc-4f41-b025-433aa40dfa78"><img src="https://media.skillry.dev/gemini-4-argon/2110048324325896220/preview.353da5f97167.webp" width="100%" alt="Windows 98 Retro Desktop OS in Browser"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://ai.studio/apps/2fe7f912-10cc-4f41-b025-433aa40dfa78">Windows 98 Retro Desktop OS in Browser</a></b><br>
<sub><a href="https://x.com/fanxing321">@fanxing321</a> · <code>HTML/CSS/JS</code> <code>Retro OS</code> <code>Desktop UI</code></sub><br>
<sub>像素级致敬经典 Windows 98 桌面系统，包含开始菜单、多窗口层叠拖拽、画图板与经典小工具，可在 AI Studio 直接在线操作。</sub><br>
<sub><a href="https://ai.studio/apps/2fe7f912-10cc-4f41-b025-433aa40dfa78"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/fanxing321/status/2110048324325896220">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#argon-windows-98-retro-ui">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/sakashiiiii/status/2110276716870647921"><img src="https://media.skillry.dev/gemini-4-argon/2110276716870647921/preview.17a2206b6b5e.webp" width="100%" alt="Zero-Dependency Quadtree &amp; Genetic Ecosystem Simulator"></a><br>
<img src="assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/sakashiiiii/status/2110276716870647921">Zero-Dependency Quadtree &amp; Genetic Ecosystem Simulator</a></b><br>
<sub><a href="https://x.com/sakashiiiii">@sakashiiiii</a> · <code>Single HTML</code> <code>Quadtree</code> <code>Genetic Algorithm</code></sub><br>
<sub>零第三方库单 HTML 实现的高性能生态演化沙盒，内置四叉树（Quadtree）空间碰撞加速、鱼群群体智能（Boids）与捕食者遗传算法进化。</sub><br>
<sub><a href="https://x.com/sakashiiiii/status/2110276716870647921">▶ 原帖视频</a> · <a href="prompts/community-prompts.md#quadtree-ecosystem-sim">📝 原版 Prompt (免费)</a></sub>
</td>
</tr>
</table>

<details>
<summary><b>展开本分类更多精选卡片 (+4)</b></summary>

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/Google/status/2123172290250621166"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/posters/case-29-1-5515f85f88ea.jpg" width="100%" alt="Blender Lab Bench Built via Antigravity Swarm"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/Google/status/2123172290250621166">Blender Lab Bench Built via Antigravity Swarm</a></b><br>
<sub><a href="https://x.com/Google">@Google</a> · <code>Antigravity Swarm</code> <code>Blender MCP</code> <code>Multi-Agent</code></sub><br>
<sub>Google 官方工作流演示：由 Gemini 4 Neon 驱动 Antigravity Swarm 多智能体分工调用 Blender，协同构建以 Gemini 4 元素周期表为主题的写实 3D 实验室工作台。</sub><br>
<sub><a href="https://x.com/Google/status/2123172290250621166">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/shengzheyao/status/2120944141559550409"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2120944141559550409.webp" width="100%" alt="Multi-Agent CLI Swarm Building 16 Canvas Mini-Apps"></a><br>
<img src="assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://x.com/shengzheyao/status/2120944141559550409">Multi-Agent CLI Swarm Building 16 Canvas Mini-Apps</a></b><br>
<sub><a href="https://x.com/shengzheyao">@shengzheyao</a> · <code>Multi-Agent Swarm</code> <code>HTML5 Canvas</code> <code>Parallel Build</code></sub><br>
<sub>利用 Gemini 4 Hydrogen 的高吞吐低延迟优势，编排终端多智能体集群一次性并行规划、实现并验收 16 个独立交互式 Canvas 应用。</sub><br>
<sub><a href="https://x.com/shengzheyao/status/2120944141559550409">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/ivanleomk/status/2127318769064378869"><img src="https://pbs.twimg.com/media/HYXBKbvaUAEWOiS.jpg" width="100%" alt="Living isometric bonsai wallpaper"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/ivanleomk/status/2127318769064378869">Living isometric bonsai wallpaper</a></b><br>
<sub><a href="https://x.com/ivanleomk">@ivanleomk</a> · <code>Three.js</code> <code>Isometric</code> <code>Antigravity</code></sub><br>
<sub>Antigravity 加 Gemini 4 Neon 做的等距盆景壁纸：浇水会实时生长，可用三维剪刀疏云、修枝或截干，并能切换清晨、黄金时刻和夜晚。作者后续回复说明了概念图和浏览器自测流程，但没有贴出原始提示词，也没有公开试玩链接。</sub><br>
<sub><a href="https://x.com/ivanleomk/status/2127318769064378869">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/mwjoffe/status/2123498654770331694"><img src="https://seo-single-frontend-1300249583.cos.ap-hongkong.myqcloud.com/artifacts/6c2ae26f052aebe4186329cb6a392e7d4fcb2eb6c81a91e481b8970cc405ff62/kit/neon-g035.webp" width="100%" alt="Live Seam Carving"></a><br>
<img src="assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/mwjoffe/status/2123498654770331694">Live Seam Carving</a></b><br>
<sub><a href="https://x.com/mwjoffe">@mwjoffe</a> · <code>Image Processing</code> <code>Seam Carving</code></sub><br>
<sub>缩窄照片时，工具会标出视觉影响较小的像素路径并逐条移除，让人看见内容感知缩放的每一步。</sub><br>
<sub><a href="https://x.com/mwjoffe/status/2123498654770331694">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top"></td>
<td width="33%" valign="top"></td>
</tr>
</table>

</details>

<p align="center"><b><a href="catalog/apps-tools-agents.md">查看「交互应用、教学实验与智能体工作流」全部 143 个视觉卡片 →</a></b></p>
<div align="right"><a href="#contents">↑ 返回目录</a></div>

<a id="guides-ecosystem"></a>
## 📚 实战手册、交互工作台与社区生态

<table><tr>
<td width="50%" valign="top">
<b>🧭 核心自用手册与 Prompt 库</b><br><br>
• <a href="https://ecrivaine.github.io/awesome-gemini-4/index.html?lang=zh"><b>🌐 本地 / 网页交互式检索画廊 (index.html)</b></a> — 支持双击直接离线打开或部署 GitHub Pages，提供 1213 案例悬停视频预览、多维交叉筛选、<code>Ctrl+K / ⌘K</code> 实时搜索与一键复制 Prompt。<br>
• <a href="docs/model-guide.md"><b>《Gemini 4 全系模型选型与能力对比指南》</b></a> — Neon / Carbon / Hydrogen / Argon 价格、速度、跑分与场景决策矩阵。<br>
• <a href="docs/prompt-playbook.md"><b>《创意编程 Prompt 实战手册与 7 套填空模板》</b></a> — 单 HTML 游戏、机械拆解、纯 GLSL、体素与确定性 60fps 短片通用模板。<br>
• <a href="prompts/community-prompts.md"><b>《社区精选真实 Prompt 原文库 (227 条作品引用 · 223 份不同正文)》</b></a> — 保留创作者中/英/日原版工程约束指令、来源存证状态与复用解析。<br>
• <a href="docs/ecosystem.md"><b>《Gemini 4 社区生态全景索引》</b></a> — 相关开源仓库、官方博客与评测天梯榜汇总。
</td>
<td width="50%" valign="top">
<b>🌐 社区相关精选仓库致谢</b><br><br>
• <a href="https://github.com/ammaarreshi/argon-games">ammaarreshi/argon-games</a> — 6 款完整可玩 Three.js + GLSL 开源 3D 游戏。<br>
• <a href="https://github.com/cheercheung/awesome-gemini-4-neon-use-cases">cheercheung/awesome-gemini-4-neon-use-cases</a> — Neon 社区用例多语言归档。<br>
• <a href="https://github.com/sandbase-lab/awesome-gemini-4-carbon">sandbase-lab/awesome-gemini-4-carbon</a> — Carbon 视频与公开 Prompt 合集。<br>
• <a href="https://github.com/cheercheung/awesome-gemini-4-carbon-guide-and-use-cases">cheercheung/awesome-gemini-4-carbon-guide-and-use-cases</a> — Carbon 机械与体素社区指南。<br>
• <a href="https://github.com/Evolink-AI/awesome-gemini-4-hydrogen-use-cases">Evolink-AI/awesome-gemini-4-hydrogen-use-cases</a> — Hydrogen 应用与并发工作流。<br>
• <a href="https://github.com/sandbase-lab/awesome-gemini4-argon">sandbase-lab/awesome-gemini4-argon</a> · <a href="https://github.com/yihui-dev/awesome-gemini4-argon-videos">yihui-dev</a> · <a href="https://github.com/mailes/awesome-gemini-4-argon">mailes</a> · <a href="https://github.com/LeaddeOpenLab/awesome-gemini4-video-prompts">LeaddeOpenLab</a>
</td>
</tr></table>

### 🛠️ 本地维护与命令行检索 (`scripts/manage.py`)

```bash
python scripts/manage.py serve              # 在 127.0.0.1 启动公开目录白名单预览服务
python scripts/manage.py stats              # 查看模型、视觉预览构成与分类收录统计表
python scripts/manage.py search "shader"    # 终端快速检索案例（支持 --model / --playable）
python scripts/manage.py validate           # 校验 JSON Schema、分类边界、精确大小写与内部链接
python scripts/manage.py build              # 门禁校验后原子生成双语 README、catalog/ 与网页数据包
python scripts/manage.py build --release    # 上线前门禁检查（校验正式 Pages 试读路径与收款配置）
```

## 🤝 Contributing

欢迎提交 Issue 或 PR 补充优秀作品、在线试玩地址或公开 Prompt！请参阅 [CONTRIBUTING.md](CONTRIBUTING.md)：
- 链接有效且能直接访问在线作品、源码或实机演示视频；
- 注明所使用的模型（`Neon` / `Carbon` / `Hydrogen` / `Argon`）与核心技术亮点。

## 📄 License & Disclaimer

列表索引、文档与配套工具基于 [MIT License](LICENSE) 开源。所收录作品、截图预览、角色设计与演示视频之知识产权均归各自原作者或权利人所有（索引缩略图仅作低分辨率检索指引用途，观看完整内容或确认商业授权请访问对应原帖及仓库）。

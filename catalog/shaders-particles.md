<a id="top"></a>
# ✨ Shader 着色器、粒子与生成艺术 (Shaders, Particles & Generative Art)

> 纯 GLSL 片元着色器、光线步进（Raymarching）黑洞与分形、万级发光粒子变形、流体软体物理与算法生成艺术。 共收录 **57** 个视觉卡片（精选代表作 16 个，扩展归档 41 个）。

[← English Home (README.md)](../README.md) · [🇨🇳 中文主页 (README.zh-CN.md)](../README.zh-CN.md) · [🌐 打开交互式检索画廊](https://ecrivaine.github.io/awesome-gemini-4/index.html) · [🕹️ 在线可玩画廊](playable-demos.md) · [🤖 按模型索引](by-model.md)

## 快速跳转

[⭐ 精选代表作 (16)](#featured) · [Gemini 4 Neon (18)](#model-neon) · [Gemini 4 Carbon (10)](#model-carbon) · [Gemini 4 Hydrogen (6)](#model-hydrogen) · [Gemini 4 Argon (7)](#model-argon)

<a id="featured"></a>
## ⭐ 精选代表作 (Featured Highlights)

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/sonuv_dev/status/2126548176022958516"><img src="https://pbs.twimg.com/media/HYMESf9a8AE2au9.jpg" width="100%" alt="Pure GLSL Fractal Experience"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/sonuv_dev/status/2126548176022958516">Pure GLSL Fractal Experience</a></b><br>
<sub><a href="https://x.com/sonuv_dev">@sonuv_dev</a> · <code>Single HTML</code> <code>Pure GLSL</code> <code>Raymarching</code></sub><br>
<sub>单 HTML + 单个原生 GLSL 片元着色器（Fragment Shader），实时渲染无限分形穿梭、液态鎏金 Mandelbulb 与全息铬合金 Gyroids。</sub><br>
<sub><a href="https://x.com/sonuv_dev/status/2126548176022958516">▶ 原帖视频</a> · <a href="../prompts/community-prompts.md#neon-pure-glsl-fractal-experience">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/srikanthvaluri/status/2126568347878002939"><img src="https://pbs.twimg.com/amplify_video_thumb/2126568009787666432/img/UKXpaoTjsIbZ0an6.jpg" width="100%" alt="18,000 Glowing Particle Morphing Shapes"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/srikanthvaluri/status/2126568347878002939">18,000 Glowing Particle Morphing Shapes</a></b><br>
<sub><a href="https://x.com/srikanthvaluri">@srikanthvaluri</a> · <code>Three.js</code> <code>GPU Particles</code> <code>Morphing</code></sub><br>
<sub>由 Gemini 4 Neon 生成的 18,000 个发光粒子在多种复杂 3D 几何拓扑形状之间丝滑插值变形的实时视觉演示。</sub><br>
<sub><a href="https://x.com/srikanthvaluri/status/2126568347878002939">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/White1637402/status/2115819588382568478"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2115819588382568478.webp" width="100%" alt="Real-Time Kerr Black Hole Raymarching in WebGL2"></a><br>
<img src="../assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/White1637402/status/2115819588382568478">Real-Time Kerr Black Hole Raymarching in WebGL2</a></b><br>
<sub><a href="https://x.com/White1637402">@White1637402</a> · <code>WebGL2</code> <code>GLSL</code> <code>Relativistic Raymarching</code></sub><br>
<sub>使用 WebGL2 实时光线步进（Raymarching）模拟旋转克尔黑洞（Kerr Metric）的非对称光子环、吸积盘相对论多普勒增亮与时空拖拽效应。</sub><br>
<sub><a href="https://x.com/White1637402/status/2115819588382568478">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/essjaykay755/status/2110294802189463868"><img src="https://media.skillry.dev/gemini-4-argon/2110294802189463868/preview.1489da92741a.webp" width="100%" alt="Cinematic Gargantua Black Hole Shader"></a><br>
<img src="../assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/essjaykay755/status/2110294802189463868">Cinematic Gargantua Black Hole Shader</a></b><br>
<sub><a href="https://x.com/essjaykay755">@essjaykay755</a> · <code>Single HTML</code> <code>Three.js</code> <code>GLSL</code></sub><br>
<sub>致敬《星际穿越》卡冈图雅的单文件 Three.js + 自定义 GLSL 黑洞渲染器，支持实时调节吸积盘色温与引力透镜扭曲，附完整 Prompt。</sub><br>
<sub><a href="https://x.com/essjaykay755/status/2110294802189463868">▶ 原帖视频</a> · <a href="../prompts/community-prompts.md#gargantua-black-hole">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/Adidotdev/status/2110079828531794317"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2110079828531794317.webp" width="100%" alt="Jelly-Physics Resin Block Miniature Island"></a><br>
<img src="../assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/Adidotdev/status/2110079828531794317">Jelly-Physics Resin Block Miniature Island</a></b><br>
<sub><a href="https://x.com/Adidotdev">@Adidotdev</a> · <code>React</code> <code>Three.js</code> <code>Custom GLSL</code></sub><br>
<sub>封存在透明环氧树脂方块中的微缩悬崖海滩景观，具备真实折射质感与随鼠标拨动果冻般Q弹晃动的软体水面着色器，附中文 Prompt。</sub><br>
<sub><a href="https://x.com/Adidotdev/status/2110079828531794317">▶ 原帖视频</a> · <a href="../prompts/community-prompts.md#resin-miniature-island">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/dummerspast39/status/2116470583097438519"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2116470583097438519.webp" width="100%" alt="Single-Shader Coca-Cola Bottle"></a><br>
<img src="../assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/dummerspast39/status/2116470583097438519">Single-Shader Coca-Cola Bottle</a></b><br>
<sub><a href="https://x.com/dummerspast39">@dummerspast39</a> · <code>Three.js</code> <code>SDF Shader</code> <code>Refraction</code></sub><br>
<sub>不依赖外部 3D 模型，完全通过 SDF 着色器数学建模渲染经典弧形玻璃可乐瓶身、内部碳酸气泡与冷凝水珠折射。</sub><br>
<sub><a href="https://x.com/dummerspast39/status/2116470583097438519">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/majidmanzarpour/status/2123654802626220217"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/daily/2026-11-22-backfill/posters/case-109-1-06e38f5f5820.jpg" width="100%" alt="Procedural Kaiju Creature in Three.js TSL"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/majidmanzarpour/status/2123654802626220217">Procedural Kaiju Creature in Three.js TSL</a></b><br>
<sub><a href="https://x.com/majidmanzarpour">@majidmanzarpour</a> · <code>Three.js TSL</code> <code>WebGPU</code> <code>Procedural Creature</code></sub><br>
<sub>利用 Three.js Shading Language（TSL）完全程序化生成巨型怪兽（Kaiju）的鳞甲材质、背鳍生物发光与体积雾气。</sub><br>
<sub><a href="https://x.com/majidmanzarpour/status/2123654802626220217">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/shpotes/status/2110222482632286672"><img src="https://media.skillry.dev/gemini-4-argon/2110222482632286672/preview.61c5c8c84f81.webp" width="100%" alt="Translucent Gummy Bears Physics Toy"></a><br>
<img src="../assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/shpotes/status/2110222482632286672">Translucent Gummy Bears Physics Toy</a></b><br>
<sub><a href="https://x.com/shpotes">@shpotes</a> · <code>Single HTML</code> <code>Three.js</code> <code>SSS Material</code></sub><br>
<sub>单文件实现的次表面散射（SSS）半透明彩虹软糖熊桌面玩具，支持抓取挤压形变与果冻弹性碰撞，附 2,100 字详细 Prompt。</sub><br>
<sub><a href="https://x.com/shpotes/status/2110222482632286672">▶ 原帖视频</a> · <a href="../prompts/community-prompts.md#gummy-bears-physics">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/fofrAI/status/2110045963951956250"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2110045963951956250.webp" width="100%" alt="Fourier Epicycles — Mona Lisa Slow Reveal"></a><br>
<img src="../assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/fofrAI/status/2110045963951956250">Fourier Epicycles — Mona Lisa Slow Reveal</a></b><br>
<sub><a href="https://x.com/fofrAI">@fofrAI</a> · <code>Canvas 2D</code> <code>Fourier Transform</code> <code>Math Art</code></sub><br>
<sub>利用数百个旋转傅里叶本轮（Fourier Epicycles）级联一笔绘出《蒙娜丽莎》的数学可视化短片，附通用占位符模板 Prompt。</sub><br>
<sub><a href="https://x.com/fofrAI/status/2110045963951956250">▶ 原帖视频</a> · <a href="../prompts/community-prompts.md#fourier-epicycles-template">📝 原版 Prompt (免费)</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://sam1983aing.github.io/ticket-tear/"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2113098378942828632.webp" width="100%" alt="Tearable Concert Ticket with Holographic Foil"></a><br>
<img src="../assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://sam1983aing.github.io/ticket-tear/">Tearable Concert Ticket with Holographic Foil</a></b><br>
<sub><a href="https://x.com/SammmAing">@SammmAing</a> · <code>Three.js</code> <code>Holographic Shader</code> <code>Cloth Tear</code></sub><br>
<sub>具备随视角变换全息镭射烫金着色器（Holographic Foil Shader）与沿虚线物理撕票手感的高质感交互式演出门票。</sub><br>
<sub><a href="https://sam1983aing.github.io/ticket-tear/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/SammmAing/status/2113098378942828632">▶ 原帖视频</a> · <a href="https://github.com/Sam1983Aing/ticket-tear">📦 源码</a> · <a href="../prompts/community-prompts.md#argon-holographic-tearable-ticket">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/majidmanzarpour/status/2126145225965863286"><img src="https://pbs.twimg.com/amplify_video_thumb/2126145009820811264/img/SMkrlXKafnP6VJgb.jpg" width="100%" alt="Three.js 20 AAA Spell VFX in Pure Code"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/majidmanzarpour/status/2126145225965863286">Three.js 20 AAA Spell VFX in Pure Code</a></b><br>
<sub><a href="https://x.com/majidmanzarpour">@majidmanzarpour</a> · <code>Three.js</code> <code>Custom VFX</code> <code>Particles</code></sub><br>
<sub>用 Gemini 4 Neon 纯代码在 Three.js 里做出 20 种 AAA 级法术视觉特效（法阵能量环、冲击波爆炸、元素粒子流等），作者后续还开源了配套 Three.js 游戏技能包。</sub><br>
<sub><a href="https://x.com/majidmanzarpour/status/2126145225965863286">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://wrong-nebula.github.io/radiant"><img src="https://pbs.twimg.com/media/HYDNKyDbMAAepWa.jpg" width="100%" alt="Radiant-GI: Real-Time 3-Bounce Global Illumination for Three.js"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://wrong-nebula.github.io/radiant">Radiant-GI: Real-Time 3-Bounce Global Illumination for Three.js</a></b><br>
<sub><a href="https://x.com/WrongNebula">@WrongNebula</a> · <code>Three.js</code> <code>Path Tracing</code> <code>Real-Time GI</code></sub><br>
<sub>零预烘焙、实时 3 次弹射（3-bounce GPU patch path tracing）全局光照引擎 Radiant-GI，由 Gemini 4 Neon 驱动实现，附在线实时 Demo 与完整开源仓库。</sub><br>
<sub><a href="https://wrong-nebula.github.io/radiant"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/WrongNebula/status/2125937329248551253">▶ 原帖视频</a> · <a href="https://github.com/wrong-nebula/radiant">📦 源码</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/sonuv_dev/status/2125135912082571730"><img src="https://pbs.twimg.com/amplify_video_thumb/2125135078946922496/img/YkRU53jFkhb02bIK.jpg" width="100%" alt="Interactive Mediterranean Pool with Real-Time Caustics"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/sonuv_dev/status/2125135912082571730">Interactive Mediterranean Pool with Real-Time Caustics</a></b><br>
<sub><a href="https://x.com/sonuv_dev">@sonuv_dev</a> · <code>Single HTML</code> <code>Three.js</code> <code>GLSL Caustics</code></sub><br>
<sub>Gemini 4 Neon 在单个 HTML 文件中用 Three.js + 自定义水体着色器打造的交互式地中海泳池：实时水波折射、池底动态焦散（Caustics）、抛洒花朵漂浮物理与程序化水声。</sub><br>
<sub><a href="https://x.com/sonuv_dev/status/2125135912082571730">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/sonuv_dev/status/2126656628292505653"><img src="../assets/banner.svg" width="100%" alt="EMBER // ASCII interactive portrait"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/sonuv_dev/status/2126656628292505653">EMBER // ASCII interactive portrait</a></b><br>
<sub><a href="https://x.com/sonuv_dev">@sonuv_dev</a> · <code>Canvas 2D</code> <code>ASCII</code> <code>Web Audio</code></sub><br>
<sub>单文件、无依赖的 2D Canvas 互动 ASCII 肖像：六种实时视觉模式、弹簧物理光标、色散冲击波、片假名解码雨和孔版纸质感，并带程序化音效。作者在自己的回复里贴出了完整提示词。</sub><br>
<sub><a href="https://x.com/sonuv_dev/status/2126656628292505653">▶ 原帖视频</a> · <a href="../prompts/community-prompts.md#neon-ember-ascii-interactive-portrait">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/Vexo200/status/2126747785533780311"><img src="../assets/banner.svg" width="100%" alt="20 procedural Three.js game spells"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/Vexo200/status/2126747785533780311">20 procedural Three.js game spells</a></b><br>
<sub><a href="https://x.com/Vexo200">@Vexo200</a> · <code>Three.js</code> <code>GLSL</code> <code>VFX</code></sub><br>
<sub>Gemini 4 Neon 纯代码生成的 20 个 Three.js 法术：黑洞、火墙、锁链笼、冰刺、巨手等，程序化网格加 GLSL，粒子只作点缀。角色来自 Tripo。作者在帖中给出技能提示词，并在回复里指向 threejs-game-skills 仓库。</sub><br>
<sub><a href="https://x.com/Vexo200/status/2126747785533780311">▶ 原帖视频</a> · <a href="https://github.com/majidmanzarpour/threejs-game-skills">🛠️ 共用技能库</a> · <a href="../prompts/community-prompts.md#neon-20-procedural-threejs-game-spells">📝 原版 Prompt (免费)</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/hakimieiqbal/status/2128461103122325979"><img src="../assets/banner.svg" width="100%" alt="600 Procedural Combat VFX"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/hakimieiqbal/status/2128461103122325979">600 Procedural Combat VFX</a></b><br>
<sub><a href="https://x.com/hakimieiqbal">@hakimieiqbal</a> · <code>GLSL</code> <code>Shader</code></sub><br>
<sub>使用 Gemini 4 Neon 以纯代码批量构建的 600 余种实时游戏战斗视觉特效库，涵盖刀光斩击、雷火冰元素魔法、首领范围预警与地面裂隙粒子，配套可逐条慢放重播的交互审片工作台（零预渲染视频）。</sub><br>
<sub><a href="https://x.com/hakimieiqbal/status/2128461103122325979">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top"></td>
<td width="33%" valign="top"></td>
</tr>
</table>

<a id="model-neon"></a>
## Gemini 4 Neon 扩展视觉归档 (18)

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/cfenghub/status/2123162154132242885"><img src="https://assets.motionvideo.xyz/motion/cfenghub-1c1658/poster-ce7605c36a.jpg" width="100%" alt="Nine-Tiered Heavenly Palace Flythrough in Three.js &amp; GLSL"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/cfenghub/status/2123162154132242885">Nine-Tiered Heavenly Palace Flythrough in Three.js &amp; GLSL</a></b><br>
<sub><a href="https://x.com/cfenghub">@cfenghub</a> · <code>Three.js</code> <code>GLSL</code></sub><br>
<sub>基于 Three.js 与自定义 GLSL 单页 HTML 实时渲染的电影级「九重天宫」程序化奇观，零外部资源生成翻涌云海、琼楼玉宇、体积光束与右侧实时时间/光照/云量/运镜控制面板。</sub><br>
<sub><a href="https://x.com/cfenghub/status/2123162154132242885">▶ 原帖视频</a> · <a href="../prompts/community-prompts.md#neon-generate-a-three-js-and-glsl-scene">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/kickingkeys/status/2123162238643044705"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/cheercheung/awesome-gemini-4-neon-use-cases/images/case-14-1-9f61a388e0c1.jpg" width="100%" alt="Create paintings entirely in code"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/kickingkeys/status/2123162238643044705">Create paintings entirely in code</a></b><br>
<sub><a href="https://x.com/kickingkeys">@kickingkeys</a></sub><br>
<sub>完全用代码创建绘画：创作者报告使用早期访问 Neon 编写渲染绘画的代码。</sub><br>
<sub><a href="https://x.com/kickingkeys/status/2123162238643044705">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/sunset_evm/status/2126963104630353955"><img src="../assets/banner.svg" width="100%" alt="WebGL2 Butterfly Mosaic"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/sunset_evm/status/2126963104630353955">WebGL2 Butterfly Mosaic</a></b><br>
<sub><a href="https://x.com/sunset_evm">@sunset_evm</a> · <code>WebGL2</code> <code>WebGL</code></sub><br>
<sub>Gemini 4 Neon 从零写的实时互动画面：WebGL2 立体蝴蝶叠在一块会跟着反应的像素马赛克上。</sub><br>
<sub><a href="https://x.com/sunset_evm/status/2126963104630353955">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/gokayfem/status/2127534703339343910"><img src="../assets/banner.svg" width="100%" alt="Audio-reactive shader reel"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/gokayfem/status/2127534703339343910">Audio-reactive shader reel</a></b><br>
<sub><a href="https://x.com/gokayfem">@gokayfem</a> · <code>Shader</code> <code>Web Audio</code></sub><br>
<sub>Gemini Neon 用数学方程自行写完一段超长音频反应着色器短片，声波直接驱动画面里的光和几何。</sub><br>
<sub><a href="https://x.com/gokayfem/status/2127534703339343910">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/orfeomorello/status/2127387542379172117"><img src="../assets/banner.svg" width="100%" alt="Nine procedural worlds"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/orfeomorello/status/2127387542379172117">Nine procedural worlds</a></b><br>
<sub><a href="https://x.com/orfeomorello">@orfeomorello</a> · <code>WebGL2</code> <code>WebGL</code> <code>GLSL</code></sub><br>
<sub>九个没有任何外部模型和贴图的程序化世界，从霓虹河岸、云上高速到轨道光路，全部由原始 WebGL2 与 GLSL 生成，并配随场景反应的 Web Audio。</sub><br>
<sub><a href="https://x.com/orfeomorello/status/2127387542379172117">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/screenest_ai/status/2126584376364614123"><img src="../assets/banner.svg" width="100%" alt="Flooded Shibuya LiDAR sweep"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/screenest_ai/status/2126584376364614123">Flooded Shibuya LiDAR sweep</a></b><br>
<sub><a href="https://x.com/screenest_ai">@screenest_ai</a> · <code>GLSL</code> <code>Shader</code></sub><br>
<sub>45 秒一镜生成的淹没涩谷：扫描波把 12 万暗点云扫成雨夜实景，含 LiDAR 到 PBR 的统一着色、程序化霓虹与青苔贴图，以及声纳、雨声和可自由飞行的 FPV。</sub><br>
<sub><a href="https://x.com/screenest_ai/status/2126584376364614123">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/AI_Andrew/status/2127058779607093314"><img src="../assets/banner.svg" width="100%" alt="Codevember Day 25 Veil"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/AI_Andrew/status/2127058779607093314">Codevember Day 25 Veil</a></b><br>
<sub><a href="https://x.com/AI_Andrew">@AI_Andrew</a> · <code>Antigravity</code></sub><br>
<sub>粒子与光织成的一层帷幕，用来表现光子同时是波又是粒子，由 Gemini 4 Neon High 在 Antigravity 里写成实时画面。</sub><br>
<sub><a href="https://x.com/AI_Andrew/status/2127058779607093314">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/tetumemo/status/2129569550597537889"><img src="../assets/banner.svg" width="100%" alt="Jet Skateboard Three.js Film"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/tetumemo/status/2129569550597537889">Jet Skateboard Three.js Film</a></b><br>
<sub><a href="https://x.com/tetumemo">@tetumemo</a> · <code>Three.js</code> <code>Shader</code> <code>Web Audio</code></sub><br>
<sub>使用 Antigravity 与 Gemini 4 Neon 在 Three.js 中打造的悬浮喷射滑板 1080p 产品展示短片：包含 360° 环绕运镜、自定义等离子尾焰着色器、LED 流光粒子以及按帧精准对齐的合成喷射音效。</sub><br>
<sub><a href="https://x.com/tetumemo/status/2129569550597537889">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/learnwithcheer/status/2123404424706232429"><img src="https://assets.motionvideo.xyz/motion/learnwithcheer-5c7c4a/poster-e3b29876cb.jpg" width="100%" alt="Holographic trading card loop"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/learnwithcheer/status/2123404424706232429">Holographic trading card loop</a></b><br>
<sub><a href="https://x.com/learnwithcheer">@learnwithcheer</a> · <code>Python</code> <code>OpenCV</code> <code>Physics</code></sub><br>
<sub>基于 Gemini 4 Neon 编写 Python（OpenCV + NumPy + Pillow）脚本将任意静态插画无损转化为宝可梦 SAR/UR 级三维悬浮全息闪卡循环动图，具备彩虹衍射镭射光栅、星尘闪粉与镜面扫光物理质感。</sub><br>
<sub><a href="https://x.com/learnwithcheer/status/2123404424706232429">▶ 原帖视频</a> · <a href="../prompts/community-prompts.md#neon-pokemon-sar-holographic-trading-card-loop">📝 原版 Prompt (免费)</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/IshanJX/status/2123256843313270910"><img src="https://assets.motionvideo.xyz/motion/ishanjx-27086e/poster-92cdb093b8.jpg" width="100%" alt="Kinetic shader showreel in one file"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/IshanJX/status/2123256843313270910">Kinetic shader showreel in one file</a></b><br>
<sub><a href="https://x.com/IshanJX">@IshanJX</a> · <code>HTML</code> <code>WebGL</code> <code>Shader</code></sub><br>
<sub>在单个零依赖 HTML 文件中融合 WebGL 程序化着色器、Canvas 粒子物理、三维镜头穿梭、动态排版与节拍同步合成音效的 15 秒 60fps 视觉秀。</sub><br>
<sub><a href="https://x.com/IshanJX/status/2123256843313270910">▶ 原帖视频</a> · <a href="../prompts/community-prompts.md#neon-15s-60fps-single-file-kinetic-shader-showreel">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/sonuv_dev/status/2126251704807297338"><img src="../assets/banner.svg" width="100%" alt="Interactive magnetic singularity lab in Three.js"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/sonuv_dev/status/2126251704807297338">Interactive magnetic singularity lab in Three.js</a></b><br>
<sub><a href="https://x.com/sonuv_dev">@sonuv_dev</a> · <code>Three.js</code> <code>Shader</code> <code>Physics</code></sub><br>
<sub>赋予完全自由创作命题后，Gemini 4 Neon 在单个 HTML 文件中独立构建出《FERRO-08》交互式磁流体奇点实验室：包含 600 颗环绕液态金属微滴、4 种材质、4 套物理场模式与实时音频驱动着色器。</sub><br>
<sub><a href="https://x.com/sonuv_dev/status/2126251704807297338">▶ 原帖视频</a> · <a href="../prompts/community-prompts.md#neon-ferro-08-magnetic-singularity-lab-threejs">📝 原版 Prompt (免费)</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/OLeisgen/status/2125375321906020482"><img src="../assets/banner.svg" width="100%" alt="Procedural liquid chrome ferrofluid 3D scene"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/OLeisgen/status/2125375321906020482">Procedural liquid chrome ferrofluid 3D scene</a></b><br>
<sub><a href="https://x.com/OLeisgen">@OLeisgen</a> · <code>Shader</code></sub><br>
<sub>完全程序化生成的液态金属铬铁磁流体（Ferrofluid）三维着色器演示，展现随磁场脉冲隆起尖刺阵列的高反射镜面张力变形效果。</sub><br>
<sub><a href="https://x.com/OLeisgen/status/2125375321906020482">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/kv1nsiii/status/2127803222546919736"><img src="../assets/banner.svg" width="100%" alt="3D scene rendered in Google Sheets formulas"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/kv1nsiii/status/2127803222546919736">3D scene rendered in Google Sheets formulas</a></b><br>
<sub><a href="https://x.com/kv1nsiii">@kv1nsiii</a> · <code>GLSL</code> <code>Shader</code></sub><br>
<sub>极具创意的非常规渲染实验：利用 Gemini 4 Neon 仅凭纯 Google Sheets 电子表格公式矩阵计算透视投影与明暗着色，在单元格网格中实时绘制三维场景。</sub><br>
<sub><a href="https://x.com/kv1nsiii/status/2127803222546919736">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/TimJayas/status/2128013806467248214"><img src="../assets/banner.svg" width="100%" alt="Flying elephant generated using pure mathematical equations"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/TimJayas/status/2128013806467248214">Flying elephant generated using pure mathematical equations</a></b><br>
<sub><a href="https://x.com/TimJayas">@TimJayas</a> · <code>GLSL</code> <code>Shader</code></sub><br>
<sub>不借助任何三维建模软件，完全由 Gemini 4 Neon 编写纯参数化数学曲面与三角函数运动方程生成的飞天大象动态视觉作品。</sub><br>
<sub><a href="https://x.com/TimJayas/status/2128013806467248214">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/JackWoth98/status/2128217014451761628"><img src="../assets/banner.svg" width="100%" alt="Water reflections rendered from scratch with CUDA"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/JackWoth98/status/2128217014451761628">Water reflections rendered from scratch with CUDA</a></b><br>
<sub><a href="https://x.com/JackWoth98">@JackWoth98</a> · <code>CUDA</code></sub><br>
<sub>借助 Gemini 4 Neon 不依赖图形引擎直接用原生 CUDA 核函数从零编写的实时水面波浪菲涅尔反射与天空大气散射光线追踪渲染器。</sub><br>
<sub><a href="https://x.com/JackWoth98/status/2128217014451761628">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/samsheffer/status/2125639642330357994"><img src="../assets/banner.svg" width="100%" alt="Real-time WebGL fluid dynamics simulation playground"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/samsheffer/status/2125639642330357994">Real-time WebGL fluid dynamics simulation playground</a></b><br>
<sub><a href="https://x.com/samsheffer">@samsheffer</a> · <code>WebGL</code></sub><br>
<sub>基于 WebGL 纳维-斯托克斯（Navier-Stokes）方程实时求解的绚丽彩色烟雾流体动力学交互实验场，支持多指/鼠标划动注入涡量与粘滞度调节。</sub><br>
<sub><a href="https://x.com/samsheffer/status/2125639642330357994">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/0x0SojalSec/status/2126428306589589650"><img src="../assets/banner.svg" width="100%" alt="A scene built from pure ASCII characters"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/0x0SojalSec/status/2126428306589589650">A scene built from pure ASCII characters</a></b><br>
<sub><a href="https://x.com/0x0SojalSec">@0x0SojalSec</a> · <code>GLSL</code> <code>Shader</code></sub><br>
<sub>完全由高密度动态 ASCII 字符矩阵实时映射明暗梯度与边缘法线构建的复古终端风三维动态视觉场景。</sub><br>
<sub><a href="https://x.com/0x0SojalSec/status/2126428306589589650">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/majidmanzarpour/status/2129300901936746853"><img src="../assets/banner.svg" width="100%" alt="Animated Matrix pixel art scene generated from code"></a><br>
<img src="../assets/badges/neon.svg" height="15" alt="Neon"> <b><a href="https://x.com/majidmanzarpour/status/2129300901936746853">Animated Matrix pixel art scene generated from code</a></b><br>
<sub><a href="https://x.com/majidmanzarpour">@majidmanzarpour</a> · <code>GLSL</code> <code>Shader</code></sub><br>
<sub>使用 Gemini 4 Neon（xHigh）纯代码生成的《黑客帝国》绿色字符雨与像素风特工走廊动态场景，零外部图片素材实现多景深字符闪烁与像素光影。</sub><br>
<sub><a href="https://x.com/majidmanzarpour/status/2129300901936746853">▶ 原帖视频</a></sub>
</td>
</tr>
</table>

<div align="right"><a href="#top">↑ 返回顶部</a></div>

<a id="model-carbon"></a>
## Gemini 4 Carbon 扩展视觉归档 (10)

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/pankajkumar_dev/status/2120203148883366162"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2120203148883366162.webp" width="100%" alt="Cinematic 3D black hole simulation in code"></a><br>
<img src="../assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/pankajkumar_dev/status/2120203148883366162">Cinematic 3D black hole simulation in code</a></b><br>
<sub><a href="https://x.com/pankajkumar_dev">@pankajkumar_dev</a></sub><br>
<sub>纯代码生成的电影级3D黑洞模拟。</sub><br>
<sub><a href="https://x.com/pankajkumar_dev/status/2120203148883366162">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/Boris_web/status/2123666064697708794"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2123666064697708794.webp" width="100%" alt="Black hole geodesic visualization coded by Gemini Carbon"></a><br>
<img src="../assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/Boris_web/status/2123666064697708794">Black hole geodesic visualization coded by Gemini Carbon</a></b><br>
<sub><a href="https://x.com/Boris_web">@Boris_web</a></sub><br>
<sub>由Gemini Carbon编程实现的黑洞测地线可视化。</sub><br>
<sub><a href="https://x.com/Boris_web/status/2123666064697708794">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/ia_met/status/2120228626608050335"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2120228626608050335.webp" width="100%" alt="Custom WebGL2 and ray-traced shaders game"></a><br>
<img src="../assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/ia_met/status/2120228626608050335">Custom WebGL2 and ray-traced shaders game</a></b><br>
<sub><a href="https://x.com/ia_met">@ia_met</a> · <code>WebGL2</code> <code>GLSL</code></sub><br>
<sub>原生WebGL2与光线追踪着色器游戏（Gemini 4 Carbon 生成）。</sub><br>
<sub><a href="https://x.com/ia_met/status/2120228626608050335">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://finiking.github.io/dsh-games/strait-command/"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2120414470308770162.webp" width="100%" alt="A 3D holographic naval battle game"></a><br>
<img src="../assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://finiking.github.io/dsh-games/strait-command/">A 3D holographic naval battle game</a></b><br>
<sub><a href="https://x.com/FiniYang">@FiniYang</a></sub><br>
<sub>3D全息海战棋游戏演示，由 Gemini 4 Carbon 纯代码生成。</sub><br>
<sub><a href="https://finiking.github.io/dsh-games/strait-command/"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/FiniYang/status/2120414470308770162">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/Majin_AppSheet/status/2120245677439783195"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2120245677439783195.webp" width="100%" alt="Canvas art piece refined with generative visuals"></a><br>
<img src="../assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/Majin_AppSheet/status/2120245677439783195">Canvas art piece refined with generative visuals</a></b><br>
<sub><a href="https://x.com/Majin_AppSheet">@Majin_AppSheet</a></sub><br>
<sub>优化后的Canvas互动艺术作品（Gemini 4 Carbon 生成）。</sub><br>
<sub><a href="https://x.com/Majin_AppSheet/status/2120245677439783195">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/sunset_evm/status/2120275728339964015"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2120275728339964015.webp" width="100%" alt="A 5,000-drone light show simulation over water"></a><br>
<img src="../assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/sunset_evm/status/2120275728339964015">A 5,000-drone light show simulation over water</a></b><br>
<sub><a href="https://x.com/sunset_evm">@sunset_evm</a></sub><br>
<sub>水面上空的五千架无人机灯光秀模拟（Gemini 4 Carbon 生成）（原帖附创作者公开提示词）。</sub><br>
<sub><a href="https://x.com/sunset_evm/status/2120275728339964015">▶ 原帖视频</a> · <a href="../prompts/community-prompts.md#carbon-a-5-000-drone-light-show-simulation-over-water">📝 原版 Prompt (免费)</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/Reena_Lin/status/2125265105042686046"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2125265105042686046.webp" width="100%" alt="Gemini singing Scarborough Fair generated with Python code"></a><br>
<img src="../assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/Reena_Lin/status/2125265105042686046">Gemini singing Scarborough Fair generated with Python code</a></b><br>
<sub><a href="https://x.com/Reena_Lin">@Reena_Lin</a></sub><br>
<sub>Gemini 使用纯 Python 代码演绎斯卡伯勒集市。</sub><br>
<sub><a href="https://x.com/Reena_Lin/status/2125265105042686046">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/JohnnyWang8802/status/2125275187268796832"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2125275187268796832.webp" width="100%" alt="Audio reactive generative visual pipeline coded by Gemini"></a><br>
<img src="../assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/JohnnyWang8802/status/2125275187268796832">Audio reactive generative visual pipeline coded by Gemini</a></b><br>
<sub><a href="https://x.com/JohnnyWang8802">@JohnnyWang8802</a> · <code>Web Audio</code></sub><br>
<sub>Gemini 基于音频与画面生成的代码视觉特效。</sub><br>
<sub><a href="https://x.com/JohnnyWang8802/status/2125275187268796832">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/thtbee_/status/2113301369826464147"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini-4-carbon/main/previews/2113301369826464147.webp" width="100%" alt="Two black hole event horizons in Three.js"></a><br>
<img src="../assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/thtbee_/status/2113301369826464147">Two black hole event horizons in Three.js</a></b><br>
<sub><a href="https://x.com/thtbee_">@thtbee_</a> · <code>Three.js</code></sub><br>
<sub>Three.js复刻的两个黑洞视界（Gemini 4 Carbon 生成）。</sub><br>
<sub><a href="https://x.com/thtbee_/status/2113301369826464147">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/KanaWorks_AI/status/2126986788841701500"><img src="../assets/banner.svg" width="100%" alt="Three.js 32-Layer Shell Moss"></a><br>
<img src="../assets/badges/carbon.svg" height="15" alt="Carbon"> <b><a href="https://x.com/KanaWorks_AI/status/2126986788841701500">Three.js 32-Layer Shell Moss</a></b><br>
<sub><a href="https://x.com/KanaWorks_AI">@KanaWorks_AI</a> · <code>Three.js</code></sub><br>
<sub>Carbon 配 Three.js 做苔藓特写：一片叶子都不建模，只把岩石表面逐层外推，叠出 32 层断面壳，毛边因此蓬松。</sub><br>
<sub><a href="https://x.com/KanaWorks_AI/status/2126986788841701500">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top"></td>
<td width="33%" valign="top"></td>
</tr>
</table>

<div align="right"><a href="#top">↑ 返回顶部</a></div>

<a id="model-hydrogen"></a>
## Gemini 4 Hydrogen 扩展视觉归档 (6)

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/kimmonismus/status/2120940815208120652"><img src="../assets/banner.svg" width="100%" alt="Fractal Cathedral 分形教堂"></a><br>
<img src="../assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://x.com/kimmonismus/status/2120940815208120652">Fractal Cathedral 分形教堂</a></b><br>
<sub><a href="https://x.com/kimmonismus">@kimmonismus</a> · <code>WebGL2</code> <code>WebGL</code></sub><br>
<sub>零次追问的首轮结果：WebGL2 光线行进加距离场实时画出的三维分形教堂，预设可切换。</sub><br>
<sub><a href="https://x.com/kimmonismus/status/2120940815208120652">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/kimmonismus/status/2120940872376406518"><img src="../assets/banner.svg" width="100%" alt="Event Horizon 黑洞"></a><br>
<img src="../assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://x.com/kimmonismus/status/2120940872376406518">Event Horizon 黑洞</a></b><br>
<sub><a href="https://x.com/kimmonismus">@kimmonismus</a> · <code>WebGL2</code> <code>WebGL</code> <code>Shader</code></sub><br>
<sub>零次追问生成的黑洞场景：WebGL2 着色器把光线弯向一圈程序化发光盘，镜头预设可以绕着吸积盘看。</sub><br>
<sub><a href="https://x.com/kimmonismus/status/2120940872376406518">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/camperaigg/status/2120979135975809516"><img src="../assets/banner.svg" width="100%" alt="Falling ice crystal simulation in Three.js"></a><br>
<img src="../assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://x.com/camperaigg/status/2120979135975809516">Falling ice crystal simulation in Three.js</a></b><br>
<sub><a href="https://x.com/camperaigg">@camperaigg</a> · <code>Three.js</code></sub><br>
<sub>Gemini 4 Hydrogen（xHigh）耗时 13 分钟、零外部模型与贴图在纯 Three.js 中构建的六角雪花冰晶高空飘落色散折射微距模拟。</sub><br>
<sub><a href="https://x.com/camperaigg/status/2120979135975809516">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/sunset_evm/status/2120970648168042967"><img src="../assets/banner.svg" width="100%" alt="3D reaction diffusion organism in Three.js"></a><br>
<img src="../assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://x.com/sunset_evm/status/2120970648168042967">3D reaction diffusion organism in Three.js</a></b><br>
<sub><a href="https://x.com/sunset_evm">@sunset_evm</a> · <code>Three.js</code> <code>Shader</code> <code>React</code></sub><br>
<sub>使用 Gemini 4 Hydrogen 在 Three.js 中实现的图灵反应-扩散（Reaction-Diffusion）三维有机珊瑚态生物生长变形实时着色器。</sub><br>
<sub><a href="https://x.com/sunset_evm/status/2120970648168042967">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/AI_Andrew/status/2121115630459920809"><img src="../assets/banner.svg" width="100%" alt="Water caustic reflections and orbiting key light in WebGPU"></a><br>
<img src="../assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://x.com/AI_Andrew/status/2121115630459920809">Water caustic reflections and orbiting key light in WebGPU</a></b><br>
<sub><a href="https://x.com/AI_Andrew">@AI_Andrew</a> · <code>WebGPU</code></sub><br>
<sub>基于 Gemini 4 Hydrogen 编写的原生 WebGPU 实时水体波纹焦散投射（Water Caustics）与环绕主光源动态折射光学演示。</sub><br>
<sub><a href="https://x.com/AI_Andrew/status/2121115630459920809">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/AI_Andrew/status/2121298325412745396"><img src="../assets/banner.svg" width="100%" alt="Shimmering peacock feather in WebGPU"></a><br>
<img src="../assets/badges/hydrogen.svg" height="15" alt="Hydrogen"> <b><a href="https://x.com/AI_Andrew/status/2121298325412745396">Shimmering peacock feather in WebGPU</a></b><br>
<sub><a href="https://x.com/AI_Andrew">@AI_Andrew</a> · <code>WebGPU</code> <code>Shader</code></sub><br>
<sub>利用 Gemini 4 Hydrogen 在 WebGPU 中实现的孔雀翎羽微细羽枝薄膜干涉虹彩（Iridescence）着色器，随视角转动呈现翠绿至深蓝的金属光泽流转。</sub><br>
<sub><a href="https://x.com/AI_Andrew/status/2121298325412745396">▶ 原帖视频</a></sub>
</td>
</tr>
</table>

<div align="right"><a href="#top">↑ 返回顶部</a></div>

<a id="model-argon"></a>
## Gemini 4 Argon 扩展视觉归档 (7)

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/abhinavflac/status/2110052226844791094"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2110052226844791094.webp" width="100%" alt="Black hole in Python"></a><br>
<img src="../assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/abhinavflac/status/2110052226844791094">Black hole in Python</a></b><br>
<sub><a href="https://x.com/abhinavflac">@abhinavflac</a> · <code>GLSL</code></sub><br>
<sub>纯Python脚本渲染的黑洞模拟。</sub><br>
<sub><a href="https://x.com/abhinavflac/status/2110052226844791094">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/thebuggeddev/status/2110043093466743194"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2110043093466743194.webp" width="100%" alt="Fluffy Pumpkin with Real-Time Fur Physics"></a><br>
<img src="../assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/thebuggeddev/status/2110043093466743194">Fluffy Pumpkin with Real-Time Fur Physics</a></b><br>
<sub><a href="https://x.com/thebuggeddev">@thebuggeddev</a> · <code>Three.js</code> <code>GLSL</code> <code>Blender</code></sub><br>
<sub>实时毛发物理效果3D南瓜玩偶。</sub><br>
<sub><a href="https://x.com/thebuggeddev/status/2110043093466743194">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/fofrAI/status/2110043023954284889"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2110043023954284889.webp" width="100%" alt="Fourier Epicycles — Cycling Pelican"></a><br>
<img src="../assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/fofrAI/status/2110043023954284889">Fourier Epicycles — Cycling Pelican</a></b><br>
<sub><a href="https://x.com/fofrAI">@fofrAI</a> · <code>Web Audio</code></sub><br>
<sub>使用傅里叶本轮画出的骑车鹈鹕。</sub><br>
<sub><a href="https://x.com/fofrAI/status/2110043023954284889">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/jerrod_lew/status/2110039176662122771"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2110039176662122771.webp" width="100%" alt="Post Delivery Game with 2D Shaders"></a><br>
<img src="../assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/jerrod_lew/status/2110039176662122771">Post Delivery Game with 2D Shaders</a></b><br>
<sub><a href="https://x.com/jerrod_lew">@jerrod_lew</a> · <code>GLSL</code></sub><br>
<sub>带Shader效果的小镇邮递员2D游戏。</sub><br>
<sub><a href="https://x.com/jerrod_lew/status/2110039176662122771">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://claude.ai/artifact/9znB6dfumu3bWHPWiwwNx2"><img src="https://raw.githubusercontent.com/sandbase-lab/awesome-gemini4-argon/main/previews/2110037855452180633.webp" width="100%" alt="534 Code Paintings"></a><br>
<img src="../assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://claude.ai/artifact/9znB6dfumu3bWHPWiwwNx2">534 Code Paintings</a></b><br>
<sub><a href="https://x.com/kickingkeys">@kickingkeys</a></sub><br>
<sub>纯代码生成的画作展示（Gemini 4 Argon 社区创作案例）。</sub><br>
<sub><a href="https://claude.ai/artifact/9znB6dfumu3bWHPWiwwNx2"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/kickingkeys/status/2110037855452180633">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top">
<a href="https://aistudio.google.com/social_preview/apps/bundled/gpu-fur-simulation"><img src="../assets/banner.svg" width="100%" alt="3D GPU Fur Simulation"></a><br>
<img src="../assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://aistudio.google.com/social_preview/apps/bundled/gpu-fur-simulation">3D GPU Fur Simulation</a></b><br>
<sub><a href="https://x.com/GoogleAIStudio">@GoogleAIStudio</a> · <code>GLSL</code> <code>Shader</code></sub><br>
<sub>GPU 上实时长出来的三维毛发，纤维随视角和光照成片摆动。</sub><br>
<sub><a href="https://aistudio.google.com/social_preview/apps/bundled/gpu-fur-simulation"><b>🕹️ 立即试玩</b></a> · <a href="https://x.com/GoogleAIStudio/status/2110461526628851943">▶ 原帖视频</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/Kisalay_/status/2121143526528295109"><img src="../assets/banner.svg" width="100%" alt="Beating Heart Visualizer"></a><br>
<img src="../assets/badges/argon.svg" height="15" alt="Argon"> <b><a href="https://x.com/Kisalay_/status/2121143526528295109">Beating Heart Visualizer</a></b><br>
<sub><a href="https://x.com/Kisalay_">@Kisalay_</a> · <code>GLSL</code> <code>Shader</code></sub><br>
<sub>零外部模型的跳动心脏：次表面散射腔室、冠状血管、X 光血流粒子，再配上实时心电图和合成心音。</sub><br>
<sub><a href="https://x.com/Kisalay_/status/2121143526528295109">▶ 原帖视频</a></sub>
</td>
<td width="33%" valign="top"></td>
<td width="33%" valign="top"></td>
</tr>
</table>

<div align="right"><a href="#top">↑ 返回顶部</a></div>

# 📜 Gemini 4 社区精选真实 Prompt 原文库 (Community Verbatim Prompts)

> 收录自社区创作者在 X / GitHub / AI Studio 公开分享的 **227 条作品公开 Prompt 引用（223 份不同正文）**（涵盖中文、英文、日文原版指令），保留原始约束细节并附中文复用解析。通用填空模板与写法技巧请参阅 [《创意编程 Prompt 实战手册》](../docs/prompt-playbook.md)。

[← English Home (README.md)](../README.md) · [🇨🇳 中文主页 (README.zh-CN.md)](../README.zh-CN.md) · [🧭 模型选型指南](../docs/model-guide.md) · [🛠️ Prompt 实战手册](../docs/prompt-playbook.md)

## 目录

- [🎮 游戏与物理交互沙盒 (Games & Physics Sandboxes)](#sec-games) (20)
- [⚙️ 机械爆炸图与精密结构 (Mechanical & Cutaway Viewers)](#sec-mechanical) (7)
- [🌍 3D 场景与数字孪生世界 (3D Worlds & Digital Twins)](#sec-3d) (105)
- [🧱 体素沙盒与 Blender 程序化建模 (Voxels & Blender Scripting)](#sec-voxels) (6)
- [✨ 着色器、材质与数学可视化 (Shaders & Mathematical Art)](#sec-shaders) (13)
- [🎬 代码短片与多肢体动画管线 (Code Films & Complex Animation)](#sec-film) (4)
- [✒️ SVG 矢量动画与动态图形 (SVG & Motion Showreels)](#sec-svg) (43)
- [🧰 模拟器、工具应用与知识空间 (Simulators & Interactive Apps)](#sec-apps) (29)

<a id="sec-games"></a>
## 🎮 游戏与物理交互沙盒 (Games & Physics Sandboxes)

<a id="gummy-bears-physics"></a>
### 次表面散射软糖熊物理沙盒（单 HTML 交互玩具）
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@shpotes](https://x.com/shpotes/status/2110222482632286672) · [🔗 原帖与演示视频](https://x.com/shpotes/status/2110222482632286672)
- **💡 复用看点**：对材质质感（半透明果冻次表面散射 SSS）、软体弹性形变与鼠标拖拽抛掷交互进行了极具画面感的约束。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110222482632286672）

```text
Build "Gummy Bears" - a single self-contained HTML file (three.js from a CDN is the only dependency): a handful of translucent gummy bears on a white table that you can grab, stretch, squash, throw and pour.
The bears
- Classic gummy bear silhouette: round head with two ears, short snout, plump body, stubby arms and legs, tiny molded eyes and nose
- Every part melts smoothly into the next - build the body as an implicit surface (metaballs / marching cubes), not separate spheres
- Material: real gummy candy. Translucent with transmission and refraction, colored light absorption that gets deeper in thick parts, glossy clearcoat with sharp highlights
- Colors: cherry red, orange, lemon yellow, apple green, clear pineapple
- Soft colored shadow under each bear, tinted by the bear's own color
Physics (this is the whole point - it must feel like jelly, not plastic)
- Each bear is a soft body: mass points for head, ears, snout, body, belly, hands and feet, held together by volume-preserving shape matching
- Limbs and neck are rendered as stretchy strands between points, getting thinner as they stretch
- Grab any part and pull: it stretches like rubber, the rest of the bear leans after it, on release it snaps back with a damped wobble
- Pull the head up: the neck stretches, the body follows, on release the bear squashes and hops
- Press down on the head: the bear pancakes, bulges sideways, then launches itself back up
- Throw a bear: it flies, squashes on landing, bounces and pushes other bears out of the way
- Bears collide with each other and never pass through one another
- Idle bears do small random hops with squash and stretch
- "Pour more bears" drops a handful from above into a wobbling, jiggling pile
UI
- Editorial product-page style on a white background. Large italic serif title "Gummy / Bears.", a short subtitle, a minimal card on the right with flavor swatches, a wobble slider, live "Stretch" and "Bounces" readouts and a "Pour more bears" button
- A subtle circular cursor that grows while grabbing
- ACES tone mapping, environment reflections, soft key and back light. Smooth 60fps
```

---

<a id="mario-kart-threejs"></a>
### Three.js 马里奥赛车风格 3D 竞速游戏（3 赛道 + AI 对手 + 道具赛）
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@JeudryPena28376](https://x.com/JeudryPena28376/status/2110203629907087826) · [🔗 原帖与演示视频](https://x.com/JeudryPena28376/status/2110203629907087826)
- **💡 复用看点**：用简洁句式锁定核心玩法闭环：赛道数量、AI 寻路对手、漂移加速机制、道具拾取与完赛排名系统。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110203629907087826）

```text
Build a complete mario kart 8 style clone using threejs, with 3 detailed tracks, racers similar to mario kart players, smart bots, working items, all with sound efects and beautiful, include a menu to select racers and track, take ur time polishing it.
```

---

<a id="destructive-3d-chess"></a>
### 带物理碎裂爆破特效的 3D 国际象棋
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@MTEntro](https://x.com/MTEntro/status/2110058031342067817) · [🔗 原帖与演示视频](https://x.com/MTEntro/status/2110058031342067817)
- **💡 复用看点**：在传统规则棋类上叠加视觉爽点（吃子瞬间触发爆炸、坍塌、碎片飞溅物理效果与慢动作镜头）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110058031342067817）

```text
Make me a 3D chess game in localhost where when I capture a piece, there's a destruction mechanic that explodes, collapses, blows up, crumbles and does other things since chess is war.
ok now use human models for the pieces and make them as realistic as possible, like, when one dies, I want saving private ryan type PTSD inducing death.
change the board to look like storming the beaches of normandy
when a piece dies, it shouldn't be sudden and shocking but should be slow, agonizing... deliberate... dramatic.
```

---

<a id="one-minute-3d-boss-shooter"></a>
### 单 HTML 一分钟完整流程 3D 太空射击游戏（含跃迁开场与最终 Boss）
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@npaka123](https://x.com/npaka123/status/2110119580207337739) · [🔗 原帖与演示视频](https://x.com/npaka123/status/2110119580207337739)
- **💡 复用看点**：规定 1 分钟内的完整戏剧节奏（曲速跃迁开场 → 杂兵编队 → 中型精英怪 → 巨型最终 Boss），防止生成无目标的空洞场景。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110119580207337739）

```text
HTML・CSS・JavaScriptを1つのHTMLファイルにまとめ、ブラウザだけで動作する完成度の高い3DシューティングゲームのHTMLを作成して。
ワープ演出から始まり、ザコ敵、中ボス、ラスボスと連続して戦う。派手なエフェクト、高速スクロール、迫力あるカメラワークを取り入れ、ハイクオリティなゲームに仕上げて。順調に進めば約1分でクリアできる構成にして。
```

---


<a id="neon-gaussian-splatting-platformer"></a>
### Gaussian Splatting Bakery Platformer
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@GlitterPixely](https://x.com/GlitterPixely/status/2123235794747891968) · [🔗 原帖与评论区串推](https://x.com/GlitterPixely/status/2123235794747891968)
- **💡 复用看点**：以首席图形程序员视角定义 C++20 + WebGPU 3D 高斯泼溅（3DGS）混合渲染管线，明确核心美学、软阴影与迷你游戏物理交互分层（作者在评论区公开的首轮架构 Prompt）。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2123235794747891968）

```text
Act as a Principal Graphics Programmer and Indie Game Technical Director. Help me architect and build a lightweight, custom C++20 + WebGPU engine from scratch for a whimsical, super-cute mini-game showcase.

### Core Visual Aesthetic
- **Hybrid Tech:** Real-time 3D Gaussian Splatting (3DGS) stylized to look like crisp, hand-crafted **pixel art**.
- **Color & Mood:** Soft pastel palette (buttercream, matcha mint, peach, baby lavender, sky blue), cozy lighting, rounded silhouettes, and storybook diorama vibes.
- **Anti-Shimmer Pixel Pipeline (WGSL):**
  1. Render the 3D Gaussian Splats to a low-resolution offscreen `WGPUTexture` (e.g., 320x180 or 480x270) alongside a depth attachment.
  2. Run a fullscreen-triangle WGSL post-processing pass with **pastel palette quantization**, subtle **4x4 Bayer ordered dithering**, and **depth-based soft colored outlines** (warm brown or plum instead of harsh black).
  3. Blit to the swapchain surface using a strict `nearest` `WGPUSampler` with integer scaling.
  4. Use an **orthographic or low-FOV diorama camera** with texel/pixel-grid snapping to prevent pixel crawling during camera movement.

### Technical Scope & Architecture (C++20 + WebGPU)
- **Language & Build:** Modern C++20 with CMake. Use **Dawn** or **wgpu-native** (recommend the cleanest setup for C++20) paired with **GLFW** (or SDL3) and **GLM**, structured cleanly so we can optionally compile to **Emscripten (WASM + browser WebGPU)** later to share the mini-game showcase online.
- **3DGS WebGPU Pipeline:**
  - Load `.ply` Gaussian Splat files, plus include a **procedural test splat generator** (e.g., a bouncy pastel cloud or squishy bunny made of ~500–2,000 splats) so we can test immediately without external assets.
  - Use **WGSL compute shaders** and storage buffers for view-frustum culling, 2D covariance/screen-space projection, and GPU depth sorting (bitonic or radix sort), feeding into instanced quad rendering (or `drawIndirect`).
- **Whimsical Game Feel:** Include a minimal scene-graph or lightweight ECS with spring-damper physics (squash-and-stretch), floating particle splats, and simple input handling for a playable mini-game loop.

### Mini-Game Concept
A cozy mini-game where you hop across floating pastel bakery islands collecting tiny star-shaped splats.

### How I Want to Work
1. Start with a concise WebGPU architectural blueprint, dependency recommendation (Dawn vs. wgpu-native), and folder structure.
2. Outline a 4-milestone roadmap, starting with **Milestone 1: A single procedurally generated pastel Gaussian Splat rendered through the WGSL pixel-art post-process pipeline**.
3. Provide the complete, compiling CMake + C++20 + WGSL boilerplate for Milestone 1 first, avoiding unnecessary engine abstractions.
```

---


<a id="argon-imminence-game"></a>
### Imminence — Atmospheric Sci-Fi Game
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@emollick](https://x.com/emollick/status/2110179213487534366) · [🔗 原帖与评论区串推](https://x.com/emollick/status/2110179213487534366) · [🕹️ 在线试玩](https://perigee-sycamore-court-2608.netlify.app/)
- **💡 复用看点**：Ethan Mollick 经典的极简氛围驱动型开放式 Prompt：不限制具体机制，仅通过「不恐怖、不悲伤但不可避免的宏大降临感」激发模型自主设计叙事交互。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110179213487534366）

```text
A game about Imminence. Something very big, very strange is happening. A suburb & the arrival of a vast & unknowable presence. Not horror, invoke the feeling of the end of all things coming, inevitably, but also not sad or scary
```

---


<a id="carbon-super-mario-style-platformer"></a>
### Super Mario-style platformer
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@LuminaBench](https://x.com/LuminaBench/status/2112848294581813473) · [🔗 原帖与评论区串推](https://x.com/LuminaBench/status/2112848294581813473) · [🕹️ 在线试玩](https://lumina-bench.vercel.app/mario-platformer) · [📦 开源源码](https://github.com/LuminaBench/super-mario-style-platformer)
- **💡 复用看点**：Gemini 4 Carbon 社区案例：Super Mario-style platformer。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2112848294581813473）

```text
Build a small Super Mario-style side-scrolling platformer in one HTML file. Run and jump, coins, pipes, a flagpole, brick blocks, and a simple enemy. Keyboard controls. No external libraries.
```

---


<a id="carbon-playable-3d-car-racing-game-in-gemini"></a>
### Playable 3D car racing game in Gemini
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@ashawv5i](https://x.com/ashawv5i/status/2116800047195025596) · [🔗 原帖与评论区串推](https://x.com/ashawv5i/status/2116800047195025596) · [🕹️ 在线试玩](https://aistudio.google.com/app/prompts?state=%7B%22ids%22:%5B%221f8c0e6a-7b21-4c3d-9a55-ashaw-racing%22%5D%7D)
- **💡 复用看点**：Gemini 4 Carbon构建的3D赛车游戏。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2116800047195025596）

```text
Build a playable 3D car racing game that runs entirely in the browser, one HTML file, Three.js from a CDN is allowed and nothing else.

Track: a closed coastal circuit, three laps, with a tunnel, a hairpin over a cliff, and a raised S-curve. Asphalt has a racing line. Guardrails, hay bales, a start banner, a lap counter and a timer.

Car: low-poly wedge sports car, third-person chase camera that lags slightly. Arrow keys or WASD to drive, space for handbrake. The car slides, has engine pitch tied to speed via Web Audio, and kicks up two tire-smoke sprites in the hairpin.

Reset key R. Show "YOU WIN" after three laps with the total time. It must be playable the moment the page loads, no build step, no assets to download other than the Three.js CDN script.
```

---


<a id="carbon-a-flappy-bird-style-platformer-game"></a>
### A Flappy Bird style platformer game
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@SimonasLTU1](https://x.com/SimonasLTU1/status/2120186826451288182) · [🔗 原帖与评论区串推](https://x.com/SimonasLTU1/status/2120186826451288182) · [🕹️ 在线试玩](https://simonasltu1.netlify.app/flappy-platformer/)
- **💡 复用看点**：类似Flappy Bird的平台跳跃风格游戏（Gemini 4 Carbon 生成）（原帖附创作者公开提示词）。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2120186826451288182）

```text
Make a Flappy Bird-style game that is also a platformer, as one HTML file with one <canvas>. No libraries, no image files.

The bird flaps with click or space, and gravity always pulls down. Between the pipes there are now solid brick platforms the bird can land on. Landing kills the upward velocity and lets the bird run right with the D key and left with A. A jump off a platform is a normal flap. Pipes and platforms scroll left. Touching a pipe or falling off the bottom restarts the run and keeps the high score in localStorage. Draw everything with flat colors: a round bird with a triangle beak, green pipes, brown bricks, a parallax city in two layers. Show the score top-left and "best" under it. 60fps, starts on the first input.
```

---


<a id="carbon-open-world-3d-pelican-riding-gbike-game"></a>
### Open-world 3D pelican riding GBike game
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@choblin29](https://x.com/choblin29/status/2120190606333059167) · [🔗 原帖与评论区串推](https://x.com/choblin29/status/2120190606333059167) · [🕹️ 在线试玩](https://choblin29.github.io/gbike/) · [📦 开源源码](https://github.com/choblin29/gbike)
- **💡 复用看点**：鹈鹕骑GBike探索谷歌园区的3D开放世界游戏（Gemini 4 Carbon 生成）。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2120190606333059167）

```text
Create a small open-world 3D game in one HTML file. Three.js from a CDN is allowed.

The player rides a bicycle whose frame is a pelican. The pelican's beak points forward as the handlebars, the wings are the wheels' fenders, and the webbed feet pedal. WASD drives, mouse orbits the camera, shift sprints. The world is a low-poly archipelago: four islands, wooden bridges between them, one volcano island with a ring road, bobbing buoys, and a lighthouse that turns. Day-night cycle over four real minutes. Seagulls circle. If the pelican rides into the water it floats and paddles slowly back to shore. Collect 12 fish that hover above the road; the counter is the only HUD. No build step. Must run by opening the file.
```

---


<a id="argon-weasel-game"></a>
### Weasel game
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@kerstov](https://x.com/kerstov/status/2110118088482095364) · [🔗 原帖与评论区串推](https://x.com/kerstov/status/2110118088482095364) · [🕹️ 在线试玩](https://yellow-hill-0a2889b03.7.azurestaticapps.net/?experiment=argon#experiment)
- **💡 复用看点**：主帖实机视频与实验页为 3D 村庄黄鼠狼追逐游戏；下方为串推回帖采集到的俯视花园收蛋提示词（与 3D 成品的版本对应关系待一手核实）。
- **📌 来源存证**：来源版本待核（主帖为 3D 村庄追逐并与实验页关联，回帖采集俯视收蛋词版本对应关系待一手核实）

```text
A small browser game: a weasel sneaks through a moonlit garden collecting eggs while avoiding a farmer's flashlight. Top-down, one HTML file, arrow keys to move, increasing difficulty.
```

---

<a id="argon-terraria-inspired-flutter-game"></a>
### Terraria-inspired Flutter game
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@jaichangpark](https://x.com/jaichangpark/status/2110362020935860334) · [🔗 原帖与评论区串推](https://x.com/jaichangpark/status/2110362020935860334)
- **💡 复用看点**：通过单句指令指定 `flutter_scene` 包在 Flutter 中构建《泰拉瑞亚》灵感 3D 沙盒应用演示。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110362020935860334）

```text
Build a 3D version of Terraria as a Flutter app using flutter_scene package
```

---

<a id="argon-chibi-game-trailer"></a>
### Chibi game trailer
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@IHayato](https://x.com/IHayato/status/2110138436200088013) · [🔗 原帖与评论区串推](https://x.com/IHayato/status/2110138436200088013) · [🕹️ 在线试玩](https://chibi-trailer.vercel.app)
- **💡 复用看点**：10秒游戏宣传SVG动画测试对比。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110138436200088013）

```text
ゲームの10秒PV作って
```

---

<a id="argon-physics-claw-machine"></a>
### Physics Claw Machine
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@miyayu_jp](https://x.com/miyayu_jp/status/2110516245502284192) · [🔗 原帖与评论区串推](https://x.com/miyayu_jp/status/2110516245502284192)
- **💡 复用看点**：一句提示词做出的浏览器三维抓娃娃机，爪子、奖品和碰撞都走真实物理。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2110516245502284192）

```text
Webで遊べる3Dのクレーンゲームを作って。実際に物理演算があるやつで。
```

---


<a id="argon-cyber-mow-down"></a>
### Cyber Mow-down
- **适用/验证模型**：`Gemini 4 Argon / Gemini 4 Hydrogen` · **作者**：[@Mulight](https://x.com/Mulight/status/2122587517442498833) · [🔗 原帖与评论区串推](https://x.com/Mulight/status/2122587517442498833)
- **💡 复用看点**：单文件 Canvas 赛博割草：紫光球喷冰蓝激光扫像素方块，碎裂带粒子、震屏和越来越响的合成器连击，三分钟一局还能三选一升级。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2122587517442498833）

```text
用单文件HTML加Canvas写一个三分钟一局的赛博解压割草小游戏，玩家控制紫色光球在深黑夜空自动发射冰蓝激光清扫不断涌来的像素方块，每次击碎都有粒子爆炸特效、屏幕微震和渐强合成器音效，包含升级三选一弹框和三分钟倒计时结算面板，代码写完整不要省略任何函数，保证打开浏览器直接能玩
```

---

<a id="carbon-simulated-gta-6-highway-driving-gameplay"></a>
### Simulated GTA 6 highway driving gameplay
- **适用/验证模型**：`Gemini 4 Carbon` · **发帖人**：[@p0lybender](https://x.com/p0lybender/status/2121314170557612245) · [🔗 原帖与评论区串推](https://x.com/p0lybender/status/2121314170557612245)
- **💡 复用看点**：Gemini 4 Carbon 基于单行提示词 `make GTA 6 gameplay.` 生成的开放公路驾驶演示，原词已免费公开。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2121314170557612245）

```text
make GTA 6 gameplay.
```

---

<a id="carbon-playable-counter-strike-style-shooter-game"></a>
### Playable Counter-Strike style shooter game
- **适用/验证模型**：`Gemini 4 Carbon` · **发帖人**：[@VaibhavSisinty](https://x.com/VaibhavSisinty/status/2123144283197002116)（演示/原作：Logan（由 @VaibhavSisinty 转述，原始独立帖待核）） · [🔗 原帖与评论区串推](https://x.com/VaibhavSisinty/status/2123144283197002116)
- **💡 复用看点**：Gemini 4 Carbon 单行指令生成的反恐精英风可玩第一人称射击演示（发帖人 @VaibhavSisinty 转述演示者 Logan 输入，归属待核，原词已免费公开）。
- **🏷️ 条目类型**：转述生成指令（归属待核）
- **📌 来源存证**：转述公开指令 · 创作者归属待核（发帖人 @VaibhavSisinty 转述现场演示者 Logan 输入，原始独立帖待核）

```text
Make me a CS clone.
```

---

<a id="comp-neon-tokyo-drone-collect"></a>
### Neon Tokyo Drone Collect
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@muku_sns](https://x.com/muku_sns/status/2120698395912466728) · [🔗 原帖与评论区串推](https://x.com/muku_sns/status/2120698395912466728)
- **💡 复用看点**：一行提示让 Carbon 做夜东京无人机游戏：60 秒内收集霓虹硬币，它还自行加上东京塔、雷达、连击和段位，成稿 2753 行。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2120698395912466728）

```text
夜の東京をドローンで飛んで、60秒でネオンコインを集める
```

---

<a id="carbon-one-shot-3d-pinball"></a>
### One-Shot 3D Pinball
- **适用/验证模型**：`Gemini 4 Carbon / Gemini 4 Hydrogen` · **发帖人**：[@selcamx](https://x.com/selcamx/status/2127562400023146821) · [🔗 原帖与评论区串推](https://x.com/selcamx/status/2127562400023146821)
- **💡 复用看点**：同一条 Three.js 单次提示让 Carbon 和 Hydrogen 做带自动挡板的 3D 弹球：Carbon 搭出完整 multiball 机台，并在第 75 帧打出 5 倍连击。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2127562400023146821）

```text
working 3d pinball with auto-flippers
```

---

<a id="neon-single-file-8x8-isometric-city-builder"></a>
### Single-file isometric city builder
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@witcheer](https://x.com/witcheer/status/2131418742315737583) · [🔗 原帖与评论区串推](https://x.com/witcheer/status/2131418742315737583)
- **💡 复用看点**：使用 Gemini 4 Neon 单条提示词直出的零外部文件、纯内联 SVG 图标单页等距视角（8×8 网格）微缩城市建造器：初始自带行驶小车与城镇街道，支持放置高塔、房屋、公园、水域与道路，并具备点亮车灯窗光的昼夜开关与晴/雨/雪三态天气循环。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：Grok X 实时检索存证 newly_discovered_dec12_x.json（status/2131418742315737583）

```text
build an interactive tiny isometric city builder as a single HTML artifact in your reply (no files, inline SVG icons only, no emojis): an 8x8 isometric grid pre-populated with a starter town (buildings, trees, roads, and tiny animated cars driving along them), a toolbar to place Tower, House, Park, Water, or Road on any tile, a Day/Night toggle that lights up windows and headlights, and a Weather button cycling Clear, Rain, and Snow.
```

---

<a id="sec-mechanical"></a>
## ⚙️ 机械爆炸图与精密结构 (Mechanical & Cutaway Viewers)

<a id="exploded-mechanical-watch"></a>
### 可拆解自动上链机械腕表（单 HTML 完整中文工程级 Prompt）
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@lemomo_ai](https://x.com/lemomo_ai/status/2110187446906613901) · [🔗 原帖与演示视频](https://x.com/lemomo_ai/status/2110187446906613901)
- **💡 复用看点**：定义了零构建单文件约束、分层机械结构（摆轮/擒纵/齿轮系/自动陀）、真实转速比与交互爆炸滑块，可直接复用于任何精密机械解构项目。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110187446906613901）

```text
你是顶尖的创意技术专家，精通 Three.js、实时渲染和机械钟表结构。请做一个单文件网页 index.html：一只可交互、可拆解的自动上链机械腕表 3D 模型。
【硬性约束】
- 只输出一个完整的 index.html，双击就能在 Chrome 里运行，不需要构建工具或本地服务器。
- 用 importmap 引入 Three.js
- 不加载任何外部模型、贴图或字体，所有几何体和纹理都用代码程序化生成。
- 输出完整代码，不要省略，不要写"此处略"。
【模型】
- 至少 30 个独立部件，包括：表壳、表耳、表冠、蓝宝石表镜、表盘（刻度和自拟品牌名用 Canvas 绘制）、时针、分针、秒针、发条盒、中心轮、三轮、四轮、擒纵轮、擒纵叉、摆轮与游丝、自动陀、夹板、螺丝、红宝石轴承。
- 齿轮要有真实齿形，啮合位置正确。先算好各齿轮的齿数和传动比，保证秒针 60 秒一圈、分针 60 分钟一圈、时针 12 小时一圈。
- 尺寸比例参照真实的 40mm 表径手表。
【材质与灯光】
- 使用 PBR 材质：拉丝和抛光不锈钢、镀金夹板、烤蓝螺丝、半透明红宝石，以及带透射和折射效果的蓝宝石玻璃（MeshPhysicalMaterial）。
- 用 RoomEnvironment 生成环境反射，开启 ACES 色调映射、柔和阴影和轻微的 bloom。
【动画】
- 指针显示本地的真实当前时间。
- 机芯要真实运转：摆轮往复摆动，擒纵叉和擒纵轮按节拍配合，各齿轮按自己的传动比转动。
【交互】
- 鼠标和触控都能旋转、缩放、平移，带阻尼。
- 鼠标悬停在部件上时描边高亮，并显示部件名。
- 点击部件时，相机平滑聚焦到它，同时弹出信息卡，写明名称、作用、齿数和转速。
- 控制面板包含：
- 爆炸视图滑块（0–100%，沿轴向分层平滑拆开）
- 剖切平面滑块
- 时间倍速（1x–3600x）
- 表盘显示/隐藏
- 一键复位视角
【界面与性能】
- 中文界面，深色玻璃拟态风格，带加载动画，适配手机屏幕。
- 桌面端稳定 60fps：重复的部件用 InstancedMesh，devicePixelRatio 上限设为 2。
- 控制台不能有报错。
【工作方式】
1. 先写设计方案：部件清单、场景层级、齿轮齿数和传动比的计算过程。
2. 再写完整代码。
3. 最后对照上面每一条要求逐项自查，没做到的先改好，再输出最终版本。
```

---


<a id="carbon-a-3d-scene-with-custom-cuda-engine"></a>
### A 3D scene with custom CUDA engine
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@fofrAI](https://x.com/fofrAI/status/2120188535152222407) · [🔗 原帖与评论区串推](https://x.com/fofrAI/status/2120188535152222407) · [🕹️ 在线试玩](https://3d-scene-cuda.vercel.app) · [📦 开源源码](https://github.com/fofrAI/3d-scene-cuda)
- **💡 复用看点**：自定义 CUDA 引擎制作的 3D 场景（Gemini 4 Carbon 生成）。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2120188535152222407）

```text
Create a 3D scene with a custom CUDA engine. The scene should feature a glowing neon grid floor, floating geometric shapes, and dynamic lighting. Use WebGL for rendering and ensure the scene is interactive.
```

---


<a id="carbon-humanoid-robot-3d-simulation-in-three-js"></a>
### Humanoid robot 3D simulation in Three.js
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@masahirochaen](https://x.com/masahirochaen/status/2120457237013668210) · [🔗 原帖与评论区串推](https://x.com/masahirochaen/status/2120457237013668210)
- **💡 复用看点**：Three.js人形机器人3D仿真模拟（Gemini 4 Carbon 生成）。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2120457237013668210）

```text
超絶リアルな人型ロボットの3Dシミュレーションを作って
```

---


<a id="carbon-video-reverse-engineering-and-prompt-replication"></a>
### Video reverse engineering and prompt replication
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@leaf_sanren](https://x.com/leaf_sanren/status/2123687539642933402) · [🔗 原帖与评论区串推](https://x.com/leaf_sanren/status/2123687539642933402)
- **💡 复用看点**：视频逆向工程与提示词重构流程（Gemini 4 Carbon 生成）（原帖附创作者公开提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2123687539642933402）

```text
1. 前半段（cat_p1，输入 0 ~ 8.08s）原提示词：

Replicate the EXACT 8-second multi-shot camera cuts, framing, speed, lighting, highway overpass environment, and red armored cyber-biker pursuit (matching Image 2) from the reference video 1-to-1, replacing ONLY the white cat with the chubby pale cream-white heterochromia cat from Image 1 (one bright blue eye, one warm amber eye, round chubby cheeks). Keep the cat's exact mid-air levitating invisible-motorcycle pose — paws raised forward, feet NEVER touching the ground. Keep every camera cut and background detail identical to the reference video.

2. 后半段（cat_p2，输入 7.0 ~ 15.08s，含结尾张嘴“叮叮”特写）原提示词：

Replicate the EXACT 8-second multi-shot camera cuts, framing, speed, lighting, highway overpass environment, wide rear overpass chase with the red biker, and the final close-up of the cat's face opening its mouth at the end from the reference video 1-to-1, replacing ONLY the white cat with the chubby pale cream-white heterochromia cat from Image 1 (one bright blue eye, one warm amber eye, round chubby cheeks). Keep the cat's exact mid-air levitating invisible-motorcycle pose — paws raised forward, feet NEVER touching the ground — and match the final mouth-opening expression.
```

---


<a id="argon-mechanical-bee"></a>
### Mechanical bee
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@NovaXCode](https://x.com/NovaXCode/status/2110223641111888338) · [🔗 原帖与评论区串推](https://x.com/NovaXCode/status/2110223641111888338)
- **💡 复用看点**：单 HTML文件构建的机械蜜蜂。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2110223641111888338）

```text
Build a complete, self-contained HTML app using Three.js r160+, OrbitControls, and lil-gui to create a highly detailed, animated 3D steampunk mechanical bee.

Design: Articulated brass head, amber compound eyes, spring antennae, exposed clockwork gears, four iridescent mechanical wings, six segmented legs, and a five-part abdomen with glowing power core and spiral stinger.
Materials: Realistic PBR brass, oxidized copper, blued steel, amber glass, and translucent wings with entirely procedural textures and details.
Animation: High-frequency wing flapping, correctly synchronized interlocking gears, moving antennae, and subtle body motion.
Exploded View: Smooth 0–1 slider separating components along radial or axial axes, with cyan leader lines.
GUI: Exploded View, Flap Frequency (0–60 Hz), Flight/Idle, Gear Speed (0.1×–5×), Wireframe, and Explode Axis controls.
Rendering: Responsive full-screen WebGL, ACES tone mapping, cinematic studio lighting, soft shadows, and smooth delta-time-based animation.

Generate all geometry and textures procedurally. Use no external models or image assets. Return complete, executable HTML from <!DOCTYPE html> to </html>, with functional controls, clean code, no placeholders, and no TODOs. Prioritize visual fidelity, mechanical detail, and performance.
```

---

<a id="hydrogen-sci-fi-mech-piece-by-piece-assembly-launch"></a>
### Sci-Fi Mech Assembling and Launching in Three.js
- **适用/验证模型**：`Gemini 4 Hydrogen` · **发帖人**：[@alohaproxy](https://x.com/alohaproxy/status/2122609183837049037) · [🔗 原帖与评论区串推](https://x.com/alohaproxy/status/2122609183837049037)
- **💡 复用看点**：由 Gemini 4 Hydrogen 在 5 分钟内单次生成的 Three.js 电影级科幻机甲自组装升空动画：装甲模块逐件飞入咬合锁死、胸口反应堆充能点亮，随后伴随等离子推进尾焰与地面冲击波拔地冲天。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2122609183837049037）

```text
build a cinematic sci-fi mech that assembles itself piece by piece, powers up its reactor, and launches into the sky with plasma thrusters, shockwaves, and explosions.
```

---

<a id="hydrogen-krypton-interactive-3d-industrial-robot-arm"></a>
### Interactive 3D industrial robot arm in Three.js
- **适用/验证模型**：`Gemini 4 Hydrogen` · **发帖人**：[@HarshithLucky3](https://x.com/HarshithLucky3/status/2121590376544997507) · [🔗 原帖与评论区串推](https://x.com/HarshithLucky3/status/2121590376544997507)
- **💡 复用看点**：零外部三维模型、在单个 HTML 文件中由 Gemini 4 Hydrogen 构建的《KRYPTON》六自由度工业机械臂交互式 Three.js 控制台，支持各旋转关节角度滑块调节与末端夹爪开合。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2121590376544997507）

```text
interactive 3D industrial robot arm named "KRYPTON"
```

---

<a id="sec-3d"></a>
## 🌍 3D 场景与数字孪生世界 (3D Worlds & Digital Twins)

<a id="dinosaur-island-threejs"></a>
### 高细节交互式 3D 史前恐龙岛（附 AI Studio 在线试玩）
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@fanxing321](https://x.com/fanxing321/status/2110056144475763072) · [🔗 原帖与演示视频](https://x.com/fanxing321/status/2110056144475763072) · [🕹️ 在线试玩 / 应用预览](https://ai.studio/apps/5f4a38fb-ee77-4099-8db3-8e1c4ea9e5be)
- **💡 复用看点**：长达 4,100 字符的模块化场景规格书：将地形、水面、多种恐龙行为状态机、昼夜光照与相机预设拆分为清晰子系统。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110056144475763072）

```text
Create a beautiful, highly detailed, fully interactive 3D prehistoric island using Three.js and WebGL. Deliver everything in a single standalone HTML file that opens directly in Chrome. Embed assets wherever possible.
VISUAL DIRECTION
Build a large, rounded island surrounded by an ocean with a transparent underwater cross-section. The result should feel like a premium miniature world: lush vegetation, expressive dinosaurs, rich materials, atmospheric lighting, and polished animation. Use a cohesive, stylized art direction rather than basic geometric shapes.
ISLAND
Create varied terrain with beaches, rocky cliffs, dense prehistoric forests, giant ferns, a waterfall, a freshwater pond, and a volcano. Add a small research station, wooden walkways, observation platforms, supply crates, and dinosaur nests. Make the island spacious enough for dinosaurs to move naturally between distinct areas.
WATER CROSS-SECTION
The water must form a deep, rounded volume around the island, with clearly visible underwater scenery through its sides. Include a textured seabed, rocks, aquatic plants, fish, bubbles, and a green marine reptile swimming beneath the surface. Do not place ordinary land dinosaurs underwater, and do not add a submarine.
Use animated waves, Fresnel reflections, underwater light patterns, shoreline foam, and splashes. Avoid transparency sorting artifacts and visible gaps between the island and water.
DINOSAURS
Include several distinct species, such as a long-necked sauropod, Triceratops, Stegosaurus, a large theropod, and smaller herd animals. Add pterosaurs circling overhead.
Give every species recognizable anatomy, shaped bodies, articulated limbs, detailed heads, tails, and appropriate skin patterns. Avoid assembling the finished dinosaurs from obvious boxes or disconnected spheres.
NATURAL ANIMATION
Use hierarchical skeletons with correctly positioned joints. Walking must have distinct stance and swing phases: feet stay planted during contact and lift cleanly during each step. Match stride length to movement speed.
Use terrain sampling and inverse kinematics to keep feet on the ground. Add weight shifts, subtle body movement, balanced tail motion, head turns, and breathing. Dinosaurs must never float, slide, intersect the ground, or walk through buildings, rocks, trees, or each other.
Use obstacle avoidance and safe paths. Different species should have different movement speeds, gait patterns, and behaviors. Marine animals must face their direction of travel.
INTERACTION
Allow users to:
Rotate the camera freely, zoom, and inspect the underwater cross-section.
Select a dinosaur and follow it with a smoothly moving camera.
Place food in suitable locations and watch nearby dinosaurs approach and eat.
Trigger drinking, resting, calling, and herd movement.
Explore nests and watch a hatchling emerge.
Trigger a marine reptile surfacing with a splash.
Switch between daylight, sunset, and night.
Adjust rain, wind, and volcanic activity.
Pause the simulation and reset the scene.
Make every control produce a clear, visible response. Keep interactions repeatable and prevent overlapping animations from breaking character poses.
ATMOSPHERE AND AUDIO
Add moving foliage, drifting clouds, birds, insects, rain particles, and warm research-station lights at night. Include quiet atmospheric music and environmental sounds with a working music toggle and volume slider. Start audio only after user interaction.
INTERFACE
Use a compact, elegant interface with English labels. Keep the scene dominant and avoid large panels covering the island. Make the layout responsive for desktop and mobile.
TECHNICAL QUALITY
Use instancing for repeated vegetation and props, efficient geometry, appropriate shadows, and restrained post-processing. Balance visual richness with smooth real-time performance.
Build a complete scene, not a mockup. Test the final HTML directly in a desktop browser, inspect screenshots and the console, exercise every interaction, and fix loading errors, floating dinosaurs, foot sliding, broken collisions, water artifacts, and camera problems before delivery.
```

---

<a id="kyoto-moss-garden-godot"></a>
### 零外部资产 Godot 京都枯山水苔庭（画线成桥程序化交互）
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@KanaWorks_AI](https://x.com/KanaWorks_AI/status/2125773511738511621) · [🔗 原帖与演示视频](https://x.com/KanaWorks_AI/status/2125773511738511621)
- **💡 复用看点**：在零模型资产前提下，利用引擎内置脚本程序化生成石灯笼、青苔地形与交互式石桥动画。

- **💬 原帖说明摘录**：作者表示将该帖下方的技术备忘直接交给编程 Agent（Claude Code / Codex 等）即可复现同等画线成桥物理与苔庭效果（已剥离发帖感叹前言，复制框仅保留可复现技术规范）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2125773511738511621）

```text
■ 環境
Godot 4.7.2（Forward+）、手元のMacで1080pリアルタイム描画。地形・石橋・建物・植物はすべてスクリプトでメッシュ生成（外部3Dモデルなし）

■ 1. 一筆の「化学反応」
・入力はCatmull-Romスプライン1本。0.24m間隔でリサンプリングし、各点で川のSDFを評価
・水上区間（SDF≦0.48）が1.2m以上続いたら、前後に0.55mずつ延長してアーチ橋に置き換え。陸上部分は3段の乱積み石垣
・アーチは 1−u² の放物線。迫石・要石・敷石・高欄・擬宝珠をそれぞれプロシージャル生成
・2本目の線（飛び石）が石灯籠の近くまで伸びると点灯

■ 2. ぷるっと着地する石
・石ごとに2次系の減衰バネ（減衰比ζ=0.43、ω=23.5rad/s、オーバーシュート約22%）
・体積を保つスクワッシュ&ストレッチ＋微小な揺れ
・着水した瞬間に水面へ波紋を注入。橋脚は障害物として登録し、下流にV字の引き波が立つ

■ 3. ふわふわの苔
・20層のシェルテクスチャ（MultiMesh）。ノイズでアルファクリップして毛先を表現し、根元は暗い腐植色→先端は逆光で黄緑に透ける
・石の揺れが収まって0.3秒後から、1.45秒かけて目地を這い上がるように成長

■ 4. 水
・RenderingDeviceのGLSLコンピュートシェーダーで256×256（rgba16f）の浅水波シミュレーション。9点ステンシルのラプラシアン、120Hz固定タイムステップ
・結果はTexture2DRDで直接水面シェーダーへ（CPUへの読み戻しなし）。GPU時間は1ステップ約0.02ms
・水面はIOR 1.333（F0=0.02）のフレネル＋12ステップのスクリーンスペース反射＋Beer-Lambert吸収

■ 5. 光
・Godot 4.7の新機能AreaLight3Dで障子を面光源に（area_normalize_energy=true）
・SDFGI 4カスケード、AgXトーンマップ、CompositorEffectで木漏れ日の光芒

■ 6. 種明かしワイプ
・グローバルシェーダーユニフォーム（vec4）で3本の斜めワイプ位置を全マテリアルに渡し、ワイヤーフレーム／マスク／完成を1画面内で塗り分け

■ 7. 書き出し
・Movie Makerで120fps録画→ffmpegのtmixで2フレームずつブレンドして60fps（自然なモーションブラー）
・カットの境目が2フレームにまたがると半透明の残像が1枚出るので、フレーム差分で検出して差し替え

コード：Gemini 4 Carbon
エンジン：Godot 4.7
ナレーション・音楽：ElevenLabs
```

---

<a id="tengu-forest-kurama-sanctuary"></a>
### 天狗之森·鞍马山圣域离线单 HTML 3D 世界（SDF 佛像 + WebCodecs 4K60 导出）
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@DanjiTosaka](https://x.com/DanjiTosaka/status/2124556313309118965) · [🔗 原帖与评论区完整规格串推](https://x.com/DanjiTosaka/status/2124556313309118965)
- **💡 复用看点**：要求本地内联 Three.js r170 实现 100% 离线单 HTML 运行，结合 SDF 程序化雕塑、实时 Reflector 水面反射、Google Lyria 配乐器与 GPU WebCodecs 4K 60fps 横竖屏双画幅视频导出。
- **📌 来源存证**：来源原文待核（本地归档暂缺回帖逐字引文快照，status/2124556313309118965）

```text
Build a complete, interactive AAA-quality 3D Japanese mountain sanctuary world — "Tengu Forest · Kurama-yama Sanctuary (天狗の森 · 鞍馬山)" — using Pure Three.js (r170, vendored locally for 100% offline execution), plus a Google Lyria soundtrack generator and a GPU-accelerated 4K 60fps 16:9 & 9:16 video exporter.

[Core Architectural Modules Specified in Creator's Public Thread]
1. WORLD LAYOUT & SANCTUARY ARCHITECTURE:
   - Ancient cedar (Sugi) mountain trail climbing Kurama-yama, vermilion Niomon gate, moss-covered stone lanterns (Toro) lining winding stone steps, main wooden sanctuary hall overhang, and sacred mountain stream.
2. PROCEDURAL SDF SCULPTURES & FOLIAGE:
   - Zero external .glb/.obj models or textures: generate guardian Tengu masks, serene SDF Marching-Cubes Buddha statues, gnarled cedar roots, and layered moss/fern instanced meshes purely via procedural math.
3. WATER, ATMOSPHERE & MULTI-MOOD LIGHTING:
   - Planar Reflector sacred pond and wet stone reflections, volumetric mountain mist/god rays, drifting fireflies/maple leaves, and instant mood switching (Dawn Mist, Golden Sunset, Shrine Night Lanterns, Spirit Moon).
4. 60 FPS ENGINEERING & OFFLINE PACKAGING:
   - Compile into a single ~1.5 MB offline HTML file with Three.js r170 vendored inline, InstancedMesh batching, first-person exploration + cinematic camera rails.
5. AUDIO & WEBCODECS 4K EXPORTER:
   - Integrated Google Lyria soundtrack generator hook + procedural ambient mountain shrine audio, and built-in GPU-accelerated WebCodecs MP4 exporter supporting deterministic 4K 60fps capture in both 16:9 landscape and 9:16 vertical formats.
```

---

<a id="rotating-torus-space-station"></a>
### 近地轨道大型旋转环形空间站（4K 硬科幻细节）
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@_satyam_ai](https://x.com/_satyam_ai/status/2110097633922662752) · [🔗 原帖与演示视频](https://x.com/_satyam_ai/status/2110097633922662752)
- **💡 复用看点**：通过几何拓扑词汇（环形居住舱 Torus Ring、辐条通道、中央对接港、太阳能翼阵列与地球大气辉光）构建宏大硬科幻场景。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110097633922662752）

```text
Build a highly detailed rotating space station orbiting Earth: a large torus habitat ring with spokes, a central hub with docking ports and engines, solar array wings, trusses, a robotic arm, antennas and a docked shuttle. Add panel seams, greebles and running lights, and an interior garden deck with windows. Texture it with realistic metals, glass and emissives. Animate the ring rotating and the shuttle docking. Place 10 cinematic cameras like a Hollywood commercial (wide establishing shots, close detail passes, an interior reveal, a sunrise over Earth) and render a 50-second 4K video.
```

---

<a id="da-vinci-workshop-web"></a>
### 达芬奇文艺复兴工坊沉浸式 3D 网页体验
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@maxescu](https://x.com/maxescu/status/2110132736635884016) · [🔗 原帖与演示视频](https://x.com/maxescu/status/2110132736635884016)
- **💡 复用看点**：以木质古董工作台为视觉中心，结合手稿质感、烛光暖色照明与可点击检视的机械发明模型。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110132736635884016）

```text
I want you to create a fully immersive web experience called "Leonardo da Vinci's Workshop".
The core of the experience should be an antique-style book containing Leonardo's actual designs and sketches. Use four of his most iconic inventions.
When the user clicks on one of the designs, the original sketch should come to life as a fully interactive 3D model built with Three.js and WebGL.
The 3D experience should feel polished, visually impressive, and actually demonstrate how the invention works.
```

---

<a id="yonkers-mech-nyc-osm"></a>
### 基于 OpenStreetMap 真实地图数据的巨型机甲漫步纽约
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@simonw](https://x.com/simonw/status/2120258951594037732) · [🔗 原帖与演示视频](https://x.com/simonw/status/2120258951594037732)
- **💡 复用看点**：Simon Willison 分享的创意提示词：将地理数据（OpenStreetMap）与程序化机甲站立、跨区践踏动画相结合。

- **💬 原帖说明摘录**：Simon Willison 在推文中评价完鹈鹕测试后，用引号给出了实际输入的单句提示词（已剥离推文前言与外部短链，复制框仅保留纯提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2120258951594037732）

```text
Make a three js animation where yonkers stands up as a big mech (cool stand up motion) and stomps around manhattan and queens and Brooklyn, use openstreetmap mapping data
```

---


<a id="neon-shima-enaga-glsl-feathers"></a>
### Shima Enaga Bird: 15,000 Custom GLSL Feathers in Single HTML
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@SahilPanhotra](https://x.com/SahilPanhotra/status/2125128391661871492) · [🔗 原帖与评论区串推](https://x.com/SahilPanhotra/status/2125128391661871492) · [📦 开源源码](https://github.com/SahilPanhotra/shima-enaga-3d)
- **💡 复用看点**：原作者在串推公开的零外部资产单 HTML 指令：要求用 15,000+ 实例化三维弯曲多羽枝羽毛覆盖天鹅绒底层绒毛，配合自定义 GLSL 与 Web Audio 实时合成。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2125128391661871492）

```text
Build a zero-asset interactive 3D macro Shima Enaga experience in one full-viewport HTML file (Three.js + custom GLSL + Web Audio API, no external files, no text on screen). Use 15k+ instanced 3D curved multi-barb feather plumes over a velvety down undercoat (seamless round white body, peach-apricot scapular drape, tight black-and-white folded wings, tucked black toes) perched on a snow-topped crimson winterberry twig outside a golden-hour refractive glass greenhouse with blooming sakura, volumetric sunbeams, and exterior-only falling snow. Add slow multi-side telephoto macro showcase orbits, sharp silhouette-protected macro DoF bokeh, zero-clipping flight through a propped-open skylight, synthesized Web Audio chirps/wingbeats/greenhouse reverb, and a hidden H-toggled control drawer.
```

---


<a id="comp-9-cylinder-radial-engine"></a>
### 9-Cylinder Radial Aircraft Engine Cutaway (4-Model Battle)
- **适用/验证模型**：`Gemini 4 Carbon / Gemini 4 Argon` · **作者**：[@olezhavich](https://x.com/olezhavich/status/2116606788241969445) · [🔗 原帖与评论区串推](https://x.com/olezhavich/status/2116606788241969445)
- **💡 复用看点**：长达 3,200 字符的严谨工程动画规格书：严格约束深海蓝技术蓝图风格与九缸星形航空发动机主副连杆共享单曲轴的真实运动学几何关系。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2116606788241969445）

```text
Build a 2D animated cutaway of a 9-cylinder radial aircraft engine called "RADIAL NINE" — a clean technical loop that shows how nine pistons share one crankshaft.
STYLE (strict)
Flat 2D technical front view on a deep navy background (#0b1220 or similar), like a premium engineering explainer.
Clean shapes with soft shading, thin light outlines, a subtle hatched pattern on cut metal walls.
Palette: light steel-grey metal; fresh fuel-air mixture in blue; combustion in orange to white; exhaust in smoky grey.
One square composition (1:1), the engine centred and filling ~80% of the square.
NO on-screen UI, no title, no labels by default. The only text is small cylinder numbers 1–9 engraved on the cylinder heads as part of the drawing.
THE ENGINE (must be mechanically correct)
Front view, with the propeller drawn as a faint translucent blur so the engine behind it stays visible.
Nine finned cylinders spaced evenly every 40° around a round crankcase, each cut open to show its piston.
Every cylinder head has an intake and an exhaust valve with rocker arms and pushrods.
A single-throw crankshaft in the centre. One master rod on cylinder 1 is attached directly to the crank pin; the other eight articulated link rods attach to pins on the master rod's big end, not to the crankshaft.
Because of the articulated rods, the pistons' motion is slightly non-uniform. Model the real linkage geometry rather than faking it with identical sine motion.
Four-stroke cycle: each cylinder fires once every two crankshaft revolutions.
Firing order 1-3-5-7-9-2-4-6-8, so the flashes jump around the ring skipping every other cylinder.
THE CYCLE (driven by one crank angle, all motion synchronized)
Intake: the intake valve opens and blue mixture flows in as the piston moves inward.
Compression: both valves closed, the mixture compresses and brightens.
Power: a spark and an orange flame front fill the cylinder and push the piston inward.
Exhaust: the exhaust valve opens and grey exhaust leaves through the exhaust stub.
Rockers and pushrods move in time with their valves.
Gases never pass through solid walls.
ANIMATION (starts on load)
Seamless loop of ~10–12 s at a readable speed (about one crankshaft revolution every 1.5 s), so the firing pattern reads as a spiral of flashes.
A brief 0.5× slow-down once per loop so the articulated rods can be followed.
Subtle heat glow on each cylinder head after it fires, slight engine vibration, the propeller blur spinning in sync with the crankshaft.
KEYBOARD (optional, nothing visible on screen)
Space pauses, S toggles slow motion, L toggles small labels (master rod, link rod, crank pin, intake, exhaust, spark plug), arrow keys change speed.
TECHNICAL
Canvas or SVG, any libraries you like (loaded from a CDN).
Everything works by opening index.html directly in the browser: no build step, no local server.
Starts automatically on load, no Start button. Smooth 60 fps.
The square stays centred and as large as possible at any window size, including phones.
Original content only.
When finished, open the page, check the firing order (1-3-5-7-9-2-4-6-8, each cylinder once per two revolutions), the articulated rod geometry, the loop and the browser console for errors, and fix any issues. Reply briefly with what was done and where the files are.
```

---


<a id="comp-castle-dragon-iterative-prompts"></a>
### Voxel Castle & Dragon Across 4 Follow-Up Prompts
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@semichenkko](https://x.com/semichenkko/status/2116198626187706722) · [🔗 原帖与评论区串推](https://x.com/semichenkko/status/2116198626187706722)
- **💡 复用看点**：要求暴露确定性帧渲染接口 `window.renderAt(t)` 实现 1080×1080 30fps 无缝循环体素浮空岛与飞龙盘旋动画（首轮基础构建 Prompt）。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2116198626187706722）

```text
Create a single self-contained HTML file with three.js that renders a 13-second looping voxel animation (1080x1080, 30 fps, deterministic: expose window.renderAt(t) that renders the frame at time t in seconds).

SCENE: a floating sky island at sunset with a stone castle, attacked by a red dragon. Voxel style only - every object is built from small cubes, no smooth meshes except light effects.

STYLE AND RENDERING
- Small voxels, high detail, clean and readable on a phone screen.
- Soft voxel shading: hemisphere light + warm low sunset key light with soft shadows, cheap ambient occlusion on cubes.
- Post-processing: thin dark outlines from depth edges, ACES tone mapping, soft bloom on everything emissive (fire, windows, eyes, embers).
- Procedural sky behind the island: deep purple at the top, orange-pink at the horizon, drifting soft clouds, a glowing sun low on the left.
- No random noise cubes and no per-voxel color speckle - use smooth color variation and patterns instead.

ISLAND AND CASTLE
- Floating island: grass top with gentle hills, a brown soil layer, rock strata in layered grey bands underneath, tapering to a rocky point at the bottom.
- Castle: curtain walls with crenellations and visible brick pattern (mortar lines, staggered joints), four round corner towers with blue conical slate roofs and red banners, a square keep with glowing window slits, an arched wooden gate, a path down to the island edge, round voxel trees around the walls, small houses with red roofs in the courtyard.
- One tall round great tower is the dragon's target.

DRAGON
- Big red dragon: thick body tapering into a long tail, golden belly plates, cream back spikes along the spine, large bat-like wings with bones and darker veins in the membrane, hanging legs with pale claws.
- Large readable head: horns swept back, glowing yellow eyes, jaws that open wide with visible white teeth.

TIMELINE (action starts on frame 1)
- 0.0s: the dragon is already diving in from the upper left with wings fully spread, jaws opening. A burst of embers and wind dust already swirls around the castle.
- 0.4s: the first fire stream hits the great tower. Fire stream = core white-yellow, then orange, then red at the edges, billowing turbulent edges, glowing. A fireball explodes on impact, the conical roof tears apart and slate tiles fly off on arcs.
- 1-4s: the dragon sweeps the fire along the walls; small fires ignite on the roofs; banners catch fire; a thick dark smoke column rises and drifts from the tower; burning embers float up.
- 4-6s: the dragon pulls up in a heavy wing beat (wings flap down, the camera shakes slightly), circles around the keep showing its profile.
- 6-9s: second fire run from the right side - a long stream hits the curtain wall, stones and debris blast outward, a wall section collapses into the courtyard.
- 9-13s: the dragon hovers above the burning great tower, roars (jaws wide, short camera shake), wings beating slowly; fire and smoke keep moving the whole time.

CAMERA
- Slow cinematic orbit around the island (about 40 degrees over 13 seconds) with a slight dolly-in, slight downward angle, keep the dragon and the castle in frame at all times.
- Small camera shake only on impacts and the roar.

MOTION POLISH
- Fire, smoke and embers animate continuously; flames flicker; wings move smoothly with a real flap cycle; the tail sways.
- Fire light: warm point lights at the fire impact and along the stream, so the castle walls glow orange where they burn.
```

---


<a id="neon-compare-a-haunted-cathedral-on-one-prompt"></a>
### Compare a haunted cathedral on one prompt
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@jan_volad](https://x.com/jan_volad/status/2123205954649100424) · [🔗 原帖与评论区串推](https://x.com/jan_volad/status/2123205954649100424)
- **💡 复用看点**：根据提示比较闹鬼的大教堂：测试人员给了 Neon 和 GPT-6.2 Sol 相同的闹鬼大教堂任务。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2123205954649100424）

```text
Build a huge haunted vampire cathedral
```

---


<a id="neon-prototype-a-phone-assembly-in-antigravity"></a>
### Prototype a phone assembly in Antigravity
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@ai_for_success](https://x.com/ai_for_success/status/2123207149870547423) · [🔗 原帖与评论区串推](https://x.com/ai_for_success/status/2123207149870547423)
- **💡 复用看点**：在 Antigravity 中制作手机组件原型：开发者在 Antigravity 中使用 Neon，展示了一组设计组件和渲染完成的手机装配模型。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2123207149870547423）

```text
Model a dimensionally exact Google Pixel 11 Pro Fold in parametric CAD (all 18 hardware features, real specs, zero-clipping 0°–180° fold) and render a photorealistic layer-by-layer assembly video.
```

---


<a id="neon-generate-an-interactive-historical-sailing-ship"></a>
### Generate an interactive historical sailing ship
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@abhinavflac](https://x.com/abhinavflac/status/2123212198663323848) · [🔗 原帖与评论区串推](https://x.com/abhinavflac/status/2123212198663323848)
- **💡 复用看点**：生成交互式历史帆船：作者发布了Zero-shot 零样本3D帆船演示。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2123212198663323848）

```text
create an interactive 3d historical sailing ship in the open sea that can be explored in a browser. focus on an exceptionally detailed ship, with realistic wooden construction, sails, masts, rigging and deck details. pay particular attention to the ocean's realism, including waves, water reflections, sunlight, and the ship's interaction with the water. this is a benchmark, so push the visual quality and realism as far as possible.
```

---


<a id="neon-design-a-model-introduction-in-javascript"></a>
### Design a model introduction in JavaScript
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@chetaslua](https://x.com/chetaslua/status/2123219124260315301) · [🔗 原帖与评论区串推](https://x.com/chetaslua/status/2123219124260315301)
- **💡 复用看点**：用 JavaScript 设计模型引入：作者使用 Neon 制作了介绍模型的动态图形。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2123219124260315301）

```text
1️⃣Create an explosive, motion-graphics-driven character reveal trailer in 16:9, exactly 13 distinct cuts, 24fps. AO is a cool, composed anime streetwear girl with a chin-length vivid blue bob with messy bangs, sharp ice-blue eyes, a light-blue knit beanie, an oversized white zip-up hooded windbreaker with blue drawstrings and a blue utility pocket on the left sleeve, a white crop top, light-blue drawstring shorts with a small barcode tag, and chunky white-and-blue platform sneakers. Preserve her exact face, proportions, hairstyle, outfit, materials, accessories and colors throughout; never redesign her. This film is 80% bold graphic design in motion and 20% character action: giant kinetic typography, hard-edged shapes, split-screens, flat color fields, barcode strips, UI ticks, halftone, speed lines and shutter flashes. Palette: ice blue, cobalt, white, silver-grey, black. Style: premium AAA motion-graphics title sequence x streetwear campaign film. Every graphic element moves fast and snaps hard on the beat.
2️⃣ CUT 01 | 0.00-1.00s - Pure graphics: a massive cobalt circle slams onto a white field, two black bars wipe across, tiny UI ticks and a barcode strip flicker; the letters A and O punch in one after another with heavy impact shake. CUT 02 | 1.00-2.00s - The O becomes a porthole: extreme close-up of her ice-blue eye inside it, glancing up; RGB split flash, then the circle shatters into shards of flat color. CUT 03 | 2.00-3.10s - Black frame with an enormous white AO; she sprints in from frame left and power-slides across the baseline of the typography, speed lines and ice-blue streaks trailing, shards of the letters kicked up like sparks. Whip-pan out. CUT 04 | 3.10-4.00s - Split-screen triptych of flat cobalt/white/ice-blue panels; in each panel her silhouette performs a different move in stroboscopic freeze: takeoff, tuck, landing. Huge vertical text FULL SPEED scrolls behind the panels. CUT 05 | 4.00-5.10s - She leaps through a giant rotating ring of typography reading NO BRAKES NO LIMITS; camera tracks her mid-air spin in slow motion as the letters scatter, then snap-zoom on her confident face. CUT 06 | 5.10-6.00s - Hard cut: white editorial card, huge black JUMP with a cobalt slash; she vaults over the word itself, palm planted on the J, legs whipping across frame; the word compresses like a spring under her hand and rebounds.
3️⃣ CUT 07 | 6.00-7.00s - Ice-blue field with a black diagonal stripe; she back-flips along the stripe in three stroboscopic ghost frames, each ghost tinted a different palette color; giant outlined text FLIP rotates 180 degrees in sync with her rotation. CUT 08 | 7.00-8.00s - Kinetic type barrage: the words COOL / FAST / CLEAN / BLUE slam in one per beat with shutter flashes and camera shake, while she slides on her knees across the foreground, jacket flaring, frost particles bursting from her sneakers. CUT 09 | 8.00-9.00s - Black frame, giant white wireframe grid tilting in 3D; she runs up the grid like a wall, kicks off, and hangs in the air as everything freezes; a cobalt circle stamps around her frozen pose like a target lock with UI brackets and data ticks. CUT 10 | 9.00-10.10s - Freeze releases into a burst: she dives toward camera through layered flat-color panes that shatter one by one like glass shutters, each shattering pane revealing a bigger letter of A-O; foreground wipe with her sneaker. CUT 11 | 10.10-11.10s - Rapid-fire poster montage: four full-screen graphic posters of her in different action poses (mid-flip, sliding, landing, hands-in-pockets) snap past with hard cuts, each with different bold layout, oversized numbers 01-04, barcodes and slashes. CUT 12 | 11.10-13.00s - Hero moment on a clean white cyclorama: she lands a final backflip dead center in slow motion, straightens with hands in pockets, and a shockwave of concentric cobalt rings, wind streaks and shattered typography blasts outward from her landing; brief iconic freeze with her faint confident smile, overexpose to white. CUT 13 | 13.00-15.00s - Final identity card: enormous black AO dominates a pale white field with translucent ice-blue rings, technical arcs, halftone and a rough black circular emblem containing a ghosted snow-crystal/barcode motif; she stands relaxed overlapping the letters, wind rippling her jacket; one last ice-blue pulse sweeps through the typography and a frost-ring flash punctuates the end.
4️⃣ Editing: extremely aggressive rhythm - hard cuts on every beat, graphic matches, whip pans, snap zooms, stroboscopic freezes, foreground wipes, RGB splits, shutter flashes, impact shakes and speed ramps; every cut must feel compositionally different; typography is always fully readable before the character overlaps it. No weapons, no combat, no fire; all energy comes from motion design, wind, frost, glass and her parkour-style athleticism. BGM: hard-hitting electronic / drum-heavy future bass with aggressive drops, risers, sub hits and glitch fills locked to every cut; sneaker impacts, whooshes, glass shatters and typography slams are rhythmic sound-design elements. Peak at CUT 12 and end with a cold electronic logo stinger. Premium AAA quality, anime-inspired cinematic rendering, stylish and explosive, strong graphic-design identity, consistent character design, exactly 13 cuts.
```

---


<a id="neon-make-a-personal-motion-clip-from-a-prompt"></a>
### Make a personal motion clip from a prompt
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@wenwen11703261](https://x.com/wenwen11703261/status/2123726068712706176) · [🔗 原帖与评论区串推](https://x.com/wenwen11703261/status/2123726068712706176)
- **💡 复用看点**：改写提示词制作个人动画短片：创作者称用 Neon 制作个人短片，并改写了另一位创作者的提示词。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2123726068712706176）

```text
Create an explosive, ultra-sharp 4K motion-graphics-driven anime character reveal trailer in 16:9, exactly 13 distinct cuts, 24fps. Strictly base the character's appearance, face, proportions, and crisp high-definition cel-shaded linework on the uploaded character turnaround sheet—never redesign her. WEN is a graceful yet fearless anime girl with long, flowing chestnut-brown hair with wavy ends and wispy parted bangs, expressive dark navy-blue eyes, a dark navy flat-top captain-style peaked cap with silver-grey braided trim, a round metallic front emblem and a striped ribbon bow at the back, a dark navy choker with a small hanging star charm, a cropped white short-sleeve sailor blouse with a dark navy double-striped collar, matching navy tie and a small metallic chest pin, a high-waisted dark navy pleated mini skirt with a buckled waist belt and delicate hanging star chains, a dark navy buckled garter strap on her right thigh, slouchy cream-white crew socks, and dark navy lace-up ankle boots. This film blends 80% razor-sharp bold graphic design in motion with 20% fluid, sakuga-grade full-body character animation: giant kinetic typography, spinning nautical compass roses, celestial star charts, coordinate grids, mechanical aperture irises, dynamic split-screens, flat color fields, barcode strips, UI ticks, halftone dots, stylized liquid gold-and-navy wave streaks, lens flares and shutter flashes. Never play like a static slideshow—every cut must feature continuous full-body motion, dynamic camera tracking, and lively cloth and hair physics (flowing brown hair whipping, pleated skirt and sailor tie fluttering). Maintain strictly modest camera angles and natural skirt coverage throughout every shot, with zero under-skirt exposure. Palette: deep navy blue, antique champagne gold, warm cream, crisp white, silver-grey, black. Style: premium AAA motion-graphics title sequence x high-end anime campaign film, razor-sharp vector typography, crystal-clear details, zero blur or compression artifacts.

CUT 01 | 0.00-1.00s - Pure high-speed vector graphics on a warm cream field: a pale antique-gold compass rose slams and spins into dead center, vintage brass compasses whip into the top-right and bottom-left corners, technical coordinate grids and tiny numeric ticks zip across; enormous gold-edged deep-navy letters W, E, and N slam down one after another with heavy impact shake and a bright golden lens flare sweeping off the N, while GENTLE • POWER • BRAVE snaps cleanly underneath.

CUT 02 | 1.00-2.00s - The spinning compass ring zooms into a gold-rimmed circular porthole floating on a deep navy star-chart field with glowing golden constellations, halftone dots and twinkling four-point stars; extreme close-up of WEN's eyes glancing sharply upward beneath her navy cap as a mechanical dark camera-aperture iris rapidly spins open between her eyes and a bright glint sweeps across her cap brim; RGB split flash shatters the circular frame into flying shards of navy and gold.

CUT 03 | 2.00-3.10s - Deep navy frame with an enormous textured antique-gold WEN; a fast side-tracking eye-level camera races alongside WEN as she sprints at full speed from right to left across the baseline of the typography with a fluid, multi-stride running cycle—legs alternating dynamically through full stride extension, knee drive, and foot contact, arms pumping energetically, long chestnut-brown hair streaming horizontally, pleated skirt whipping modestly, golden speed lines streaking behind her while surging stylized waves of liquid gold and deep navy splash and spark dynamically from every boot step. Hard whip-pan out.

CUT 04 | 3.10-4.00s - Animated split-screen triptych of flat deep-navy, warm antique-gold and off-white panels; inside each panel WEN is actively moving in fluid parkour motion—left panel launching upward into an explosive running leap, center panel poised in a sleek, compact mid-air parkour crouch viewed from a slightly elevated three-quarter angle with her pleated skirt draping cleanly and modestly downward (strictly no under-skirt exposure), right panel twisting gracefully in mid-air—while enormous vertical typography reading GENTLE, POWER, and BRAVE scrolls rapidly behind the shifting panels.

CUT 05 | 4.00-5.10s - Deep navy space with a giant 3D rotating gold ring of typography reading THE GENTLE HEART WITH BRAVE SOUL; camera orbits smoothly around WEN as she leaps and spins fluidly through the center of the rotating ring in silky slow motion, her hair spiraling around her and golden arcs sweeping past, followed by an explosive snap-zoom into a tight close-up as she raises one hand to smoothly tip the brim of her navy cap with a sharp star glint and resolute gaze.

CUT 06 | 5.10-6.00s - Hard cut: crisp white editorial card, huge deep-navy GENTLE sliced across by a razor-thin golden diagonal beam; WEN dashes in and vaults cleanly over the giant word with a graceful, stylish mid-air parkour hurdle leap—torso angled in heroic three-quarter view with a bright confident smile, one hand steadying her cap brim, the other arm swept back for balance, legs neatly angled together with her pleated skirt draping cleanly and modestly (no under-skirt exposure) while her hair and tie whip through the air; the letters physically compress like a spring beneath her momentum and rebound sharply.

CUT 07 | 6.00-7.00s - Deep navy field bisected by a bold diagonal antique-gold stripe; camera tracks diagonally as WEN executes a fluid, full-body backflip soaring along the gold stripe, leaving trailing motion-echo silhouettes tinted in navy, white and gold; giant outlined typography reading BRAVE and a curved gold arrow whip-rotate 180 degrees in real-time sync with her spin (no Chinese characters).

CUT 08 | 7.00-8.00s - Kinetic type barrage on a deep navy backdrop: the words GENTLE / POWER / BRAVE / WEN in off-white and textured gold slam in one per beat with flaring horizontal light streaks, shutter flashes and camera shake, while in the foreground WEN launches into a fast low knee-slide across the screen, one hand skimming the floor for balance, long hair and pleated skirt billowing dramatically as golden-and-navy wave splashes and star particles burst from her sliding boots.

CUT 09 | 8.00-9.00s - Black frame, giant gold-tinted 3D wireframe perspective grid tilting dramatically in space; camera sweeps upward as WEN runs rapidly up the steep grid like a wall with full alternating strides, kicks off hard into the air, and curls into a poised, compact mid-air parkour crouch viewed from a slightly elevated three-quarter angle with her pleated skirt draping cleanly and modestly downward (strictly no under-skirt exposure)—sudden speed-ramp freeze as a glowing deep-navy and gold nautical compass target-lock reticle with N/S/E/W markers, sweeping golden radar beam, blue calibration brackets and data ticks snaps and zooms tightly around her suspended silhouette.

CUT 10 | 9.00-10.10s - Freeze shatters into explosive forward speed: WEN lunges and dives straight toward the camera over the rushing dark 3D grid, smashing through three layered silver-grey metallic glass panes that explode into sparkling 3D shards around her, each shattered pane revealing a bigger gold-edged navy letter of W-E-N; her dark navy lace-up boot kicks aggressively toward the lens for a dynamic foreground wipe.

CUT 11 | 10.10-11.10s - Rapid-fire animated poster montage: four razor-sharp full-screen graphic posters snap past on hard beats, each alive with subtle camera push-ins, swaying hair, zipping barcodes and twinkling gold stars, featuring bold layouts and oversized numbers 01-04—01 joyful mid-air leap on crisp white with GENTLE and 温柔; 02 tipping her cap with a warm smile on deep navy with POWER and 勇敢; 03 poised back view with flowing brown hair and striped cap bow fluttering over giant gold type on white; 04 confident front portrait framed by a gold rectangle on deep navy with BRAVE and 勇敢.

CUT 12 | 11.10-13.00s - Hero climax on a clean white cyclorama: WEN whips through a final graceful aerial backflip and lands dead center in silky slow motion, dropping into a stylish one-knee crouch with fingertips grazing the floor while her other hand smoothly tips her cap brim with a warm confident smile; on impact, a massive shockwave of stylized deep-navy and antique-gold wave ribbons and golden sparks blasts outward across the white space, blooming into a radiant white overexposure.

CUT 13 | 13.00-15.00s - Final animated identity card: enormous black-to-navy gold-outlined WEN dominates a warm cream circular field framed by a slowly rotating antique-gold and silver-grey compass emblem with twinkling four-point navy stars in the corners and curved navy lettering reading GENTLE • POWER • BRAVE around the ring; WEN stands relaxed dead center overlapping the letters with her gentle smile as a continuous breeze softly ripples her long brown hair, sailor tie and pleated skirt; one last golden starlight pulse sweeps across the typography and a crisp compass-ring flash punctuates the end.

Editing: extremely aggressive rhythm - hard cuts on every beat, fluid character animation inside every shot, graphic matches, whip pans, snap zooms, speed ramps, foreground wipes, RGB splits, lens-flare shutter flashes and impact shakes; every cut feels compositionally distinct and dynamically alive; typography is always razor-sharp and fully readable before the character overlaps it. No weapons, no combat, no fire, strictly modest framing with zero under-skirt exposure; all energy comes from motion design, wind, starlight, liquid gold-and-navy waves, shattering glass and her graceful parkour-style athleticism. BGM: hard-hitting electronic / drum-heavy future bass with crisp orchestral accents, aggressive drops, risers, sub hits, mechanical shutter clicks and compass ticks locked to every cut; boot impacts, whooshes, glass shatters and typography slams are rhythmic sound-design elements. Peak at CUT 12 and end with a crisp celestial electronic logo stinger. Ultra-sharp 4K quality, anime-inspired cinematic rendering, fluid sakuga animation, stylish and explosive, strong graphic-design identity, consistent character design, exactly 13 cuts.
```

---


<a id="neon-draw-a-mount-fuji-landscape"></a>
### Draw a Mount Fuji landscape
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@thegenioo](https://x.com/thegenioo/status/2123733388461006999) · [🔗 原帖与评论区串推](https://x.com/thegenioo/status/2123733388461006999)
- **💡 复用看点**：绘制富士山风景：创作者在连帖中说明这是 Neon 绘制的富士山版本。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2123733388461006999）

```text
draw a snapshot of mount fuji as a polaroid using only procedural code
and give me back a 4:3 high fidelity snap of your painting/drawing, brush is your choice but it should be as close to reality as possible
```

---


<a id="neon-create-a-short-project-explainer-in-motion-graphics"></a>
### Create a short project explainer in motion graphics
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@hqmank](https://x.com/hqmank/status/2123745410405831123) · [🔗 原帖与评论区串推](https://x.com/hqmank/status/2123745410405831123)
- **💡 复用看点**：用动态图形制作项目短讲解：创作者请 Neon 为开源项目做一段 20 秒的动态图形，并称采用首版。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2123745410405831123）

```text
Make a dynamic 20-second motion graphics launch video for my open-source project jev-browser-skill ('Give a site. Write a goal. Jev clicks.'), like it's the hero video on its GitHub README. Go all out.
```

---


<a id="neon-compare-rainy-kyoto-alleys-in-blender"></a>
### Compare rainy Kyoto alleys in Blender
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@mizugame_22](https://x.com/mizugame_22/status/2123756243827486822) · [🔗 原帖与评论区串推](https://x.com/mizugame_22/status/2123756243827486822)
- **💡 复用看点**：比较 Blender 渲染的京都雨巷：作者给三个模型同一个提示词，并从上到下标注成品，最后一个是 Neon。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2123756243827486822）

```text
雨の夜の京都の路地を、写真と見まがうほど写実的に。
```

---


<a id="neon-compare-two-interactive-watch-configurators"></a>
### Compare two interactive watch configurators
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@karanC_12](https://x.com/karanC_12/status/2123765421388234855) · [🔗 原帖与评论区串推](https://x.com/karanC_12/status/2123765421388234855)
- **💡 复用看点**：比较两款可交互手表配置器：创作者给 Neon 和 Opus 5.5 同一个手表配置器需求。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2123765421388234855）

```text
Build a luxury mechanical watch configurator in ONE self-contained HTML file. No libraries, raw WebGL2 only.

Watch
→ 40mm automatic dive watch: chamfered lugs, crown guards, knurled crown, 120-click ceramic bezel with printed numerals and lume pip, domed sapphire crystal with AR reflections
→ sunburst dial with printed minute track, applied indices, faceted hands, date window at 3, moonphase with gold moon and stars
→ full movement under an exhibition caseback: perlage main plate, Côtes de Genève bridges, gear train, 4 Hz balance, ruby jewels, gold rotor
→ three-link bracelet: polished centre links, brushed outer links
→ real materials: studio reflections, brushed vs polished steel, soft shadows, filmic tone mapping

Interaction
→ drag to orbit with inertia
→ Explode: layers fan out in a staggered cascade, every part gets a clean label that never overlaps
→ Assemble with a soft settle
→ dial colours, case metal (steel / rose gold / titanium), Dial ↔ Caseback flip
→ engraving field that laser-engraves the caseback letter by letter along the rim
→ Lume mode: background fades to black, indices and hands glow, C3 or BGW9
→ hands keep real time with an 8-beat sweep, gear train and balance actually run

UI
→ beige studio background, spec panel on the left, white card with swatches, 2 pill buttons, part and triangle counter, share button
→ 60fps, zero console errors, works offline
```

---


<a id="neon-compare-interactive-voxel-dragon-dioramas"></a>
### Compare interactive voxel dragon dioramas
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@marcthecreatorr](https://x.com/marcthecreatorr/status/2123772997328576587) · [🔗 原帖与评论区串推](https://x.com/marcthecreatorr/status/2123772997328576587) · [🕹️ 在线试玩](https://aistudio.google.com/social_preview/apps/b9a7d95f-abd1-4403-abce-89be64cba953)
- **💡 复用看点**：比较交互式体素龙微缩场景：作者给 Neon 和 Opus 同一个不使用预制素材的龙与宝塔任务，并分别指出两种结果的优点。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2123772997328576587）

```text
build an interactive 3d voxel dragon and pagoda diorama with zero external assets.
```

---


<a id="neon-castle-rendering-benchmark"></a>
### Castle rendering benchmark
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@nemumusitocha](https://x.com/nemumusitocha/status/2123287660525719823) · [🔗 原帖与评论区串推](https://x.com/nemumusitocha/status/2123287660525719823)
- **💡 复用看点**：城堡渲染基准测试：创作者使用 Neon 作为城堡基准并发布了视频和剧照。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2123287660525719823）

```text
細部まで作り込まれたお城を作ってください。
10秒程度の動画と画像3枚も作成してください。
```

---


<a id="neon-turn-avatars-into-animated-collectible-cards"></a>
### Turn avatars into animated collectible cards
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@aiiii498](https://x.com/aiiii498/status/2123657122575450535) · [🔗 原帖与评论区串推](https://x.com/aiiii498/status/2123657122575450535)
- **💡 复用看点**：把头像做成动态收藏卡：创作者使用 Gemini 4 Neon 网页版生成的代码，再将结果转成 GIF 动图。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2123657122575450535）

```text
填入您的X ID :【    】并附上您的头像！！！！
-----------------------------------------------

请使用 Python（OpenCV、NumPy、Pillow）直接基于我上传的这张原图，制作一枚具有「3D 透明亚克力评级砖」质感的悬浮循环 GIF 动图（不要用绘图模型重绘原图，必须 100% 保留原图画风、像素与五官）。

请直接编写并运行代码，最后输出 GIF 文件（输出前附 3 行简短开箱结果，不要只给代码，也不要写命令行参数）：

---

### 1. 【真随机五档盲盒池（代码运行时用系统随机直接抽取，不设固定种子）】
用 r = random.random()（或 os.urandom 派生随机）决定档位，严格按以下配色、稀有度与火彩公式渲染：

1) **珍藏限定版（50%：0.00 <= r < 0.50）**
   - 评级：`GEM MT` / `10`｜底栏：`珍藏限定版` / `COLLECTOR EDITION`｜随机 4~5 星｜售价 `$6,800~$15,000` 随机（百位取整）
   - 配色：深岩灰砖壳 RGB(28,33,42) + 亮银焊缝 + 深红顶条 RGB(176,36,40) + 象牙白标 RGB(248,246,240) + 香槟金卡框 RGB(214,200,168)
   - 顶标字样：顶条 `CERTIFIED • AVATAR VAULT`｜第1行 `2026 AVATAR ARCHIVE`｜第3行 `SAR FOIL • FIRST EDITION`
   - 闪膜火彩配色：`foil_col = 0.42 * 24K金(1.0,0.85,0.38) + 0.58 * 彩虹棱镜(prism_rgb)`

2) **幻彩珍藏版（28%：0.50 <= r < 0.78）**
   - 评级：`PRISM MT` / `10`｜底栏：`幻彩珍藏版` / `PRISM HOLO EDITION`｜随机 4~5 星｜售价 `$15,000~$28,000` 随机（百位取整）
   - 配色：自动提取原图高饱和主色 `c_dom` 定调顶条与边框 + 浅银流动彩虹标 RGB(238,242,250) + 银白金属卡框 RGB(212,220,234)
   - 顶标字样：顶条 `CERTIFIED • AVATAR VAULT`｜第1行 `2026 AVATAR ARCHIVE`｜第3行 `PRISM FOIL • FULL ART SAR`
   - 闪膜火彩配色：`foil_col = 0.44 * c_dom + 0.56 * prism_rgb`，且顶部浅银标本身也叠加柔和流动彩虹扫光

3) **传奇黑金版（15%：0.78 <= r < 0.93）**
   - 评级：`BLACK LABEL` / `10+`｜底栏：`传奇黑金版` / `BLACK LABEL EDITION`｜5 星金标｜售价 `$60,000~$99,999` 随机
   - 配色：哑光黑曜石壳 RGB(18,19,24) + 香槟金焊缝 + 暗金顶条 RGB(30,27,20) + 哑黑标底 RGB(17,18,22) + 24K 鎏金文字与金框 RGB(220,182,94)
   - 顶标字样：顶条 `CERTIFIED • AVATAR VAULT`｜第1行 `2026 COLLECTOR ARCHIVE`｜第3行 `SSR GOLD • FULL ART FOIL`
   - 闪膜火彩配色：`foil_col = 0.70 * 24K金(1.0,0.85,0.36) + 0.30 * prism_rgb`（必须在鎏金中混入 30% 虹彩火彩，避免单调发黄）

4) **错版孤品 404（6%：0.93 <= r < 0.99）**
   - 评级：`ERROR` / `404`｜底栏：`错版孤品` / `MISPRINT 1/1 EDITION`｜5 星（青/品红交替星标）｜固定售价 `$40,404`
   - 配色：深黑铬金壳 RGB(14,16,22) + 冰蓝银焊缝 + 霓虹青外框 RGB(72,226,246) + 品红内细线 RGB(226,62,138) + 银白金属卡框；评级数字、自定义 ID、底栏标题与售价叠加左右 ±1~2px 青/品红微色散重影
   - 顶标字样：顶条 `SYSTEM OVERRIDE • MISPRINT 1/1`｜第1行 `2026 MISPRINT ARCHIVE`｜第3行 `MISPRINT 1/1 • CYBER FOIL`
   - 闪膜火彩配色：青色(0.16,0.94,1.00) 与品红(1.00,0.20,0.62) 随倾角正弦交错混合 74% + `0.26 * prism_rgb`，外加一道随时间从上到下匀速扫过整卡的极细青红 RGB 分离故障扫描光带

5) **至尊孤品 ∞（1%：0.99 <= r < 1.00）**
   - 评级：`MYTHIC APEX` / `∞`｜底栏：`至尊孤品版` / `MYTHIC APEX 1/1`｜6 颗带亮白钻心的鎏金满星｜固定售价 `$999,999`
   - 配色：深黑曜石金库壳 RGB(14,15,20) + 双层精雕 24K 帝国金框 + 24K 金色半透明折射侧壁 + 砖体背后柔和暖金影棚光晕
   - 顶标字样：顶条 `CERTIFIED • MYTHIC 1 OF 1 VAULT`｜第1行 `2026 APEX SOVEREIGN ARCHIVE`｜第3行 `MYTHIC 1/1 • PRISM GOLD SAR`
   - 闪膜火彩配色：`foil_col = 0.62 * 24K金 + 0.38 * prism_rgb` 配双波段扫光，并在砖体四角外沿与画面最高亮锚点绘制随倾角错拍爆闪的锐利八芒星芒（diamond optical flare）

★ **独立隐藏靓号（额外 5% 概率触发，至尊版必出）**：条形码旁 7 位编号随机生成，触发时替换为 `0000001` / `8888888` / `0404404` / `2026999`。

---

### 2. 【精确像素版面与防丑细节（先画 380×560 贴图，严禁裁切或画胖）】
- **砖体贴图尺寸**：固定在 `380×560` 上绘制完整正面，四周圆角半径 21px，画双层超声波雾面焊缝（外圈 3px 亮边 + 内圈 2px 金属边 + 14px 处内凹暗边）。
- **顶部一体式拍卖标（x: 24..356, y: 24..120）**：
  * 四周必须有完整 4px 粗边框与内 1px 细框，绝不把评分做成悬空小框。
  * 顶部满宽色条（y: 28..45）：左侧印顶条字样；右端（x: 300..346, y: 30..43，46×13px）预留全息防伪标区域，**严禁画静态斜线/网格**，必须用逐像素平滑流动的 HSV 彩虹渐变填充，随 3D 倾角实时漂移变色。
  * 右侧独立评分栏（x: 268..352, y: 46..116）：用清晰 2px 通高竖线分隔，居中印等级名与超大评级数字。
  * 左侧 4 行紧凑排布（x: 37..258，自动缩放字号防超宽）：①年份档案名、②放大加粗的完整自定义名称 + ` • #001`（**必须 100% 原样保留 `@` 与大小写**）、③等宽工艺小字、④直接绘制在标底上的纯矢量条形码（**严禁在深色标签的条形码后面画白色底块贴纸！深色标直接画鎏金/冰银色条码竖线**）+ 7 位编号 + `POP 1 OF 1`。
- **内嵌卡牌与 4 枚定位凸点（x: 28..352, y: 136..534）**：
  * 仅在卡牌凹槽的四个拐角处（(26,134)、(354,134)、(26,536)、(354,536)）绘制 4 枚半径 5px 的亮银/鎏金圆形定位凸点。
  * 整张卡（原图 + 底部铭牌）由 8px 宽实心金属圆角宽框整体包边；原图窗口固定 `304×296`（x: 38..342, y: 146..442，中心微裁保持比例绝不拉伸）。
- **纯中英双语客观底部铭牌（x: 38..342, y: 445..524，高 79px）**：
  * 深黑拉丝底，顶部以 2px 金属横线与原图分隔；在 `x = 226` 处画一条 1px 竖向分割线。
  * 左栏：大号中文粗体版本名 + 英文版本名 + `星级 / TIER` 配多边形手绘矢量五角星（严禁使用 Unicode 星星字符）。
  * 右栏（右对齐）：上方 `售价 / PRICE`，下方高亮加粗金额数字。
  * **字体防乱码**：扫描系统中文字体（NotoSansCJK 等）渲染中文，`∞` 若当前字体不支持则改用矢量双圆环绘制，严禁出现方框。

---

### 3. 【核心质感密码：三层日版 SAR 彩纹着色器 + 2~3px 眨眼碎钻闪粉】
这部分是整张卡是否“高级点亮”的决定性代码，请严格按以下光学公式实现：

1) **丝滑零摩尔纹 SAR 微浮雕法线**：
   - 将贴图亮度做大半径高斯平滑 `lum_topo = GaussianBlur(lum, (25,25), 6.5)`。
   - 常规/黑金/幻彩档用单一平滑谐波高度图：`sar_wave = sin(lum_topo * 24.0 + r * 64.0 + 2.2 * sin(3.0 * phi + r * 3.0))`（错版 404 用 `sin(lum_topo * 20.0 + (x*0.78 + y*0.62)*0.38 + 1.8*sin(y*0.08))`），叠加 0.45 倍金属卡框拉丝纹后，用 Sobel 求出单位法线 `(snx, sny, snz)`（斜率系数 0.22）。

2) **法线色散虹彩（让每条波纹自带彩色折光边缘）**：
   - 逐像素计算实时衍射色相：`holo_h = (diag_u * 0.55 + tilt_x * 0.90 + tilt_y * 0.55 + 0.14 * (snx + sny)) % 1.0`（注意必须加上 `0.14*(snx+sny)` 让波纹两侧折射出丰富色差），转为高饱和 `prism_rgb = HSV(holo_h, S=0.80, V=1.0)`，再按第 1 节比例混合成该档位的 `foil_col`。

3) **精准分区遮罩（重点：绝不要把黑发/黑猫毛/深色衣服衰减掉！）**：
   - **深色区域（黑发、黑猫毛发、深色衣物）是彩色 SAR 波纹与碎钻闪点对比度最出彩的区域，必须保留 90% 以上完整闪膜权重！**
   - 仅做精准局部保护：
     * 真人/二次元人像：仅检测暖肤色面部区域（中心范围内低中饱和暖色调皮肤）衰减 82% 压纹与扫光，**头发、衣物、背景全开 92% 闪膜与闪粉**；
     * 动物/非人主体（如黑猫）：不做整块暗部衰减，毛发与背景均保留 85~95% 完整 SAR 彩纹与碎钻闪粉（仅轻微降低极亮高光或眼珠处的玻璃泛白，保持眼神锐利）；
     * 底部铭牌文字区：降低背景压纹干扰至 18%，但给高亮文字本身叠加一道随倾角掠过的金属烫金/全息字面扫光。

4) **防压缩丢失的 2~3px 眨眼碎钻闪粉（必须严格按此分辨率生成！）**：
   - **严禁在 `380×560` 全分辨率生成 1px 噪点**（会被 3D 变换吞掉）。
   - 必须先生成 `(150, 200)` 均匀随机矩阵 `_rs`，取 `_rs > 0.87` 并归一化到 `[0,1]`，再用 `cv2.resize(..., (380, 560), INTER_LINEAR)` 放大成饱满的 **2~3px 碎钻光点遮罩 `CARD_GLIT`**，乘以 `foil_zone`；配套生成 `(150, 200)` 随机相位角并用 `INTER_NEAREST` 放大成 `CARD_GANG`。
   - 每帧按倾角触发闪烁：`g_wink = clip(cos(CARD_GANG - (tilt_x*5.0 + tilt_y*3.0 + theta*2.0)), 0, 1) ** 6.5`；
   - 闪粉色彩与亮度：`glit_fx = (CARD_GLIT * g_wink * (0.35 + 1.15 * card_band))[..., None] * (0.55 * foil_col + 0.45)`（保证全卡面常驻灵动星点，光带扫过时成片爆亮）。

5) **三层叠加合成（保证亮底有彩纹、暗部有火彩和碎钻，且绝不死白）**：
   - 定义柔光防过曝函数：`soft_screen(base, light, p=1.20) = clip(base + light * clip(1 - base**p, 0, 1), 0, 1)`。
   - **第 1 层（亮底染色层，让浅色背景波纹清晰带色不发白）**：计算各向异性波纹可见度 `etch_vis`，用 `t_tint = clip(etch_vis * 0.30, 0, 0.34)` 做染色混合 `surf = surf * (1 - t_tint) + (surf * foil_col) * t_tint`。
   - **第 2 层（暗部彩纹高光 + 碎钻爆闪层）**：通过 `soft_screen` 叠加三项之和（限卡牌区内）：
   ① Blinn-Phong 镜面高光 `(N·H)^18 * foil_zone * (0.30 + 0.70 * card_band) * 0.50 * foil_col`
   ② 彩色浮雕亮脊 `etch_vis * 0.25 * foil_col`
   ③ 眨眼碎钻闪粉 `glit_fx * 0.95`
   - **第 3 层（表层统一亚克力玻璃光）**：叠加双轨窄锐玻璃反光（主带高斯宽 0.020、峰值 0.22；细刃宽 0.0038、峰值 0.16）+ 砖体倒角边缘流光，用 `soft_screen` 合成。

---

### 4. 【3D 实体厚度、暗黑影棚留白与 GIF 导出】
- **3D 投射比例**：将 `380×560` 砖体以半宽 `148`、半高 `218`、焦距 `820` 居中投射到 **`420×540`** 暗黑影棚画布（四周保留充足优雅黑边，不要撑满画布）。
- **14 层亚克力导光侧壁**：沿 Z 轴从 `-16.0` 到 `0.0` 堆叠 14 层半透明侧壁切片（随倾角带流动高光），呈现真实厚重水晶砖感。
- **影棚背景与软投影**：中心暗灰微光、四周平滑压黑至 `#050608`（加静态 4×4 Bayer 微抖动消除 GIF 灰阶色带），配随倾角反向位移的高斯模糊软投影。
- **48 帧无缝循环导出**：三角函数驱动平滑 3D 轨道倾摆（Y 轴 `±18°`、X 轴 `±9.5°`、Z 轴 `±1.2°`、轻柔悬浮 `±4.5px`），20fps（单帧 50ms）；抽取第 0/12/24/36 帧拼接构建共享 256 色最优调色板（Median Cut，关闭噪点抖动）压制 GIF，体积控制在 3.5~5MB 内。
```

---


<a id="neon-create-an-ipo-explainer-in-javascript"></a>
### Create an IPO explainer in JavaScript
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@ann_nnng](https://x.com/ann_nnng/status/2123690116296372624) · [🔗 原帖与评论区串推](https://x.com/ann_nnng/status/2123690116296372624)
- **💡 复用看点**：用 JavaScript 制作 IPO 讲解动画：创作者请 Neon 制作讲解动画，并说明成品由 JavaScript 实现。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2123690116296372624）

```text
Create a 13-second editorial motion-graphics trailer about Anthropic’s IPO. 16:9, 24 fps, exactly 13 distinct shots. Each shot lasts exactly 24 frames. No internal cuts, extra inserts, or logos after the end card. MAIN CHARACTER — Use the attached image as the exact sprite reference. Preserve the small terracotta-orange pixel mascot: its blocky silhouette, left-side protrusion, four short feet, two black pixel eyes, and black pole with a black-and-white checkered flag. Keep its original proportions and colors in every shot. No mouth, clothing, rounded edges, or 3D makeover. Animate with tiny stepped hops, foot cycles, and flag flicks. Scale only with crisp, nearest-neighbor pixels. Let the graphics do most of the moving. ART DIRECTION — 80% graphic design, 20% mascot action. A financial newsroom collides with an early arcade title screen. Warm paper white, soot black, terracotta, and soft gray. Borrow the reference image’s grain at the edges, but keep the mascot and typography crisp. Use oversized condensed type, monospaced data, ticker strips, hard shutters, checkerboard masks, and registration marks. Any chart-like geometry is abstract and unlabeled; do not invent a stock-price chart. All quoted text below is literal on-screen copy. This is an editorial trailer, not an official ad. CUT 01 | 00:00–00:01 — THE TICKER A terracotta square hits a paper-white field. Three black shutters snap open in sequence: “A” / “N” / “T”. The letters lock into one giant ticker. CUT 02 | 00:01–00:02 — THE FLAG The crossbar of the T wipes across to a macro view of the reference checkered flag. Pull back just enough to reveal both pixel eyes beneath it. The flag flicks one pixel-step on the beat. CUT 03 | 00:02–00:03 — THE NAME “ANTHROPIC” punches in across a black field in giant white type. The mascot scuttles along the baseline while gray registration ticks zip past beneath its feet. CUT 04 | 00:03–00:04 — THE PRICE Three narrow columns of tumbling digits slam into alignment: “$83”. “IPO PRICE PER SHARE” locks underneath. The mascot lands beside the dollar sign with a tiny, stepped bounce. CUT 05 | 00:04–00:05 — THE SCALE “$81.3B” hits at nearly full frame width. A terracotta rule shoots beneath it and stops hard. Hold “RAISED” long enough to read. The mascot is a tiny figure at the edge of the oversized number. CUT 06 | 00:05–00:06 — THE RECORD A single black stamp punches down: “RECORD IPO”. The impact knocks checkerboard tiles loose from the edges. The mascot stays perfectly still; only the flag reacts. CUT 07 | 00:06–00:07 — THE LISTING A ticker strip races sideways, then brakes on “NASDAQ: ANT”. “NOV 19, 2026” snaps into a fixed date box beneath it. Hit one sharp market-bell chime. The mascot looks on from the corner, unchanged. CUT 08 | 00:07–00:08 — THE PROMISE “THE PROMISE” expands across an open paper-white field. Clean blocks slot together into a runway ahead of the mascot. It takes one quick hop forward. The rhythm lifts. CUT 09 | 00:08–00:09 — THE RISK Hard cut to black. “THE RISK” closes in from both sides. The same runway blocks become a dense stack of tally marks and narrow columns. The mascot stops at the edge. The sound drops to a single low pulse. CUT 10 | 00:09–00:10 — THE TEST “WALL STREET” and “THE TEST” lock together like a front-page headline. Alternating black and white shutters sweep across the background, but the headline and the terracotta mascot stay fixed and legible. CUT 11 | 00:10–00:11 — THE LINE A checkerboard stripe tears across the floor. In one continuous wide shot, the mascot hops over it, flag raised. The music swells as if this is the victory beat. CUT 12 | 00:11–00:12 — THE REVERSAL The camera pulls back within the shot: the stripe is behind the mascot, but the runway stretches far ahead. “THE STARTING LINE” snaps into place. Cut the victory swell short. CUT 13 | 00:12–00:13 — END CARD Clean paper white. Center “ANTHROPIC IPO” with “NASDAQ: ANT” directly below. Place the untouched reference sprite and flag beside the type. Hold the composition for all 24 frames. One dry click, then silence.
```

---


<a id="neon-compare-four-seaplane-landing-scenes"></a>
### Compare four seaplane landing scenes
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@eliadele](https://x.com/eliadele/status/2123878763624857693) · [🔗 原帖与评论区串推](https://x.com/eliadele/status/2123878763624857693) · [🕹️ 在线试玩](https://outputbench.com)
- **💡 复用看点**：比较四个水上飞机降落场景：测试者用一句话描述水上飞机在波拉波拉岛附近降落，称 Neon 制作了交互式 Three.js 场景，并在 OutputBench 记录此次运行。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2123878763624857693）

```text
Ultra-realistic seaplane flying over Bora Bora, landing on the water, and letting passengers off
```

---


<a id="neon-compare-two-generated-lilypond-mazurkas"></a>
### Compare two generated LilyPond mazurkas
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@aug5thmusic](https://x.com/aug5thmusic/status/2124143855474024663) · [🔗 原帖与评论区串推](https://x.com/aug5thmusic/status/2124143855474024663)
- **💡 复用看点**：比较两首生成的 LilyPond 玛祖卡：创作者用同一个要求，让 Neon 和 Fable 5.2 用 LilyPond 写一首钢琴玛祖卡。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2124143855474024663）

```text
In LilyPond, write a mazurka for piano in the style of Chopin.
```

---


<a id="neon-compare-four-holographic-parallax-animations"></a>
### Compare four holographic parallax animations
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@DeepBlueX0](https://x.com/DeepBlueX0/status/2124148150525128836) · [🔗 原帖与评论区串推](https://x.com/DeepBlueX0/status/2124148150525128836)
- **💡 复用看点**：比较四种全息视差动画：创作者使用四张输入图生成全息视差动画，并比较四个已注明模型的结果。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2124148150525128836）

```text
雷電將軍｜永恆雷鳴

Extreme 3D Parallax × Depth Relief Mapping × Holographic Diffraction Foil × Laser Foil × Electro Skill VFX × Liquid Glitter。

请使用 Python、OpenCV、NumPy 和 Pillow，直接基於我上傳的四張原圖編寫並運行代碼，生成具有強烈 3D 景深、全息鐳射、雷電技能與流麻質感的懸浮收藏閃卡循環動畫。直接交付 GIF 和 MP4，無需展示或導出代碼文件。

【1. 四圖配準】

圖1：雷電將軍人物；圖2：灰階深度圖；圖3：稻妻雷元素神域；圖4：紫金金屬裝飾框。

統一畫布與座標。利用 OpenCV 精確提取人物、花框 Alpha，保留白色衣料、刀刃與細緻邊緣。深度圖與人物輪廓配準，白近黑遠，結合 ECC、保邊濾波及邊緣延展。正視時四層構圖準確對齊。

【2. Extreme 3D Parallax】

根據深度圖建立平滑高度場，結合 Depth Warping、Relief Mapping、自遮擋、局部側壁與遮擋補全。

夢想一心刀身從人物前方向左下延伸，刀尖最靠近鏡頭，使用獨立深度與透視，形成強烈穿出卡面的立體效果。

手部、軀幹、長辮、衣襬、前景花框與背景神環具有清晰的 Z 軸層次。卡片保持正常厚度、8 層金屬側邊與動態倒角反光。

Y 軸約 ±22°、X 軸約 ±12° 平滑傾擺，各層產生明顯視差與自然投影。

【3. Ultra Holographic Laser Foil】

按材質建立獨立遮罩，模擬 Rainbow Holographic Foil、Diffraction Grating、Radial Laser Foil 與 Metallic Embossing。

背景暗部呈現高飽和虹彩光譜，隨傾角產生紫、青、藍、玫紅與金色變化。

雷元素神環具有放射狀鐳射衍射；紫金花框產生銳利金屬鏡面掃光與星芒；夢想一心刀身呈現最強烈的彩虹分色、微光柵與窄幅高亮反射。

各區域依照材質法線、傾角及光源獨立變化，保留原畫配色與線稿。

【4. 雷電將軍技能 VFX】

夢想一刀：紫白電流沿刀身向左下刀尖傳導，產生自然分叉電弧，高潮時釋放一次強烈雷霆斬光與短暫能量殘影。

雷罰惡曜之眼：神環中央浮現半透明眼形雷元素符印，充能後釋放環形能量波。

諸願百眼之輪：神環符文逐級點亮，環形雷光流動，技能爆發時與刀身鐳射同步增亮。

雷電光源同步影響人物金飾、背景雲海、金屬花框及空間粒子。

【5. Liquid Glitter】

在人物與背景間加入雙層透明流麻，包含紫金星砂、青銀珠光與虹彩亮片。

利用 NumPy 建立具有獨立深度、法線、粒徑與週期運動的粒子系統。粒子隨傾角自然滑動、聚集和閃爍，雷電爆發時產生短暫高亮。

【6. 無縫循環動畫】

生成 96 幀、24 FPS、4 秒循環。

正視展示 → 傾擺展開 3D 視差 → 神環充能與雷霆斬擊 → 反向傾擺展現全息變色 → 光效收束回到初始狀態。

卡片、鐳射、雷電、流麻及光照使用週期函數同步控制，確保首尾無縫閉合。

【7. 渲染與導出】

使用 Premultiplied Alpha、平滑法線、Half-Lambert 光照與高光 Roll-off，保留純淨賽璐珞畫風、清晰輪廓及低噪點暗部。

使用 OpenCV、NumPy 進行逐幀透視與光效運算，Pillow 處理 RGBA 合成及 GIF 編碼。

GIF 採用共享 256 色調色板與 Floyd–Steinberg 抖動，減少虹彩色帶與幀間閃色。

輸出前自動檢查正視、左右最大傾角、技能爆發及首尾過渡，發現錯位、過曝或穿幫即調整重渲染。

嚴格 9:16，不自動裁切。輸出高清 MP4 與無限循環 GIF。

左下深藍色實心圓點#0B3D91，後接白色極細字體「DeepBlue」。

直接執行程式並交付最終可播放文件。
```

---


<a id="neon-build-a-low-poly-character-base-mesh"></a>
### Build a low-poly character base mesh
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@fe_yukichi](https://x.com/fe_yukichi/status/2124470064422527151) · [🔗 原帖与评论区串推](https://x.com/fe_yukichi/status/2124470064422527151)
- **💡 复用看点**：制作低多边形角色基础网格：创作者用 Gemini 4 Neon 和 Blender，以一条提示词生成角色基础模型，报告约 4,800 个三角面。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2124470064422527151）

```text
この女の子の3Dモデルを作成したいので、まずは以下を読んで、素体の作成をお願いします。
—------------------------------------
正面の形は添付を忠実に再現する。ただし、見本の線をそのままなぞると立体として不自然になる所（へこみ、角、細すぎる部分など）は、見本の印象を保ったまま自然な立体にする。直した所は報告する。
Blenderで、以下の条件のローポリの人型素体を作ってください。

## 進め方
1. 正面の見本と横顔の画像から、形の線を読み取る（「読み取り」）
2. 確認画像を見せて了承をもらう。了承がないうちは、頭のメッシュを作らない
3. 頭を作り（「頭を作る」「顔のメッシュ」）、影の画像とワイヤーフレームで確かめて報告する

4. 体・耳・目のまわりのパーツを作る

## 体
- ちびキャラらしく、ふっくらした胴・腕・脚にする。手足は大きく
- 太さは、服で隠れた所は服の内側に近い太さ、ふんわりした服は服の輪郭から厚みと少しのゆとりを引いた太さにする。タイツなど体にそった服は、その輪郭を体の輪郭にする。横から見た厚みも、服の横の輪郭を目安にする（板のように薄くしない）
- 肩から腕はなめらかにつなぐ（溝を作らない）

- 首の幅は、あごの下から付け根までほぼ同じにする。首から肩は約90°に曲げ、角は小さな丸みでつなぐ（すそ広がりにしない）。首のエッジループは同じ間隔でまっすぐ回す

- 横から見て、首から太ももの付け根まで、自然なS字にする
- 手は厚みのある形にする（板のミトンにしない）。親指は分け、ほかの指は見本に合わせる。指の向きがわかるようにする
## 頭・顔の形
- 頭は、高さごとの断面が丸い、なめらかな立体にする。平らな面・角・段・こぶ・棚を作らない。真上から見ても丸くする（角の丸い四角にしない）
- 横から見て、おでこ側も後頭部側も丸く張る（前上がりのたまご形にしない）。後頭部は、てっぺんからうなじまで1つの大きな丸い弧にし、いちばん後ろの点は目より上に置く
- 横顔は、おでこの丸み → 目の高さがいちばん奥 → 鼻先 → 口（鼻先より後ろ）→ あご、のゆるいS字にする。出っぱり・へこみの量は、横顔の画像から読み取った量にする（減らさない）

- ほおは鼻すじより後ろにする。顔の前は、広くゆるやかな弧にする（平らな壁にしない）。鼻と口は、なめらかな面の上の小さなふくらみにする

- あごの下は、あご先から首の前の付け根へ斜めに上がり、左右へ丸く回りこむ面にする（棚にしない）。首は、あごの下とうなじからなめらかに生やす（円柱を足さない）
## 読み取り
### きまり
- 高さと横幅は正面の見本から、前後の量は横顔の画像から取る
- 見えている輪郭は、形の元としてそのまま使う。輪郭は境目のまん中を取り、顔のまわりは4倍以上に拡大して、約2〜3mm間隔（身長1.5m換算）で読む

- 身長1.5m＝足の裏〜頭のてっぺん（髪を除く）で換算する

- 向きを確かめる。正面は10°、横顔は30°より大きく回っていたら、読み取りをやめて報告する。斜めの横顔は、前後の差を ÷cos(角度) で戻す

- 正面は左右対称にする。キャラの左を写して反転する（隠れている所は右を写す）。左右の平均は取らない
- 正面と横顔で、目・鼻先・口・あご先・頭のてっぺんの高さを表にしてくらべる。ずれは正面に合わせ、横顔は上下だけのばし縮みさせる
### 正面で読むもの
- 顔の輪郭（ほお〜あご先）、首の幅（上・下）、鼻先、口（開いていたら閉じた口を推測する）、耳、髪の外側の輪郭
- 目の入口：上のふちは上まつ毛の黒い線の下の縁、下のふちは白目の縁、目頭は白目がとがって終わる所、目尻は上まつ毛の縁が下のふちと出会う所。1周16点以上。12倍に拡大した上に重ねて、ずれを確かめる
### 横顔で読むもの

- 顔の前面（おでこの見える所、鼻すじ、鼻先、鼻の下、口、あご先、あごの下、首の前・後ろ）、耳、あごの線、髪の外側の輪郭

- 縦の基準線は、目の高さで顔の中心の輪郭がいちばん奥になる所（鼻のつけ根）を通す
### 髪で隠れた頭

- 頭の輪郭は、髪の表面から髪の厚みのぶん内側に引く。髪の厚みは、髪が頭にそって寝ていて肌も見える所で測る（髪の高さに対する割合で、どこも同じ）。測れないときは5%にする

- 頭のてっぺん：前髪があるときは、正面の前髪の付け根の弧（分け目のすぐ下から左右へ、前髪の束の上のはしをつないだ弧。ツインテールへ向かう髪の帯のふちではない）から、髪の厚みを引いた所にする。前髪がないときは、髪の外側のてっぺんから厚みを引く。横顔のてっぺんは、この高さにそろえる（てっぺん付近は、髪が厚くなってよい）
- はずす髪：ツインテールの束・結び目、たれる髪、毛先、はねた毛、ふくらみ。はずした所は、となりの丸みを続けたなめらかな弧でつなぐ

- 上限線：髪の外側の輪郭（ふくらんだ髪も含める）から、髪の厚みのぶん内側の線。頭の輪郭は、どこもこの線を越えない。おでこは前髪より前に出さない

- おでこ：縦の基準線よりはっきり前に出す。量は、肌が見えれば読み取り、見えなければ鼻先の前への量の約55%（上限線まで）。おでこからてっぺんへは、1つの大きな弧でつなぐ
- 後頭部が隠れているとき：見えている髪 → 結び目（後頭部はこれより後ろ）→ うなじで髪がたれ始める所、の順に手がかりにする。奥行き÷頭の高さは0.72〜0.87（決まらないときは0.80）
- 正面の頭の幅：奥行き÷幅が0.95〜1.15になるようにする。目じりの高さの顔の幅以上、上限線以下。いちばん広い所は、横顔の後頭部のいちばん後ろの点と同じ高さにする。目じり〜いちばん広い所は上へ広がるだけにし、てっぺんまで角・直線・へこみのない丸い弧にする
- 角の空き：前上・後ろ上の角から頭の輪郭までの距離 ÷ 対角線が、20〜35%（四角い頭・とがった頭にしない）
### 確認画像と記録
- 正面・横顔それぞれ、SVG（元の絵を埋めこむ）の確認画像を作る：① 元の絵 / ② 元の絵＋線 / ③ 線だけ / ④ 顔の拡大（正面は目の入口の拡大もふくむ）/ ⑤ 正面と横顔の高さくらべ
- 線の種類（読み取り・髪の外側・前髪の付け根・はずした髪・頭の輪郭・上限線・推測）で色を分ける。中心線・基準線・高さの線を入れる
- 座標（px と m、線の種類）、数値、作るスクリプトを JSON とファイルに残す

- 報告：向きの角度、髪の厚み、頭の幅・奥行き・高さの比、角の空き、正面と横顔の高さの差、推測した所・自信のない所

## 頭を作る（下地 → お面 → 後頭部 → 首）
形と線の流れを分けて、この順で作る。頭全体の縦横の格子や、頭を横に回る輪から始めない。図は `顔のトポロジー説明書.svg` を見ること。
### 1. 下地（形だけ）
- 読み取った線から、高さごとの丸い断面を重ねた、なめらかな高精細の頭と首を作る。線の流れは気にしない

- 横顔の線は中心線にだけ、正面の線はその高さのいちばん広い幅の目安にだけ使う。線で型抜きしない

- 線からのずれは、頭の高さの約1〜2%まで許す（なめらかさを先にする）。上限線と目の入口の線は守る

- 影の画像（遠近感なし）を、正面・真横・斜め前・斜め後ろ・真上・下から写して、形を先に確かめる。数値が合っていても、見た目が不自然なら直す

### 2. お面（頭の前半分）
- 範囲：頭のてっぺんから前、おでこ全体、耳の前までの横、顔面、あごの下、首の前。上を平らに切らない
- ふちは、てっぺん → 耳の前 → 耳の下 → 首の横を通る、なめらかな1本の輪にし、左右で点の数をそろえる（後頭部とつなぐため）
- 目の輪と口の輪を置き、そこから輪を1本ずつ外へ広げる。広げるたびに、下地の面に貼りつける（シュリンクラップなど）。線の流れは「顔のメッシュ」のとおり

- 顔面の網は、キューブの格子から作らない。目の輪・口の輪から外へ広げて作り、キューブ球とは、お面のふちでつなぐ。目の入口は、読み取った大きさ・形のまま（細い切れ込みにしない）

### 3. 後頭部（キューブ球）
- キューブを細かく分けて球にふくらませた網（キューブ球）で作る。頭の上から放射状に線を集めない（UV 球にしない）
- 前の1面をお面にあて、上・横・後ろの面を後頭部と頭の横にする。下の面は首の付け根の穴にする
- 下地に貼りつけ、面の大きさがそろうようにならす。真上・斜め後ろから見て丸くする

- 後頭部は顔より粗くてよい（髪で隠れる）。お面のふちと点の数がちがう所は、耳の後ろ・頭の上の横など、髪で隠れる所でまとめる。顔の格子の列を、そのまま後頭部へ続けない

- キューブの角だった点（辺が3本集まる点）は、髪で隠れる所（頭の上の横・後ろ・耳の後ろ）に置く。顔・おでこ・首の前には置かない
- 後頭部から来る横の線は、耳の前で下へ曲げてあごへ流す。頭の横に線のうずを作らない
### 4. 首
- あごの下とうなじの輪から下へなめらかに流し、首を1周するまっすぐな輪にする。円柱を足さない
- 付け根の輪は開けておき、体とつなぐ
### 確かめ方

- 影の画像：正面・真横・斜め前・斜め後ろ・真上・下

- ワイヤー：正面・斜め・真横・斜め後ろ
- 真横と真正面に、読み取った線と上限線を重ねた画像

- 見る所：

- 真上から見ても丸いか
- あごの下が棚になっていないか
- 横の線が耳の前で下へ曲がっているか
- つなぎ目に角・段・とがりがないか
- てっぺんに線が集まっていないか。キューブの角の点が髪で隠れる所にあるか
## 顔のメッシュ（いちばん大切）
- アニメ調の顔で、瞬き・口の開閉ができる線の流れにする
- 顔を包む輪：お面の中に、生え際 → こめかみ → 耳の前 → あごのライン → あご先を通る輪を置く。あごのラインの部分は、横顔で読み取った「あごの線」（耳の前〜あご先）と正面の顔の輪郭の上に乗せる。横から見ても、耳の前からあご先へ、あごの線にそって流れる線にする
- 目：目の入口に輪を1本置き、外側に同心の輪を1〜2本だけ重ねる。それより外へ目の輪を広げない（ほおの線を目の輪から作らない。目のまわりで巻いた「ひ」の字にしない）

- 口：切れ目を中心にだ円の輪を重ね、外へ広げていく。外の輪ほどあごの形に近づけ、いちばん外の輪の下半分は、顔を包む輪のあごのラインと平行にそろえる。ほお・あごの線は、あごのラインと平行に同じ間隔で重ねる

- 目の下の線：目の下のふちから扇のように下ろす。目頭に近い線は口の輪へ流し、目じりへ行くほど外へ曲げて、いちばん外の線はあごのラインにそってあご先へ回りこませる。輪郭にぶつけて終わらせず、あご先の1点にも集めない
- 目のあいだ：縦の線は平行なまま口までまっすぐ下ろす。眉間で合流させない
- 鼻：鼻先を囲む小さな輪を1本だけ置く。長く盛り上げず、両わきに溝を作らない
- 口まわり（鼻の下〜あご先）は、トポロジーのきれいさを先にする。読み取った細かい形は、ぶつかるときはならしてよく、線からのずれは頭の高さの約3%まで許す。口の輪は同じ点の数（8〜12点）、同じ間隔のそろった四角形にする。口から放射状に線を出さない。辺が5本・3本集まる点、三角形、細長い面、とがった点を作らない
- 面の大きさ：ほお・口のまわり・あごまで、ほぼ同じ大きさの四角にそろえる（口のまわりだけ細かくしない）。あごのまわりは細かく、首へ向かって粗くする
- 額・頭の上は、そろった四角形にする
- 三角形・五角形以上の面を作らない。辺が3本・5本集まる点と線の合流は、小鼻のわきと髪で隠れる所（キューブ球の角の点もここ）だけにする
- 白目は目の入口からまっすぐ奥へくぼませ、目の輪を奥へ2〜3段のばして、いちばん奥は1点へすぼめる（入口より外へ広げない。顔の輪郭の外へ出さない）。口は切れ目の奥に口の中を作る
- 見本のトポロジー画像があるときは、顔の線の流れをそれに合わせる
- 確かめ（ワイヤーの正面・斜め・真横で見る。1つでも外れたら、やり直す）：
- 真横で、耳の前の線が下へ、あごの線にそって流れているか。後頭部から鼻・目へ横に通る線がないか
- 真横に読み取った「あごの線」を、正面に顔の輪郭を重ね、顔を包む輪のあごの部分が乗っているか
- 目の下の線が、目頭側は口へ、目じり側はあごのラインへ流れているか
- 目の輪・鼻の輪・口の輪・顔を包む輪が、それぞれ1本ずつ切れずにたどれるか
- 口まわりの拡大ワイヤーと影の画像で、間隔がそろい、筋・段・くぼみ・放射状の線がないか
- 見本のトポロジー画像があるときは、できたワイヤーと並べた比較画像を出す
## 耳
- 頭とは別のメッシュにし、頭側は穴のない閉じた面にする
- 厚みと付け根をきれいに作り、見本の位置・大きさ・形に合わせてのせる
## 目のまわりのパーツ

- 頭ができてから作る（頭の形と線の流れは変えない）。どれも別のメッシュで、厚みのない面にする。左目側を作り、右目側は反転する

- 顔から約0.5〜0.7mm浮かせ、めりこませない。位置は目の入口のふちから決める。影はかけない。色の変化は頂点カラーかテクスチャで入れる
- 上まつ毛：目の入口の上側に沿う帯（2段 × 10〜12分割）。目頭は細く、目尻は太く、斜め上へ跳ね上げる。先は顔から約20°立ち上げる。目尻側に三角の毛先（本数は見本どおり）

- 下まつ毛：目尻寄りだけの細い帯（1段 × 4〜6分割、約0.5〜2mm）。小さな毛先を外下へ

- 二重線：上まつ毛の約2.5mm上に平行な細い帯（1段 × 4〜8分割、約1〜2.3mm、両はしはとがらせる）。正面から頭の面へ投影する。色は、まつ毛を肌の色へ寄せたうすい色
- 眉毛：二重線と同じ作り方。位置・形・色は見本どおり
- 虹彩：白目のくぼみの中に、片面の扇形の円盤（外周20〜24点）を正面向きで置く。UVは正方形いっぱいに開き、瞳の絵を1枚貼る。大きさは見本どおり（小さくしない）。上下左右に動かしても、くぼみの壁にささらず、目の入口より前に出ないようにする。足りないときは、くぼみを深くし、動かせる範囲を報告する
## メッシュ全体
- 全身を1つの連続したメッシュにする（目のまわりのパーツと耳だけ別）
- 関節にはエッジループを多めに入れる
- ポリゴン数は、品質を保てる最低限にする。頭は顔の正面に多く使う。素体・髪・角・服への配分は、キャラ画像を見て決める

- 頭の目安は約600〜900面（後頭部は粗く）

## 作業環境と画像
- 新しいBlenderで、ゼロから作る。ほかのセッションの素体は使わず、影響も与えない
- 確認画像は、各パネルの上に大きなラベル（記号＋短い日本語の説明）を入れ、パネルは同じ大きさにし、1段に2〜3枚で並べる。報告の記号はラベルとそろえる
```

---


<a id="neon-animate-a-faux-3d-character-with-stacked-sprites"></a>
### Animate a faux-3D character with stacked sprites
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@_ryu15_](https://x.com/_ryu15_/status/2124849481351069716) · [🔗 原帖与评论区串推](https://x.com/_ryu15_/status/2124849481351069716) · [🕹️ 在线试玩](https://kuraneko1.github.io/blahaj-kikkou-3d/) · [📦 开源源码](https://github.com/kuraneko1/blahaj-kikkou-3d)
- **💡 复用看点**：用叠层精灵制作伪 3D 角色动画：视频展示像素风鲨鱼在平台上方旋转，附图是毛绒鲨鱼的参考照片。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2124849481351069716）

```text
(右の画像を見せて)スプライトスタッキングで再現させて、擬似3Dを作ってください。画像生成を用いて、不足した角度の画像を生成しつつ作成してください
ボーンを入れて、アニメーションを作り、
全て1つのHTMLファイルで出力。
```

---


<a id="carbon-three-js-generation-using-gemini-carbon-4"></a>
### Three.js generation using Gemini Carbon 4
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@chetaslua](https://x.com/chetaslua/status/2116578168874438910) · [🔗 原帖与评论区串推](https://x.com/chetaslua/status/2116578168874438910) · [🕹️ 在线试玩](https://threejs-gemini-carbon.vercel.app) · [📦 开源源码](https://github.com/chetaslua/threejs-gemini-carbon)
- **💡 复用看点**：使用 Gemini Carbon 4 生成的 Three.js 场景。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2116578168874438910）

```text
Generate a Three.js scene using Gemini Carbon 4. The scene should include a rotating cube, a particle system, and a custom shader. Make it interactive with mouse controls.
```

---


<a id="carbon-voxel-pagoda"></a>
### Voxel pagoda
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@LuminaBench](https://x.com/LuminaBench/status/2112822997161562600) · [🔗 原帖与评论区串推](https://x.com/LuminaBench/status/2112822997161562600) · [🕹️ 在线试玩](https://lumina-bench.vercel.app/voxel-pagoda) · [📦 开源源码](https://github.com/LuminaBench/voxel-pagoda)
- **💡 复用看点**：体素宝塔：观察宝塔浮岛在多种光照下的细节。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2112822997161562600）

```text
Create a single-file HTML voxel pagoda scene. Five stacked tiers of wooden eaves, stone base, lanterns, koi pond, dusk lighting, orbit camera, no external assets.
```

---


<a id="carbon-xbox-controller"></a>
### Xbox controller
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@Mr_Salio](https://x.com/Mr_Salio/status/2112842066501816466) · [🔗 原帖与评论区串推](https://x.com/Mr_Salio/status/2112842066501816466) · [🕹️ 在线试玩](https://mr-salio.github.io/xbox-controller/) · [📦 开源源码](https://github.com/Mr-Salio/xbox-controller)
- **💡 复用看点**：Gemini 4 Carbon 社区案例：Xbox controller。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2112842066501816466）

```text
Model a photoreal Xbox wireless controller in a single HTML page using Three.js. Black body, colored ABXY face buttons, textured grips, studio lighting, drag to orbit, scroll to zoom.
```

---


<a id="neon-compare-website-redesigns-from-six-models"></a>
### Compare website redesigns from six models
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@guilippert_v4](https://x.com/guilippert_v4/status/2124110586753482802) · [🔗 原帖与评论区串推](https://x.com/guilippert_v4/status/2124110586753482802) · [🕹️ 在线试玩](https://v4-ai-benchmark.vercel.app)
- **💡 复用看点**：比较六个模型的网站改版：作者在高推理强度下给六个模型相同的改版任务，不附加技能。原帖报告各次耗时和费用。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2124110586753482802）

```text
Olhe o site da https://www.v4company.com/ e refaça ele por completo para surpreender.
```

---


<a id="neon-compare-jeep-models-from-a-shared-three-js-prompt"></a>
### Compare Jeep models from a shared Three.js prompt
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@maxt3chno](https://x.com/maxt3chno/status/2124122272440951080) · [🔗 原帖与评论区串推](https://x.com/maxt3chno/status/2124122272440951080)
- **💡 复用看点**：比较同题 Three.js Jeep 模型：创作者复用先前的 Jeep 提示词并分享并排比较，记录 Neon High 用时 45 分钟。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2124122272440951080）

```text
Build a detailed, realistic, interactive off-road expedition vehicle in the existing project using Three.js and WebGL. Treat the attached image as a visual reference only. It shows a heavily used, boxy vintage 4x4 expedition vehicle: olive-green paint, extensive rust and mud, large knobby tires, a front bull bar and winch, roof-rack cargo, side-mounted equipment, and a rear spare tire. Use the large upper image as the primary appearance reference; use the smaller side and rear views to infer details hidden in the main view. Do not reproduce the image itself as a flat plane, billboard, or texture. Build a real 3D vehicle that looks convincing from every angle. Required workflow Work through the phases below in order. At the end of every phase, run or open the project using its existing workflow, inspect the actual result, perform that phase’s checks, fix problems, and repeat the checks until the phase passes. Only then continue to the next phase. Keep the code and project runnable between phases. Do not mark a phase complete based on code inspection alone when its appearance or behavior needs to be checked in a rendered scene. Do not claim to have verified something you could not inspect. Make routine implementation choices yourself and continue through all phases without waiting for user review. Phase 0 — Inspect the project and plan the implementation Inspect the project structure, Three.js version, rendering setup, coding conventions, and available local 3D, image, and audio assets. Identify the existing run and preview workflow. Reuse suitable local assets and existing project patterns where practical. Do not add external dependencies or fetch assets from the internet unless the project already has an established workflow for doing so. Before modifying files, determine where the reusable vehicle component belongs and how it should be integrated. Then proceed with implementation; do not stop after presenting a plan. Check before continuing: Confirm that the chosen implementation fits the project’s Three.js version and architecture, that required assets are available or a procedural approach is needed, and that you know how to launch and inspect the result. Phase 1 — Create the correctly proportioned vehicle body Build the main 3D silhouette first: a heavy, older utility 4x4 with a tall squared-off body, upright windshield, flat hood, distinct fenders, practical cabin, and visible ground clearance. Establish the wheelbase, cabin, hood, roofline, front and rear overhangs, and overall proportions before adding small details. Use meters as the approximate unit scale. Target roughly 4.4 m in length, 1.8 m in width, and about 2.2 m tall including roof rack and cargo. Use a consistent local coordinate system: Y is up, X is left/right, and +Z points toward the front. Place the origin at the vehicle’s ground-level center, or document a different origin if project conventions require it. Create actual vehicle geometry. Do not use a flat image, a crude blockout, a toy-like model, or floating primitive shapes as the finished result. Check before continuing: Inspect front three-quarter, side, and rear three-quarter views. Correct the silhouette, scale, wheel placement, and cabin proportions until the vehicle reads as the reference’s rugged expedition 4x4. Confirm it can be placed in a scene without a baked-in floor or background. Phase 2 — Build the exterior, wheels, chassis, and expedition equipment Refine the body into separate panels with readable gaps around the hood, doors, fenders, and rear access panels. Add: Four large off-road wheels with deep, individually readable tread blocks, worn sidewalls, and aged steel wheels. A matching rear-mounted spare tire. A substantial front bumper and bull bar, winch with cable or fairlead details, tow hooks, grille, round headlights with reflectors and lenses, and amber turn signals. Mirrors, handles, hinges, door seals, window frames, windshield glass, side windows, rear lights, and wipers. A snorkel beside the windshield, roof rack, auxiliary lamps, tied-down canvas bags, jerry cans, tools, and other secured expedition equipment suggested by the reference. Cargo must be attached with believable straps and mounts. Visible underbody components: chassis rails, axles, suspension elements, driveshafts, exhaust, differential housings, and skid plates where appropriate. Ensure parts attached to a moving panel will move with that panel. Reuse geometry and materials where practical; use instancing for repeated small details when appropriate. Check before continuing: Inspect the same three angles again. Confirm that the equipment is attached plausibly, the wheels and spare are aligned, important forms do not intersect visibly, and the model looks detailed at a useful viewing distance. Phase 3 — Add realistic paint, metal, glass, rubber, and weathering Create aged olive-drab paint with natural variation, faded areas, scratches, chipped edges, exposed metal, and localized rust. Add dried mud, dust, and grime, especially around wheel arches, lower body panels, tires, bumpers, and underbody parts. Make the wear look layered and physically plausible rather than like uniform noise over every surface. Use a restrained palette of olive paint, dark rubber, oxidized and bare metal, aged glass, dirty canvas, and muted cargo colors. Vary roughness and color across parts. Add small fasteners, welds, brackets, seams, and edge wear where they help establish scale. Keep details readable under ordinary scene lighting; avoid excessive gloss, oversaturated colors, or details that disappear at normal viewing distance. Procedural textures, vertex colors, and custom shaders may be used where they materially improve paint variation, scratches, rust, mud, or glass. Keep shader code compatible with the project’s Three.js version and WebGL renderer. Prefer stable, maintainable materials. Check before continuing: View the vehicle under the project’s normal lighting and from front, side, and rear angles. Adjust roughness, color, glass transparency, and weathering so the paint looks worn but the vehicle’s shape and details remain easy to read. Phase 4 — Build the complete interior and engine bay Treat the interior as essential. It must be a complete, believable cabin, not a dark empty box behind tinted windows. Make it visible through the glass and when the doors are open. Model a coherent cabin with: A dashboard fitted to the vehicle’s shape, including an instrument cluster, readable gauge faces, indicator lights, vents, switches, glove box, and central controls. A steering wheel in the correct position, steering column, and visible pedals. Front seats and rear seating or cargo-area details consistent with the body layout. Include believable cushions, seams, worn upholstery, headrests, and seat belts. Inner door panels with armrests, handles, locks, window controls, trim, and hardware. A detailed floor, footwells, center tunnel, gear lever, handbrake, seat mounts, and practical mats. A plausible rear cabin or cargo area visible through the side and rear glass. Appropriate glass transparency and reflections. Keep the windows clear enough that the interior can be seen from outside. When the hood opens, it must reveal a convincing engine bay with an engine block, cylinder-head shapes, intake, hoses, wiring, radiator, fan, battery, reservoirs, belts, and surrounding supports. The parts do not need to simulate real mechanics, but their scale, arrangement, and fit must look credible. Check before continuing: Inspect the cabin through closed windows, with the doors open, and from a view into the engine bay. Correct misplaced or intersecting parts. Confirm that the steering wheel, seats, pedals, dashboard, doors, and engine components have plausible scale and placement. Phase 5 — Make the hood and doors open and close Make the hood and visible doors separate moving parts attached at mechanically plausible hinge pivots.  Animate the hood with a realistic pivot and travel. Include visible hinges or hinge details and a believable hold-open support if appropriate. Animate the driver-side and passenger-side front doors on vertical front-edge hinges. They should open outward smoothly to a sensible maximum angle. If the body design includes a separate rear access door or tailgate, make it operable too. Keep glass, window frames, handles, mirrors, inner door cards, and attached details aligned with each moving door. Ensure animated parts do not detach, slide through the body, or rotate around their visual center. Expose a clear control API to open and close the hood and each door. Support both toggling and explicit open/close commands if the project architecture allows it.  Add interaction targets or raycasting hooks for a host application to use. Do not force a permanent UI into the host scene. Any optional demo controls must stay in the demo page. Check before continuing: Open and close every operable part repeatedly. Verify the pivot axes, opening direction, animation easing, clearances, attachments, and visibility of the cabin and engine bay. Fix any clipping, detachment, or incorrect rotation before continuing. Phase 6 — Add engine start, idle, rev, and stop audio Add an engine-start feature if the project’s runtime supports browser audio. Prefer suitable local audio assets if they already exist. Otherwise, create a layered synthesized engine sound with the Web Audio API; it should be more convincing than a single steady oscillator. Provide a clear API for starting and stopping the engine, plus an optional throttle or rev control. Include a brief starter-crank and ignition sequence, followed by an uneven low idle. Revving should smoothly change pitch, intensity, and texture. Use filtering and subtle layered noise or harmonic content to suggest a real engine and exhaust. Respect browser audio policies: initialize or resume the AudioContext only after a user gesture, handle muted or unavailable audio gracefully, and stop and dispose of audio nodes cleanly. Never autoplay sound on page load. If a demo page exists, add simple start/stop controls there; do not attach an imposed UI to the reusable model. Check before continuing: Test start, idle, rev, stop, and disposal through user actions. Confirm that the sound does not autoplay, does not continue after stopping or disposal, and does not produce console errors. Phase 7 — Integrate, inspect, and correct the complete asset Keep the vehicle self-contained and separate from unrelated scene setup. Do not add a ground plane, floor, background, sky, scenery, or permanent environment lighting to the vehicle asset. Do not hard-code a camera into it. Its materials should respond well to lighting supplied by the host scene. Expose a concise documented interface for creating the vehicle, attaching its root object to a parent scene, opening and closing the hood and individual doors, starting and stopping the engine, optionally changing the rev level, and disposing of its resources. Follow the project’s conventions. Do not break unrelated project behavior. Run the project using its existing development workflow and inspect the actual rendered result. Compare front three-quarter, side, and rear three-quarter views with the reference. Refine proportions, silhouette, wheel placement, roof cargo, materials, and details until the result reads as the same kind of vehicle from all three angles. Final checks: The asset has no baked-in floor or background and works in an externally lit scene. The hood and doors pivot correctly, animate smoothly, and reveal the engine bay and complete cabin. Interior components have plausible scale and placement and remain visible through the windows. The vehicle renders without missing assets, WebGL errors, or console errors. Audio starts only after a user action and behaves correctly through start, idle, rev, stop, and disposal. The model remains detailed and readable at a useful viewing distance without excessive geometry or unstable shader effects. Do not stop at a plan or a blockout. Complete every phase, inspect the result, correct visible and functional problems, and report which files changed, how to instantiate and control the vehicle, and which visual and audio checks you completed. Clearly mention any checks you could not perform.
```

---


<a id="neon-create-a-singing-scene-with-procedural-code"></a>
### Create a singing scene with procedural code
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@chetaslua](https://x.com/chetaslua/status/2124131378770182389) · [🔗 原帖与评论区串推](https://x.com/chetaslua/status/2124131378770182389) · [📦 开源源码](https://github.com/ChetasLua/aero-scarborough-fair)
- **💡 复用看点**：用程序化代码制作歌唱场景：来源称创作者请 Neon 用代码写画面、音乐和人声，不用外部库、素材或 TTS。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2124131378770182389）

```text
/swarm bro i want to make a voice of yours using python and then sing a song for me , you decide which famous and your favourite song you wanna sing < do not use nay external libraries , assets > everything should be pure code and original < to make your voice better use critic subagents that will hear it and score you and tell exactly whats off and how to fix it > i want the song and visualization both in html file < visualization should be using artistic should feel like human drawn art and movement and animation not like svg , html or any code animation , it should have human emotions and represent the lyrics of songs that you are signing >
```

---


<a id="carbon-electric-motor-and-generator-demo-in-three-js"></a>
### Electric motor and generator demo in Three.js
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@akokoi1](https://x.com/akokoi1/status/2120403057364369472) · [🔗 原帖与评论区串推](https://x.com/akokoi1/status/2120403057364369472)
- **💡 复用看点**：Three.js电动机与发电机3D演示（Gemini 4 Carbon 生成）。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2120403057364369472）

```text
# 任务：做一个网页 3D 教学实验「电动机与发电机：拆开看」

技术栈：Three.js r163+（ES modules）+ 原生 JS/CSS。所有模型程序化建模。画面目标是"高端工业产品拆解片"，参考 Apple 产品发布会的爆炸图镜头、戴森的产品剖视影片、KeyShot 工作室渲染。

**执行顺序（强制）**：
1. 写简短设计（章节、模型清单、镜头表），给我确认；
2. 搭"材质球测试场景"（见第三章），截图给我确认光泽；
3. 搭相机系统并做一段 20 秒的开场镜头，导出逐帧截图给我确认运镜；
4. 以上都确认后，再完整实现。

**明确禁止**：霓虹发光、赛博网格、玻璃拟态面板、强 Bloom、高饱和磁感线、塑料感金属、方块加圆柱拼出来的简陋模型、卡片式仪表盘、线性插值的机械运镜、相机瞬移、镜头抖动停顿。

---

## 第一章 光泽：金属必须"亮得像真的"

### 1.1 渲染管线（最常见的错误在这里）
- 渲染器设置：`outputColorSpace = SRGBColorSpace`，`toneMapping = NeutralToneMapping`（Khronos PBR Neutral，产品渲染色彩最准；不可用时退到 AgXToneMapping），`toneMappingExposure` 在 1.0–1.3 之间调。
- EffectComposer 的渲染目标必须用 `HalfFloatType`（HDR），这样高光可以超过 1.0，Bloom 才能只抓到真正的高光点。
- **后期链的最后一个 Pass 必须是 OutputPass**，色调映射和 sRGB 转换都在这里完成。没有它，整个画面会发灰发平。
- 抗锯齿：composer 渲染目标开 `samples: 4`；高端设备可以再加 SMAA。像素比上限 2。

### 1.2 金属底色必须用真实反射率（不许调暗）
金属"暗"的部分来自它反射的黑色环境，而不是底色。底色按物理 F0 值给，以下为 sRGB 值：
| 材质 | 底色 | metalness | roughness | 备注 |
|---|---|---|---|---|
| 抛光钢（转轴） | `#c9cbcd` | 1 | 0.08–0.12 | 要能清楚映出灯带的形状 |
| 拉丝铝 / 冲压钢壳 | `#d6d8da` | 1 | 0.32 | `anisotropy 0.7`，沿圆周方向拉丝 |
| 喷砂铸铝（端盖） | `#cfd1d3` | 1 | 0.48 | 细噪声粗糙度贴图，范围 0.4–0.56 |
| 黄铜换向片 | `#f2d9a0` | 1 | 0.22 | `anisotropy 0.6`，沿旋转方向；电刷接触带 roughness 0.1，更亮 |
| 漆包铜线 | `#eaa27c` | 1 | 0.28 | `clearcoat 1`，`clearcoatRoughness 0.05`；底层铜加清漆，要出现双层高光 |
| 硅钢片（带绝缘涂层） | `#9a9ea3` | 0.85 | 0.4 | 沿轴向每片一条细暗线；端面冲压边 roughness 0.2 更亮 |
| 滚珠 / 轴承圈 | `#d0d2d4` | 1 | 0.06 | 小而锐的高光点 |
| 镀镍钕磁钢 | `#d8dadc` | 1 | 0.18 | |
| 铁氧体磁钢 | `#3b3d40` | 0 | 0.7 | 非金属哑光；极面只涂低饱和标识漆，N `#b5534a`，S `#4f74a8` |
| 云母片 | `#3a2614` | 0 | 0.55 | |
| 碳刷 | `#2a2a2c` | 0 | 0.85 | |
| 塑料件 | `#1d1f22` | 0 | 0.5 | clearcoat 0.15 |
- 金属的 `envMapIntensity` 设为 1.2–1.5，非金属 0.8–1.0。
- 拉丝方向用 MeshPhysicalMaterial 的 `anisotropy` + `anisotropyRotation`（或 anisotropyMap）实现；圆柱件的 UV 必须沿圆周展开，否则拉丝方向会错。
### 1.3 粗糙度必须有变化（这是"真实感"的来源）
每种金属都要有程序生成的粗糙度贴图（Canvas，1024²，anisotropy 8），由三层叠加：
1. **主纹理**：拉丝（几千条长度、灰度随机的细线）或喷砂（细噪声）；
2. **低频斑块**：用 2–3 个大尺度噪声让粗糙度上下浮动 ±0.06，模拟手摸过、擦拭过的痕迹；
3. **稀疏细划痕**：每张贴图 20–60 条短而亮的细线，长度随机、方向随机。
另外：换向片接触带、轴承滚道这些磨损区要更光滑；边角处略粗糙。
### 1.4 倒角（高光落在哪里由它决定）
**所有锐边**必须倒圆角，半径为零件尺寸的 1–3%，至少 3 段，法线要平滑过渡。没有倒角，边缘就接不住高光，整个零件显得像 CG 方块。车削件（转轴、换向器、端盖）用 LatheGeometry，在轮廓线上直接画出倒角；挤出件用 ExtrudeGeometry，配合 `bevelEnabled`、`bevelSegments ≥ 3`。
### 1.5 环境与灯光：大面积纯黑 + 少数几块很亮的灯
金属反射什么就是什么，所以**环境必须对比极强**：90% 是纯黑，10% 是很亮、边缘柔和的灯。
- **环境贴图**：用 PMREMGenerator.fromScene 烘一个摄影棚，`sigma` 设为 0，保留锐利反射。
- 房间：反面球体，颜色 `#050607`（要接近纯黑）。
- 灯：用带渐变纹理的平面（中心亮、边缘 20% 柔和衰减），用 MeshBasicMaterial 乘以高亮度系数。HDR 亮度要够，金属才会亮。
- 顶部大柔光箱：10×4，颜色 `#f4f1ea`，亮度 ×8，位置 (0, 9, 3)；
- 左后长灯带：0.8×12，颜色 `#d4e3ff`，亮度 ×14，位置 (-7, 2, -5)，竖放，在圆柱件上拉出一道冷色长高光；
- 右后细灯带：0.4×10，颜色 `#fff2e0`，亮度 ×12，位置 (7, 3, -4)，给铜和黄铜勾出暖色的边；
- 正面低位弱反光板：6×1.5，颜色 `#ffffff`，亮度 ×2，位置 (0, -1, 8)，让朝下的面有一条淡淡的高光；
- 环境中其余部分全部保持黑色。黑色本身就是"负光"，金属上的暗带由它形成，有了暗带才显得锐利。
- **RectAreaLight**（实时、可移动，用来产生滑动的高光）：初始化 RectAreaLightUniformsLib，放 2 块：
- A 灯：0.3×3，强度 18，颜色 `#ffffff`，竖放在主体左后方；
- B 灯：2×0.4，强度 10，颜色 `#ffe9d0`，横放在主体右上方。
- **DirectionalLight 主光**：只负责投影，强度 1.2，阴影贴图 2048，`radius 4`，阴影相机紧贴主体。
- **HemisphereLight**：强度 0.15，天空色 `#d7dde6`，地面色 `#121110`，只用来托住暗部。
- **高光必须动起来**：
- 待机时 A 灯沿弧线缓慢往复扫过主体，周期约 14 秒；
- 每次镜头切换时，`scene.environmentRotation.y` 跟着相机方位角旋转 15–30%，让反射随镜头滑动；
- 开场"光扫亮相"：主体从全黑开始，一条灯带从左到右扫过，金属依次被点亮，用时约 2.4 秒。
### 1.6 地面
- 用 Reflector，分辨率为画布的 1/2，在 shader 内做 9 次采样模糊。地面底色 `#0b0c0e`，反射混合 0.22，随离主体的距离径向衰减到 0。
- 主体正下方加一块柔和的椭圆接触暗斑。
- 地面上不放任何网格或文字。
### 1.7 后期链（顺序固定）
1. RenderPass（HDR，MSAA）。
2. **GTAOPass**：半径为主体直径的 2–3%，`thickness 0.8`，`distanceExponent 1.5`，`samples 12`；降噪参数 `lumaPhi 10`、`depthPhi 2`、`normalPhi 3`、`radius 5`、`rings 2`、`samples 12`；混合强度 0.8。
3. **轮廓线 Pass**（读 GTAO 的深度和法线）：
- 4 个邻居采样；深度跳变用相对值 `(z - zn) / -z` 计算，经 `smoothstep(0.012, 0.04)` 后只描远侧边缘；
- 法线跳变乘以 0.45；
- 线色 `#07090a`，机械主体强度 0.2，原理模式的示意线圈强度 0.5。
4. **Bloom**：threshold 设为 1.0（HDR 值，只有镜面高光和发光元素超过它），strength 0.25，radius 0.35。目标是钢珠和抛光轴上出现一个小而亮的"闪点"，而不是整片发光。
5. **调色 Pass**：
- 轻 S 曲线 `mix(c, c*c*(3-2c), 0.14)`；
- 高光略暖、暗部略冷，各约 ±0.008；
- 暗角强度 0.45；
- 暗部胶片颗粒 0.015。
6. BokehPass（只在特写镜头开启，见第二章）。
7. **OutputPass**（必须）。
**自适应降级**：帧率持续低于 45 时，依次处理：GTAO 和轮廓线 → 反射降到 1/4 → Bloom → RectAreaLight 减到 1 块 → 像素比 → 阴影。
---
## 第二章 运镜：像摄影师在拍，而不是两点插值
### 2.1 相机系统（先搭这个，再做内容）
写一个 CameraDirector，统一管理三种模式：
- **镜头模式（Shot）**：按镜头表播放预设运镜；
- **跟随模式（Follow）**：镜头跟踪某个目标，比如选中的零件、旋转中的线圈；
- **自由模式（Free）**：用户用 OrbitControls 操作。

相机的状态 = 机位 position、注视点 target、焦距 fov、滚转 roll、对焦距离 focus。五个量各自独立插值。
**镜头的数据结构**：

- `path`：Catmull-Rom 样条的机位路径点（至少 3 个点，保证走的是弧线）；
- `target`：注视点路径（可以是固定点，也可以是一段样条）；
- `fov`：起止值；
- `roll`：起止值；
- `dur`：时长；

- `ease`：缓动；

- `focus`：对焦目标；
- `hold`：落定后的停留时间；

- `onSettle`：落定后触发的事件（出字幕、出标注）。
**插值规则**：

- **注视点领先、机位跟随**：注视点用比机位快约 15% 的缓动，模仿摄影师先转头、再移动身体。
- **大幅运镜用 easeInOutQuint，小幅用 easeInOutCubic，严禁线性插值。**
- **速度连续**：镜头被打断时，从当前位置和当前速度平滑衔接到新镜头（用临界阻尼弹簧过渡约 0.4 秒），不能从静止重新起步，更不能跳帧。
- **滚转**：沿弧线运动时加不超过 1.5° 的倾斜，到达后回正，模仿摇臂。
- **焦距呼吸**：推镜时 FOV 同步收窄 2–4°，拉镜时放宽，增加纵深感。
- **速度上限**：相机角速度不超过 35°/s，平移速度不超过主体直径的 0.8 倍/秒。
- **落定**：相机落定后先停 0.4–0.8 秒，字幕和标注才淡入。字幕永远不和运镜同时出现。
**手持微动**：在 Shot 和 Follow 模式的停留期间，给机位和注视点叠加极轻的柏林噪声：幅度为观察距离的 0.15–0.25%，频率约 0.15–0.3Hz，两个分量相位不同。用户一开始操作就把微动淡出。这一项很小，但能让画面"活起来"。
### 2.2 构图
- 主体放在三分线附近，给左下角的标题和右侧的数据留出负空间。
- 侧栏或抽屉打开时，用 `camera.setViewOffset` 平移画面，而不是移动相机。主体在画面中的位置随之调整，透视不变。
- 主角镜头用微仰角：相机略低于主体中心，向上看 5–10°，让主体显得厚重、有力量；讲解镜头用 25–35° 的俯视。
- 每个镜头的画面里都要同时有亮部、暗部和高光；落定位置要能看到灯带在金属上的反射。不要选让主体一片死灰的角度。
### 2.3 镜头语言（必须做出以下镜头，每个都要在镜头表里写清楚）
1. **黑场光扫亮相**：全黑开场，一条灯带扫过，主体轮廓依次被高光勾出，然后相机从低机位缓慢推进约 15% 的距离。总长约 5 秒，同时出斜体衬线引文。
2. **环绕展示**：沿约 140° 的弧线绕主体半圈，略微升高，同时滚转。灯的反射在外壳上流动。
3. **爆炸拆解**：零件沿轴向分离的同时，相机后拉、升高约 20°，FOV 放宽 4°，全程保证所有零件都在画面内。零件按装配顺序依次飞出，每个零件延迟 80–120 毫秒，带轻微的减速回弹；螺钉先旋转再退出。

4. **平铺陈列（knolling）**：从爆炸状态切到俯视正交感的视角（FOV 收到 18°，相机升到正上方）。所有零件飞到地面上，排成整齐的网格，每个零件下方出现细线标注。这是产品片里很经典的镜头。
5. **微距对焦转移**：推到换向器和电刷的特写，FOV 18–22°，开景深。焦点从换向片拉到碳刷，用时约 1.2 秒，背景散焦成柔和的光斑。
6. **平行滑移**：贴着硅钢片叠层横向平移，叠片线从画面中滑过，前景和背景之间形成视差。
7. **剖切推进**：剖切面从外壳表面缓缓推进到中轴，相机同步侧移，保持剖面正对镜头。

8. **原位转场（真机 → 原理模型）**：相机不动，真实零件渐隐、示意线圈和磁极渐显，两者共用同一个转角。随后相机缓慢推近到线圈上。
9. **跟随旋转**：线圈转动时，相机以 0.3 倍的角速度跟着转，让线圈在画面中显得转得更慢、更易读。用户可以关闭跟随。
### 2.4 用户自由操作
- OrbitControls：`enableDamping`，`dampingFactor 0.06`，`rotateSpeed 0.55`，开启以光标为中心缩放；限制俯仰角和缩放范围。
- 双击某个零件：根据它的包围球算出合适距离，用 1.2 秒的弧线运镜推过去对准，背景零件变暗。
- 松手后相机不回弹；闲置 8 秒后，镜头微动和高光扫动重新渐入。
- 每个章节都提供"重置视角"，走一段弧线回到该章的默认镜头，不能瞬移。
---
## 第三章 验收方法（光泽和运镜都要用证据说话）
### 3.1 材质球测试场景（建模之前必须完成并让我确认）
- 在最终的摄影棚灯光下，把上面表格里的每种材质各做一个带倒角的测试件，排成一排：球体、带倒角的圆柱、带倒角的方块各一。
- 截取 3 张图：正面、45°、低机位。
- 逐项检查：
- 钢珠和抛光轴上能清楚看到灯带的形状；
- 拉丝件的高光是一条拉长的带，而不是一个圆点；

- 铜线有双层高光（清漆层和铜层）；

- 每个金属件都同时有接近纯黑的暗带和很亮的高光带；

- 没有任何一件看起来像灰色塑料。

不达标先调灯光和环境，再调材质，最后才动曝光。
### 3.2 运镜验收
- 使用虚拟时钟以固定 60fps 步进，导出开场 20 秒的逐帧截图（每 6 帧取 1 张拼成联系表）。
- 同时把每一帧的相机速度和角速度记录成曲线图。曲线必须平滑连续：没有尖刺，不跳到零，不超过速度上限。
- 打断测试：在运镜进行到一半时触发另一个镜头，检查速度曲线是否连续。

### 3.3 成片截图自查

每完成一章，都按 3.1 的标准检查一遍。另外检查：零件间是否有接触阴影；地面倒影是否若有若无；磁感线是否克制；画面里有没有卡片面板或霓虹光。
---
## 第四章 模型细节（工程级）
- 漆包线一匝一匝建模，沿槽绕出真实的线圈截面；端部要有鼓包、扎带和引出线，引出线焊在换向片的钩子上。
- 转子铁芯：真实槽形，槽数可选（3 / 5 / 12 槽），带斜槽；叠片线可见。
- 换向器：真实片数，片间有云母缝；电刷装在刷握里，后面有压簧。
- 外壳：安装孔、螺钉、蚀刻铭牌（型号、额定电压、转速）、通风孔、焊点。
- 轴承：带保持架的滚珠轴承；转轴末端加卡簧和键槽。
- 所有锐边倒角（见 1.4）。所有物体用合理的真实尺寸建模（小电机直径约 30–40mm，统一用毫米单位，或者整体缩放），否则灯光和 AO 的参数会失效。
## 第五章 科学可视化（克制的叠加层）

- **磁感线**：极细管线，颜色 `#9fc3e6`，透明度 0.5，沿 N→S 方向有缓慢流动的虚线纹理，必须穿过磁钢和铁芯。磁场越强，线越密、流得越快。磁感线不参与 Bloom。
- **电流**：沿导线流动的暖色小光点 `#ffcf8a`，光点密度和亮度正比于电流大小；换向瞬间光点方向要可见地翻转。
- **力**：白色哑光实体箭头，长度正比于力的大小。
- **电刷火花**：极小的暖白粒子，转速越高越明显，但要克制。
- **剖切**：用 clippingPlanes 剖开，stencil 盖帽。截面按材料着色，并加 45° 极淡的剖面线。
- **聚焦**：选中零件时，其余零件降到 15% 亮度并去饱和。
- **高速旋转**：高速时，换向片和槽口加角向运动模糊。
## 第六章 界面（编辑式纪录片 HUD）

- 页面底色 `#040507`；文字主色 `#f2f4f7`，正文 `.78`，次要 `.5`，最弱 `.3`，细线 `rgba(220,228,240,.16)`；唯一强调色为冰蓝 `#6fb2e6`。

- 字体：无衬线用 `"Helvetica Neue","Noto Sans SC","PingFang SC"`，标题字重 200–300；点缀用斜体衬线 `"Cormorant Garamond"`。
- 左下角放大号细体标题，上方是字间距加宽的 kicker（如 `04 —— DC MOTOR / TEARDOWN`），下方一行斜体引文（如 "Faraday, 1831"）。
- 右侧放右对齐的数字栈：转速、电流、电动势、转矩。
- 波形图：SVG 细线，无背景框，有一条与转子转角同步移动的竖线；中性面和换向点用虚线标注。
- 控件做成"文字链接 + 1px 滑杆"。零件用引线标注，标签跟随投影位置并做防重叠。提示做成底部的电影字幕。文字背后垫径向渐变 scrim。

- 不要卡片、不要毛玻璃、不要阴影。手机竖屏下，3D 区域占屏幕 60% 以上，讲解收进底部抽屉。
- 可选：用 WebAudio 合成电机声（基频随转速变化，叠加换向谐波和电刷噪声），默认静音。
## 第七章 教学内容
对应初中"电动机、磁生电"和高中"电磁感应、交变电流"，界面不写学段字样。核心理念：真机拆开看结构，原理模型看本质，两者原位切换。
1. **整机登场与拆解**：认识外壳、定子磁钢、转子铁芯、绕组、换向器、电刷、轴承、转轴。
2. **通电线圈为什么会转**：左手定则，有效边受力，力矩随转角变化；线圈在平衡位置停住，由此引出换向器。
3. **换向器**：慢放电流翻转的那一瞬间。换向片数可调（2 / 3 / 5 / 12），转矩波动曲线随之变平滑，真机的槽数和片数同步变化。
4. **影响转速和转向的因素**：电压、磁场、匝数、方向翻转，以及反电动势（转速升高时电流光点变稀）。
5. **磁生电**：右手定则；中性面；e = E_m·sinωt，E_m = NBSω。转速、磁场、匝数、面积四个滑杆，每个都同时改变波形和画面。
6. **交流与直流发电机**：滑环和换向器可以互换，正弦交流与脉动直流的波形实时对比；再拆一台真实的交流发电机。

7. **拓展**：无刷电机、三相发电机（三组线圈相差 120°）。
8. **随堂检测**：在 3D 里点选、判断方向、选波形，判分后用动画回放讲解。
**原则**：每个滑杆和开关都必须让 3D 画面产生肉眼可见的变化。
**物理要求**：用简化直流电机方程 U = E + IR、E = kω、T = kI，参数取真实小电机量级（3–12V、数千 rpm）。转角与波形严格同步。为以下关系写单元测试：中性面电动势为零；E_m 与 N、B、S、ω 成正比；换向前后力矩方向不变。
```

---


<a id="carbon-pixel-art-of-a-cheetah-running"></a>
### Pixel art of a cheetah running
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@duke_mv](https://x.com/duke_mv/status/2113018068981182659) · [🔗 原帖与评论区串推](https://x.com/duke_mv/status/2113018068981182659)
- **💡 复用看点**：奔跑猎豹的像素风格动画，由 Gemini 4 Carbon 纯代码生成（原帖附创作者公开提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2113018068981182659）
- **🔁 同文溯源**：与 `#carbon-pixel-art-running-cheetah-model-comparison` 同文，系同作者 @ValencianaAbel 在单作展示帖与模型对比帖中复用同一提示词。

```text
640x360 pixel art of cheetah running
```

---


<a id="carbon-comparing-3d-cow-cycling-outputs-in-three-js"></a>
### Comparing 3D cow cycling outputs in Three.js
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@TimJayas](https://x.com/TimJayas/status/2113358260933988655) · [🔗 原帖与评论区串推](https://x.com/TimJayas/status/2113358260933988655)
- **💡 复用看点**：Three.js骑牛自行车模型对比（Gemini 4 Carbon 生成）（原帖附创作者公开提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2113358260933988655）

```text
build 3d cycle riding cow using three.js
```

---


<a id="carbon-pixel-art-running-cheetah-model-comparison"></a>
### Pixel art running cheetah model comparison
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@duke_mv](https://x.com/duke_mv/status/2113616533939466734) · [🔗 原帖与评论区串推](https://x.com/duke_mv/status/2113616533939466734)
- **💡 复用看点**：奔跑猎豹像素画模型对比，由 Gemini 4 Carbon 纯代码生成（原帖附创作者公开提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2113616533939466734）
- **🔁 同文溯源**：与 `#carbon-pixel-art-of-a-cheetah-running` 同文，系同作者 @ValencianaAbel 在模型对比帖与单作展示帖中复用同一提示词。

```text
640x360 pixel art of cheetah running
```

---


<a id="carbon-pouring-beer-interactive-3d-webpage-comparison"></a>
### Pouring beer interactive 3D webpage comparison
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@HIX_AI_](https://x.com/HIX_AI_/status/2115699353675354307) · [🔗 原帖与评论区串推](https://x.com/HIX_AI_/status/2115699353675354307)
- **💡 复用看点**：倒啤酒交互式3D网页生成对比（Gemini 4 Carbon 生成）（原帖附创作者公开提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2115699353675354307）

```text
build an interactive 3D webpage where you can pour beer into a glass.
```

---


<a id="carbon-superman-multiverse-animation-comparison"></a>
### Superman multiverse animation comparison
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@Inmerson](https://x.com/Inmerson/status/2115721948886155726) · [🔗 原帖与评论区串推](https://x.com/Inmerson/status/2115721948886155726)
- **💡 复用看点**：超人多元宇宙动画对比，由 Gemini 4 Carbon 纯代码生成（原帖附创作者公开提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2115721948886155726）

```text
behold superman in continuous animation in different art style
```

---


<a id="carbon-tiny-troublemakers-benchmark-between-carbon-and-opus"></a>
### Tiny troublemakers benchmark between Carbon and Opus
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@0xPorterio](https://x.com/0xPorterio/status/2116108534051905642) · [🔗 原帖与评论区串推](https://x.com/0xPorterio/status/2116108534051905642)
- **💡 复用看点**：Carbon 与 Opus 捣蛋鬼动效对比评测（原帖附创作者公开提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2116108534051905642）

```text
9 tiny troublemakers, a dock full of tools, and one of them has to pop at the end.
```

---


<a id="carbon-monet-inspired-three-js-tetris-game-comparison"></a>
### Monet inspired Three.js Tetris game comparison
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@SimonasLTU1](https://x.com/SimonasLTU1/status/2122962883403260262) · [🔗 原帖与评论区串推](https://x.com/SimonasLTU1/status/2122962883403260262)
- **💡 复用看点**：莫奈风格Three.js俄罗斯方块对比（Gemini 4 Carbon 生成）（原帖附创作者公开提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2122962883403260262）

```text
Create me a visually stunning Three.js tetris game inspired by the art of Monet
```

---


<a id="carbon-comparison-of-3d-scenes-from-two-ai-models"></a>
### Comparison of 3D scenes from two AI models
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@notjazii](https://x.com/notjazii/status/2122974870250356881) · [🔗 原帖与评论区串推](https://x.com/notjazii/status/2122974870250356881) · [🕹️ 在线试玩](https://tests.jazii.dev)
- **💡 复用看点**：两款AI模型生成的3D 场景对比（Gemini 4 Carbon 生成）（原帖附创作者公开提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2122974870250356881）

```text
surprise me in 3d that makes me feel like you are agi model
```

---


<a id="carbon-google-earth-style-visualization-in-three-js"></a>
### Google Earth style visualization in Three.js
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@analogalok](https://x.com/analogalok/status/2123183353436475636) · [🔗 原帖与评论区串推](https://x.com/analogalok/status/2123183353436475636)
- **💡 复用看点**：Three.js 逼真地球场景渲染对比（Gemini 4 Carbon 生成）（原帖附创作者公开提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2123183353436475636）

```text
Create a very realistic high quality earth as seen from the space. camera should auto zoom in to the statue of liberty. Make sure the entire zoom is smooth, the earth, clouds, city and the statue is highly detailed and realistic. single html file. use any libs via cdn.
```

---


<a id="carbon-iced-americano-three-js-model-comparison"></a>
### Iced Americano Three.js model comparison
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@TabbitBrowser](https://x.com/TabbitBrowser/status/2123852190741856596) · [🔗 原帖与评论区串推](https://x.com/TabbitBrowser/status/2123852190741856596)
- **💡 复用看点**：冰美式咖啡Three.js模型对比（Gemini 4 Carbon 生成）（原帖附创作者公开提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2123852190741856596）

```text
One 3D iced Americano in Three.js, please.
```

---


<a id="carbon-iterative-web-page-redesign-comparison-across-models"></a>
### Iterative web page redesign comparison across models
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@designarena_ai](https://x.com/designarena_ai/status/2125322475798192177) · [🔗 原帖与评论区串推](https://x.com/designarena_ai/status/2125322475798192177)
- **💡 复用看点**：多款模型迭代优化网页界面的效果对比（Gemini 4 Carbon 生成）（原帖附创作者公开提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2125322475798192177）

```text
Make the below website look less like AI slop. Reply with only the complete HTML file.
```

---


<a id="carbon-passing-a-camera-through-snow-globe-glass"></a>
### Passing a camera through snow globe glass
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@SKYEVAL_AI](https://x.com/SKYEVAL_AI/status/2126182622577774853) · [🔗 原帖与评论区串推](https://x.com/SKYEVAL_AI/status/2126182622577774853)
- **💡 复用看点**：镜头穿过雪花球玻璃的物理效果对比（Gemini 4 Carbon 生成）（原帖附创作者公开提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2126182622577774853）

```text
Orbit a snow globe beside a warm fire, then push the camera through the glass into the winter scene inside.
```

---


<a id="carbon-thirty-second-professional-motion-graphics-animation"></a>
### Thirty-second professional motion graphics animation
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@Genysis_Ai_26](https://x.com/Genysis_Ai_26/status/2112909613788230013) · [🔗 原帖与评论区串推](https://x.com/Genysis_Ai_26/status/2112909613788230013)
- **💡 复用看点**：30秒专业动态图形动画，由 Gemini 4 Carbon 纯代码生成（原帖附创作者公开提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2112909613788230013）

```text
Create a professional motion graphics 30 seconds.
```

---


<a id="argon-pirate-ship"></a>
### Pirate ship
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@Ayu_AI_0912](https://x.com/Ayu_AI_0912/status/2110165280370647159) · [🔗 原帖与评论区串推](https://x.com/Ayu_AI_0912/status/2110165280370647159)
- **💡 复用看点**：使用 Gemini 4 Argon 生成的 Pirate ship 创意作品，作者公开了生成提示词。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110165280370647159）

```text
架空の海賊船（17世紀のガレオン船風・3本マスト・船名なし）が、

羊皮紙の図面から組み上がって夕暮れの海へ出航するアニメーションを、

Three.js のWebページとして作ってください。最後に MP4 にも書き出してください。

【形】船の寸法・部品・組み上がる順番とタイミングは、設計書（データ1つ）にまとめる。

  船体（なめらかな曲面）、肋材、甲板、船尾楼と船首楼、大砲22門と赤い砲門、

  3本のマストと帆桁、索具（縄ばしご付き）、横帆6枚＋三角帆＋斜檣帆、

  金の飾り、船尾の窓と角灯、船首像、ドクロ旗と吹き流し。

【流れ】約20秒＋ロゴ3.5秒、音つき。

  1. 羊皮紙の巻物が上から広がり、セピアの甲板平面図が現れる（方位盤・題字・封蝋つき、真上から）

  2. 図面の線が光る線として立ち上がる

  3. 竜骨 → 肋材 → 外板（下から1段ずつ張られる）→ 甲板 → 大砲 → マスト → 帆桁 → 索具 → 帆

     → 金の飾り・角灯・旗の順に組み上がる（カメラは船に寄る）

  4. 紙が消え、下から海が満ちて船が浮かぶ。夕焼けの空が現れ、カメラは引く

  5. 角灯がともり、帆が風をはらんで進み出す（波に揺れ、旗がはためく）

  6. 右舷の大砲が三発 → タイトル「海賊船」→ 最後に指定のロゴ

  音は外部素材を使わず Python で合成する（船乗りの歌・木槌・波・かもめ・大砲）。

【ページの機能】

  - 再生／一時停止、スライダーで好きな場面へ移動、今の場面名を表示、音と映像を同期

  - 自動カメラと自由カメラ（マウスで船の周りを回せる）の切り替え

  - 空は Three.js の Sky に夕焼けの色を重ね、海は Water で船を映す。光るものにはブルーム

【MP4 書き出し】

  ページに書き出しモードを付け、1920×1080 で1コマずつ画像を保存する

  （タイトルの文字も画像に描き込む）。ffmpeg で音とロゴをつないで MP4 にする。

【進め方】

  - 場面ごとに画面を見て崩れやエラーがないか確認する

  - 白飛び・暗すぎ・文字と船の重なりがあれば直してから書き出す
```

---


<a id="argon-millennium-falcon-main-hold-in-blender"></a>
### Millennium Falcon Main Hold in Blender
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@jackcheng](https://x.com/jackcheng/status/2110039909851685300) · [🔗 原帖与评论区串推](https://x.com/jackcheng/status/2110039909851685300)
- **💡 复用看点**：使用 Gemini 4 Argon 生成的 Millennium Falcon Main Hold in Blender 创意作品，作者公开了生成提示词。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110039909851685300）

```text
Create an accurate, hyper-realistic 3D model in Blender of the main hold of the Millennium Falcon as it appears in the original Star Wars trilogy.
```

---


<a id="argon-solar-system"></a>
### Solar system
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@analogalok](https://x.com/analogalok/status/2110078889859203253) · [🔗 原帖与评论区串推](https://x.com/analogalok/status/2110078889859203253)
- **💡 复用看点**：仅耗 $0.28（28.5k 输出 Token）单次生成的单 HTML 写实风格太阳系行星环绕巡礼 3D 动画，附公开提示词。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110078889859203253）

```text
create an ultra realistic high quality, real video like animation of the solar system where the camera revolves around and gives a tour. Single html file
```

---


<a id="argon-forest"></a>
### Forest
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@analogalok](https://x.com/analogalok/status/2110071798629036542) · [🔗 原帖与评论区串推](https://x.com/analogalok/status/2110071798629036542)
- **💡 复用看点**：耗资 $0.27（High 推理模式 27k Token）单文件生成的写实光影可漫游 3D 森林自然环境，附公开提示词。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110071798629036542）

```text
Create a ultra realistic, high quality forest environment that i can navigate. single html file.
```

---


<a id="comp-rubber-duck-shader-showdown"></a>
### Rubber Duck Shader Showdown
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@lemomo_ai](https://x.com/lemomo_ai/status/2127632712836190321) · [🔗 原帖与评论区串推](https://x.com/lemomo_ai/status/2127632712836190321)
- **💡 复用看点**：同一条只许手写着色器、禁止外链和外库的提示，让 Gemini 4 Neon 与另外三家 High 档模型各做一段午后橡皮鸭池塘，并排比水面和光。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2127632712836190321）

```text
做一个20秒的网页动画，午后的小水池里漂着四到六只颜色不同的橡皮小鸭子，只能用自己手写的着色器，不能联网，不能用任何外部的库、贴图和模型。
```

---


<a id="comp-trebuchet-castle-siege"></a>
### Trebuchet Castle Siege
- **适用/验证模型**：`Gemini 4 Argon / Gemini 4 Carbon / Gemini 4 Hydrogen` · **作者**：[@StatsWire](https://x.com/StatsWire/status/2121226579141386285) · [🔗 原帖与评论区串推](https://x.com/StatsWire/status/2121226579141386285)
- **💡 复用看点**：四款 Gemini 同题做可玩的 3D 中世纪投石机攻城，场上有三百到六百多块刚体石块；Carbon 写了 3049 行，是四家里最长的一份。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2121226579141386285）

```text
Build a playable 3D Medieval Trebuchet Castle Siege with 300–600+ rigid-body stone blocks.
```

---

<a id="comp-plague-doctor-mask-neon-vs-opus"></a>
### Plague Doctor Mask: Neon vs Opus
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@0xOrionVega](https://x.com/0xOrionVega/status/2126387773015810285) · [🔗 原帖与评论区串推](https://x.com/0xOrionVega/status/2126387773015810285)
- **💡 复用看点**：Neon 与 Opus 按同一张 1650 年鼠疫医生面具参考，在 Blender 里比拼皮革长喙、铜框护目镜、铆钉和帽檐的写实还原。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2126387773015810285）

```text
Model a 17th century plague doctor mask in Blender from the reference image. Leather head and hood, long stitched beak with rivets, round brass goggles with dark glass, wide brim hat with a leather band and buckle. Match the reference as closely as you can, realistic materials, studio lighting, render two angles.
```

---


<a id="comp-shanhaijing-guixu-3d-film-arena"></a>
### 山海经归墟禁地：Neon、Astra 与 Opus
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@blmario669](https://x.com/blmario669/status/2126124715924431185) · [🔗 原帖与评论区串推](https://x.com/blmario669/status/2126124715924431185)
- **💡 复用看点**：Neon、Astra 6.1 与 Opus 5.5 按同一份分镜，用代码做血月禁地里的巨角异兽短片，比雾气、鳞甲裂纹和巨物尺度。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2126124715924431185）

```text
你现在是一名顶级的 3D 技术艺术家、电影导演、视觉特效师和创意程序员。

我希望你独立创作一段以中国古籍《山海经》为灵感的电影级 3D 奇幻短片，作品名称为：

《山海经：归墟禁地》

请充分发挥你的编程、3D 建模、动画、物理模拟、材质设计、灯光和电影摄影能力，最终制作出一段真正可以播放的 3D 动画视频。

这是一项完整的视频制作任务。请直接编写代码、构建场景、实现动画并完成渲染，不要只提供创意描述、分镜文案或伪代码。

一、整体艺术方向

视觉风格：

中国《山海经》远古神话
东方克苏鲁式诡异美学
黑暗奇幻、神秘、荒凉、超现实
电影级 3D 渲染质感
中国水墨意境与写实材质结合
巨物恐惧、未知生物、远古文明遗迹

整体氛围参考高预算黑暗奇幻电影的视觉表现。

画面应当充满未知感、压迫感和神性。

不要做成卡通、二次元、低多边形游戏或者普通 3D 演示动画。

核心视觉关键词：

远古禁地、黑色群山、血色天幕、巨大异兽、扭曲鹿角、青铜祭坛、浮动符文、浓雾、深渊、诡异眼睛、非自然运动、恐怖尺度。

二、世界观与场景设计

故事发生在一个被遗忘数千年的远古世界。

这里没有现代建筑，也没有人类文明的痕迹。

天空呈现暗红与黑紫交织的颜色，一轮巨大的暗红色月亮悬挂在群山之间。

地面由黑色岩石、破碎青铜器、枯死的古树组成。

山体形状极其诡异，部分山峰仿佛某种巨大生物的脊椎。

远处存在巨大的远古石碑，上面刻着无法辨认的古老符文。

空气中漂浮着灰烬与微弱的荧光颗粒。

浓雾不断从山谷深处涌出。

整个世界仿佛已经死亡，却又隐藏着某种正在苏醒的生命。

三、核心异兽设计

请设计一只原创的《山海经》风格远古异兽。

它需要拥有令人难以理解的身体结构，但同时具有可信的生物质感。

具体要求：

身体整体类似一头巨大的远古麒麟与鹿的混合体。
身高约为周围古树的 8 至 10 倍，具有明显的巨物尺度。
身体覆盖黑色岩石状鳞甲，局部具有暗金色裂纹。
头部长有多组巨大、扭曲、不断分叉的鹿角。
鹿角形状如同枯死的树木，向天空延伸。
面部具有类似古代青铜面具的结构。
眼睛散发幽蓝色或者暗红色光芒。
身体局部漂浮着无法解释的骨骼或环状结构。
行走时，四肢运动缓慢且沉重。
每次呼吸，身体裂纹内部都会亮起微弱的光芒。

请特别重视异兽的运动方式。

它不应该像普通动物一样奔跑，而应该呈现一种不符合自然规律的诡异生命状态。

例如：

头部缓慢转动，但角的运动略微滞后。
身体保持静止时，部分鳞甲仍在轻微蠕动。
周围雾气会随着它的呼吸发生变化。
脚掌落地时，附近石块轻微震动。
眼睛突然看向镜头，制造强烈的不安感。

异兽应当具有令人敬畏的远古神性，而不是普通恐怖怪物。

四、视频分镜

视频总时长控制在 20～30 秒。

采用 16:9 横屏，优先 1920×1080，24 FPS。

镜头一：进入禁地（0～6 秒）

镜头从低空缓慢向前推进。

前方是被浓雾笼罩的黑色峡谷。

两侧耸立着巨大的怪异山峰。

地面散落青铜残骸和破碎的石碑。

远方血月若隐若现。

镜头贴近地面穿过灰烬与雾气。

突然，远处黑暗中出现两个微弱的发光点。

镜头二：异兽苏醒（6～13 秒）

镜头继续推进，远处出现一只极其巨大的异兽轮廓。

它静静站立在群山之间。

巨大的鹿角遮住部分天空。

身体上的暗金裂纹缓缓亮起。

异兽缓慢抬头。

大量雾气从它身边向四周散开。

画面要突出异兽的巨大尺度。

镜头三：远古凝视（13～20 秒）

镜头逐渐靠近异兽的头部。

异兽慢慢将头转向镜头。

原本黯淡的眼睛突然亮起。

周围悬浮的青铜符文开始旋转。

空气中的颗粒短暂静止。

地面出现细小裂纹。

此时的画面需要让观众产生一种感觉：

这个生物已经存在了数万年，而它现在发现了镜头背后的观察者。

镜头四：归墟开启（20～30 秒）

异兽低下头，朝镜头方向缓慢迈出一步。

大地发生震动。

远处山体之间出现一道巨大的红色裂隙。

裂隙内部隐约浮现更多无法辨认的巨大生物轮廓。

镜头迅速后退并缓慢升高。

最终出现宏大的远景：

一只异兽站在中央，背后是血月、深渊和无数怪异山峰。

画面逐渐陷入黑暗。

不要添加片头标题、中文字幕、水印或结尾 Logo。

五、3D 技术要求

请根据当前执行环境，自主选择最适合完成任务的实现方案。

可选技术包括：

Three.js / WebGL / WebGPU
Blender + Python
GLSL Shader
程序化几何建模
粒子系统
程序化地形生成
骨骼动画与关键帧动画
体积雾、后期处理、Bloom、景深等
FFmpeg 视频编码

如果环境支持 Blender，优先考虑 Blender 的真实三维场景与离线渲染。

如果使用 Three.js，请构建真正具有三维空间结构的场景，通过相机轨迹、模型运动、灯光和 Shader 实现动画。

技术实现需要满足：

必须包含真实的三维几何场景。
所有镜头具有连续、稳定的相机运动。
异兽至少需要头部、四肢、身体和鹿角等独立结构。
必须实现异兽动画，不允许只有静态模型。
加入动态雾气、空气颗粒和环境变化。
加入具有层次的环境光、轮廓光和局部发光效果。
使用高质量材质，尽可能体现石头、青铜、鳞甲和骨骼的差异。
尽可能使用程序化建模，减少外部素材依赖。
动画应当能够按照时间轴稳定重现。
保证最终作品能够正常播放。

不得使用单张图片的简单缩放、平移、视差效果来冒充 3D 动画。

六、视觉质量标准

请把作品当成一段概念电影预告片制作。

重点追求：

巨物尺度感
生物结构的复杂性
动作的真实重量感
具有电影感的镜头运动
精细的光影层次
神秘且不安的环境氛围
极强的东方远古神话辨识度

色彩控制在黑色、暗红色、青铜金和少量幽蓝色之间。

避免过度鲜艳、塑料材质、廉价粒子特效、突兀的模型穿插和机械式运动。

当性能与质量发生冲突时，可以降低渲染分辨率或使用更高效的渲染方案，但需要尽量保留整体美术表现。

七、音效

如果具备音频制作能力，请加入：

低沉的环境轰鸣
遥远的风声
远古生物的呼吸声
巨兽脚步引起的低频震动
山体开裂的声音

不要使用现代电子舞曲、解说人声或流行音乐。

如果音频能力不足，可以优先完成无声视频，不要因此影响视频制作。

八、最终交付要求

请自主完成整个制作流程：

检查当前环境可用的 3D 渲染、浏览器和视频编码工具。
制定技术实现方案。
编写完整、可运行的源代码。
创建场景与异兽模型。
实现动画、灯光、摄影机和视觉特效。
实际运行程序并渲染视频。
检查输出文件是否能够正常播放。
提供最终 MP4 视频，以及完整源代码和必要的运行说明。

如果无法直接导出 MP4，至少提供可运行的 3D 动画项目，并说明实际验证过的运行方式。

请不要在完成代码后直接结束任务。

你的最终目标是交付一段真正完成制作、能够观看的《山海经》3D 奇幻短片。

现在开始执行，尽可能独立完成，不需要反复向我确认普通的技术选择。
```

---


<a id="comp-carp-leaping-dragon-gate-3d-arena"></a>
### 鲤鱼跃龙门：Opus、Neon 与 Sol
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@xxuln1](https://x.com/xxuln1/status/2126934530116477244) · [🔗 原帖与评论区串推](https://x.com/xxuln1/status/2126934530116477244)
- **💡 复用看点**：Opus 5.5、Neon、Sol 与 Muse 只用单文件 Three.js 做《鲤鱼跃龙门》，比水面、跃起轨迹和自动循环。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2126934530116477244）

```text
仅用 three.js，写出单文件 index.html 的 3D 交互场景「鲤鱼跃龙门」，直接输出完整可运行代码，不得使用任何其他库或外部模型/贴图资源，默认自动循环跃龙门成功，禁止测试，一次性生成
```

---


<a id="comp-cutaway-espresso-machine-neon-vs-opus"></a>
### Cutaway Espresso Machine: Neon vs Opus
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@aijoey](https://x.com/aijoey/status/2127076289823813762) · [🔗 原帖与评论区串推](https://x.com/aijoey/status/2127076289823813762)
- **💡 复用看点**：Neon 与 Opus 5.5 同题用 Three.js 做可玩的博物馆级透明剖视意式咖啡机和微型吧台，机器内部的管路和机构才是主角。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2127076289823813762）

```text
Build a playable, museum grade transparent cutaway espresso machine & micro bar in Three.js where the coffee shop is secondary to the working engineering inside the machine.
```

---


<a id="comp-havoc-in-heaven-code-film-4-models"></a>
### 大闹天宫纯代码四模对决
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@xsj0413](https://x.com/xsj0413/status/2126898164896850228) · [🔗 原帖与评论区串推](https://x.com/xsj0413/status/2126898164896850228)
- **💡 复用看点**：Neon、Astra、Opus 5.5 与 Sonnet 各用纯代码一次直出 60 秒《大闹天宫》，画面、配乐和卡点全部自己写，禁止图像和视频生成模型。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2126898164896850228）

```text
完全用代码制作一段60秒的《大闹天宫》动画视频。先了解大闹天宫的故事，再据此创作。要求人物精致，背景精致美丽，动作流畅，特效充足，感情细腻，音乐卡点准确。可用Python、Motion Canvas、Three.js、Blender等工具，禁止使用任何视频生成模型和图片生成模型。不得使用本机已有的任何视频制作技能和模板，全凭你自己的能力。同级目录里其他模型的作品不要看。做完写汇报：用了哪些工具、库、素材（含来源和许可）
```

---

<a id="carbon-running-t-rex-in-three-js-model-comparison"></a>
### Running T-rex in Three.js model comparison
- **适用/验证模型**：`Gemini 4 Carbon` · **发帖人**：[@ValencianaAbel](https://x.com/ValencianaAbel/status/2115918611676041698) · [🔗 原帖与评论区串推](https://x.com/ValencianaAbel/status/2115918611676041698)
- **💡 复用看点**：Gemini 4 Carbon 与 Opus 5.5 基于同一单行提示词 `running T-rex in Three.js` 的奔跑霸王龙模型对比。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2115918611676041698）

```text
running T-rex in Three.js
```

---

<a id="carbon-a-full-interactive-car-configurator"></a>
### A full interactive car configurator
- **适用/验证模型**：`Gemini 4 Carbon` · **发帖人**：[@k2sbhai](https://x.com/k2sbhai/status/2113293118695256514) · [🔗 原帖与评论区串推](https://x.com/k2sbhai/status/2113293118695256514)
- **💡 复用看点**：Gemini 4 Carbon 基于单行提示词 `build a BMW m5 using three.js` 生成的交互式 3D 宝马 M5 汽车配置器展示。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2113293118695256514）

```text
build a BMW m5 using three.js
```

---

<a id="comp-sunlight-beam-to-voyager1-code-film-comparison"></a>
### Code-only solar beam film: Neon vs MiniMax M4
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@BreezeOg1](https://x.com/BreezeOg1/status/2129615535574802929) · [🔗 原帖与评论区串推](https://x.com/BreezeOg1/status/2129615535574802929)
- **💡 复用看点**：零外部贴图与模型、配 NASA 公有领域深空电磁录音的纯代码一镜到底太空短片对比（Gemini 4 Neon vs MiniMax M4）：镜头骑乘一束阳光从太阳日冕出发穿越太阳系各大行星直抵距地球一光日外的旅行者一号。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：Grok X 实时检索存证 newly_discovered_dec07_x.json（status/2129615535574802929）

```text
one continuous camera riding a beam of sunlight from the Sun, through the solar system, to Voyager 1, one light-day from Earth.
```

---

<a id="neon-yonkers-mech-stomps-across-nyc-neon-osm"></a>
### Yonkers mech stomps across New York, Neon take
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@simonw](https://x.com/simonw/status/2123305792854217049) · [🔗 原帖与评论区串推](https://x.com/simonw/status/2123305792854217049)
- **💡 复用看点**：Simon Willison 经典测试的 Gemini 4 Neon 版本：调用 OpenStreetMap 真实地理边界数据在 Three.js 中让纽约扬克斯（Yonkers）拔地变形为巨型机甲并迈步横跨曼哈顿、皇后区与布鲁克林。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 motionvideohq/awesome-gemini-4-neon-motion-design（status/2123305792854217049）

```text
Make a three js animation where yonkers stands up as a big mech (cool stand up motion) and stomps around manhattan and queens and Brooklyn, use openstreetmap mapping data
```

---

<a id="neon-pelican-rides-red-bicycle-with-bell-threejs"></a>
### Pelican rides a red bicycle with a bell
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@IshanJX](https://x.com/IshanJX/status/2123245967256486182) · [🔗 原帖与评论区串推](https://x.com/IshanJX/status/2123245967256486182)
- **💡 复用看点**：由 Gemini 4 Neon 在 Three.js 中生成的骑红色带车铃自行车的趣味鹈鹕立体循环动画。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 motionvideohq/awesome-gemini-4-neon-motion-design（status/2123245967256486182）

```text
Make An SVG Of A Pelican Riding A Bicycle In Three.js
```

---

<a id="neon-pelican-cycling-seaside-boardwalk-threejs"></a>
### Pelican cycling a seaside boardwalk
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@zhang_baoqing](https://x.com/zhang_baoqing/status/2123165046276760028) · [🔗 原帖与评论区串推](https://x.com/zhang_baoqing/status/2123165046276760028)
- **💡 复用看点**：仅用「鹈鹕骑车用Three.js实现」十个字提示词，由 Gemini 4 Neon 生成的海滨木栈道棕榈树阳光场景下鹈鹕蹬车三维互动页面。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 motionvideohq/awesome-gemini-4-neon-motion-design（status/2123165046276760028）

```text
鹈鹕骑车用Three.js实现
```

---

<a id="comp-glass-tank-water-caustics-carbon-vs-opus"></a>
### Claude Opus vs Gemini Carbon water physics simulation
- **适用/验证模型**：`Gemini 4 Carbon` · **发帖人**：[@askKlaus](https://x.com/askKlaus/status/2127793513420951788) · [🔗 原帖与评论区串推](https://x.com/askKlaus/status/2127793513420951788)
- **💡 复用看点**：同题单文件 Three.js 玻璃水箱金属球落水物理与焦散对比（Gemini 4 Carbon High 耗时 27 分钟/$4.70 vs Claude Opus 5.5 Max），支持波高与水体清澈度滑块实时调节。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-carbon（status/2127793513420951788）

```text
build a single-file html page with three.js: a glass tank of water with waves, reflections and light caustics on the floor. a metal ball drops in, splashes, ripples spread, and it bobs on the surface. add sliders for wave height and water clarity. no external assets.
```

---

<a id="comp-rainy-night-venice-canal-blender-carbon-vs-neon"></a>
### Comparison of rainy night Venice rendered in Blender
- **适用/验证模型**：`Gemini 4 Carbon / Gemini 4 Neon` · **发帖人**：[@mizugame_22](https://x.com/mizugame_22/status/2126657872981549292) · [🔗 原帖与评论区串推](https://x.com/mizugame_22/status/2126657872981549292)
- **💡 复用看点**：在 Antigravity 中分别用 Gemini 4 Carbon（High）与 Gemini 4 Neon（xHigh）历经 18 轮视觉自检驱动 Blender 渲染的雨夜威尼斯窄运河写实度同题对比，街灯倒影、湿石砖与合成雨声均由脚本自动编排。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-carbon（status/2126657872981549292）

```text
街灯の灯る雨の夜の、ヴェネツィアの細い運河を、写真と見まがうほど写実的に。
```

---

<a id="comp-grumpy-old-gnome-four-ai-interpretations"></a>
### Four AI interpretations of a grumpy old gnome
- **适用/验证模型**：`Gemini 4 Carbon` · **发帖人**：[@kinderlayer](https://x.com/kinderlayer/status/2128089752263885197) · [🔗 原帖与评论区串推](https://x.com/kinderlayer/status/2128089752263885197)
- **💡 复用看点**：四款模型（Gemini 4 Carbon、Claude Fable 5.2、GPT-6.2 Astra、Tripo）同题无修改直出「紧握发光蓝药水、披挂旧皮革与挂饰的暴躁老地精」三维角色造型对比。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-carbon（status/2128089752263885197）

```text
a grumpy old gnome clutching a glowing blue potion, buried in trinkets and worn leather.
```

---

<a id="comp-red-car-on-ferry-floodgate-water-comparison"></a>
### A red car on a ferry in Three.js
- **适用/验证模型**：`Gemini 4 Carbon` · **发帖人**：[@kaji0x](https://x.com/kaji0x/status/2128163524979405177) · [🔗 原帖与评论区串推](https://x.com/kaji0x/status/2128163524979405177)
- **💡 复用看点**：Gemini 4 Carbon、Claude Opus 5.5 与 GPT-6.2 Astra 同题 Three.js 渡轮载红车开闸泄洪流体物理动画对比，重点考察船体浮力晃动与涌浪水体表现。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-carbon（status/2128163524979405177）

```text
put a red car on a ferry, then open the floodgate.
```

---

<a id="comp-cinematic-camera-lens-film-three-gemini-models"></a>
### Cinematic camera lens film generated by three models
- **适用/验证模型**：`Gemini 4 Neon / Gemini 4 Carbon / Gemini 4 Hydrogen` · **发帖人**：[@karankendre](https://x.com/karankendre/status/2126591745131786427) · [🔗 原帖与评论区串推](https://x.com/karankendre/status/2126591745131786427)
- **💡 复用看点**：使用同一句提示词让 Gemini 4 Neon、Carbon 与 Hydrogen 各自生成光学相机镜头电影质感宣传短片，直观展现三档模型在镜片镀膜反光与运镜节奏上的审美差异。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-carbon（status/2126591745131786427）

```text
make a cinematic film for a camera lens
```

---

<a id="comp-claymation-snowball-fight-auto-play-comparison"></a>
### Claymation snowball fight comparison between two AI models
- **适用/验证模型**：`Gemini 4 Carbon / Gemini 4 Neon` · **发帖人**：[@JamesMalsawm](https://x.com/JamesMalsawm/status/2126866237133087029) · [🔗 原帖与评论区串推](https://x.com/JamesMalsawm/status/2126866237133087029)
- **💡 复用看点**：同题单句提示词对比生成「自动进行的黏土定格风打雪仗」趣味场景（对比 Gemini 4 Carbon/Neon 与 GPT-6.2 Astra 的黏土材质肌理、抛雪球轨迹与单次成本）。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-carbon（status/2126866237133087029）

```text
a snowball fight that plays itself, in claymation.
```

---

<a id="neon-pelican-riding-bicycle-3d-interactive-tspy"></a>
### A pelican riding a bicycle in Three.js
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@tspy](https://x.com/tspy/status/2123222507977375770) · [🔗 原帖与评论区串推](https://x.com/tspy/status/2123222507977375770)
- **💡 复用看点**：使用 Gemini 4 Neon Extra 直出单文件可运行 HTML 的 Three.js「骑自行车的鹈鹕」3D 互动网页场景，支持鼠标环绕观察踩踏动态。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-neon（status/2123222507977375770）

```text
使用 Three.js 创作一个“一只正在骑自行车的鹈鹕”的3D互动网页场景，直接输出完整可运行的单文件HTML代码。
```

---

<a id="comp-dusk-volcanic-island-eruption-threejs-remotion"></a>
### Volcanic island eruption simulation comparison
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@BreezeOg1](https://x.com/BreezeOg1/status/2125132741427507214) · [🔗 原帖与评论区串推](https://x.com/BreezeOg1/status/2125132741427507214)
- **💡 复用看点**：Gemini 4 Neon 与 Claude Opus 5.5 同题使用 Three.js + Remotion 渲染 1080×1920 竖屏黄昏火山岛震动喷发、熔岩喷泉、抛射火山弹与火山灰云柱的对比实测。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-neon（status/2125132741427507214）

```text
Render a 3-second, 1080x1920, 30 fps three.js + Remotion video of a dusk volcanic island that rumbles, then erupts with a lava fountain, glowing bombs, lava rivers and a rising ash plume, ending on a soft hold, saved as out/volcano.mp4.
```

---

<a id="comp-playable-3d-gta6-police-chase-neon-vs-opus"></a>
### Playable 3D police chase game comparison
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@fekdaoui](https://x.com/fekdaoui/status/2125247620667105761) · [🔗 原帖与评论区串推](https://x.com/fekdaoui/status/2125247620667105761)
- **💡 复用看点**：Gemini 4 Neon 与 Claude Opus 5.5 同题单文件 HTML 构建可玩 3D 警匪追逐竞速游戏对比：Neon 用时 10 分 34 秒输出 4,096 行完整都市追逃玩法。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-neon（status/2125247620667105761）

```text
build a playable 3D GTA VI police chase in one HTML file
```

---

<a id="comp-2006-snow-day-bedroom-3d-scene-comparison"></a>
### Snow day bedroom scene comparison
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@0xOrionVega](https://x.com/0xOrionVega/status/2126033985226805250) · [🔗 原帖与评论区串推](https://x.com/0xOrionVega/status/2126033985226805250)
- **💡 复用看点**：以四词短提示「2006 年雪休日的我的卧室」对比 Gemini 4 Neon 与 Claude Opus 5.6 的怀旧叙事空间构建力：两者均自发生成圈出停课日期的挂历、蜷睡猫咪与正在运行平台游戏的 CRT 电视。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-neon（status/2126033985226805250）

```text
my bedroom on a 2006 snow day.
```

---

<a id="comp-15s-motion-designer-resume-showreel-neon-vs-opus"></a>
### Motion design comparison between two AI models
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@sunset_evm](https://x.com/sunset_evm/status/2126251647969960307) · [🔗 原帖与评论区串推](https://x.com/sunset_evm/status/2126251647969960307)
- **💡 复用看点**：Gemini 4 Neon 与 Claude Opus 5.5 同题纯代码生成 15 秒个人简历级动态图形代表作（Showreel）并排对比，展示高密度几何转场与动态字体节奏。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-neon（status/2126251647969960307）

```text
make a dynamic 15-second motion graphics video that shows what an incredible motion designer you are, like it's your showreel for a résumé. go all out
```

---

<a id="comp-four-ais-two-word-build-an-engine"></a>
### Four AI engines generated from same prompt
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@kinderlayer](https://x.com/kinderlayer/status/2126996434817781889) · [🔗 原帖与评论区串推](https://x.com/kinderlayer/status/2126996434817781889)
- **💡 复用看点**：仅用三个英文单词（build an engine）横向测试 Gemini 4 Neon、Claude Fable 5.2、GPT-6.2 Astra 与 Grok 4.7 在无约束条件下的发动机机构构型选择与三维机械细节表现。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-neon（status/2126996434817781889）

```text
build an engine
```

---

<a id="comp-remotion-hydraulic-press-crushing-eight-objects"></a>
### Hydraulic press crushing objects comparison
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@BreezeOg1](https://x.com/BreezeOg1/status/2127641470416900532) · [🔗 原帖与评论区串推](https://x.com/BreezeOg1/status/2127641470416900532)
- **💡 复用看点**：对比 Gemini 4 Neon（Antigravity）与 Claude Opus 5.5 使用 Remotion 编写慢镜头液压机连续压碎八种材质物体、唯独钻石毫发无损并崩裂压板的物理动画表现。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-neon（status/2127641470416900532）

```text
Remotion hydraulic press crushes eight objects in slow motion; the diamond survives and cracks the plate.
```

---

<a id="comp-sacred-tree-3d-browser-scenes-four-models"></a>
### Sacred tree 3D scenes across four AI models
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@0xLupenn](https://x.com/0xLupenn/status/2128279176188772795) · [🔗 原帖与评论区串推](https://x.com/0xLupenn/status/2128279176188772795)
- **💡 复用看点**：同题极简提示词「Sacred Tree」横向对比 Gemini 4 Neon、Claude Fable 5.2、Opus 5.5 与 Sonnet 5.5 在浏览器中零外部资产生成的实时三维神树奇观（Neon 构建出环绕悬浮石球的水晶神树与水面光影）。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-neon（status/2128279176188772795）

```text
Sacred Tree
```

---

<a id="comp-christmas-snow-globe-single-html-neon-vs-opus"></a>
### Comparison of Christmas snow globes built in HTML
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@hypeorhelp](https://x.com/hypeorhelp/status/2128528967665688620) · [🔗 原帖与评论区串推](https://x.com/hypeorhelp/status/2128528967665688620)
- **💡 复用看点**：Gemini 4 Neon 与 Claude Opus 5.5 首轮零修改单文件 HTML 构建「可摇晃圣诞水晶雪花球」对比：Neon 生成 3 座小屋、6 棵松树、雪人街灯及 1,500 片醒目大雪花，支持鼠标与空格键摇晃起旋风后自然沉降。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-neon（status/2128528967665688620）

```text
build a Christmas snow globe in one HTML file
```

---

<a id="comp-robotic-human-heart-threejs-three-models"></a>
### A robotic human heart built in Three.js
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@aimorebou](https://x.com/aimorebou/status/2128582770255429801) · [🔗 原帖与评论区串推](https://x.com/aimorebou/status/2128582770255429801)
- **💡 复用看点**：三款模型（Gemini 4 Neon、Claude Fable 5.2、Claude Opus 5.5）同题在 Three.js 中构建「机械人类心脏」对比：Neon 重点刻画腔体内部精密发光电路与搏动机构展开过程。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-neon（status/2128582770255429801）

```text
build a robotic human heart in Three.js
```

---

<a id="comp-storm-lighthouse-svg-hydrogen-vs-neon"></a>
### Storm Lighthouse SVG: Hydrogen vs Neon
- **适用/验证模型**：`Gemini 4 Hydrogen / Gemini 4 Neon` · **发帖人**：[@sergeo_n](https://x.com/sergeo_n/status/2125606026011365475) · [🔗 原帖与评论区串推](https://x.com/sergeo_n/status/2125606026011365475)
- **💡 复用看点**：Hydrogen 与 Neon 用纯代码各做一座暴风雨灯塔的 SVG 循环，海浪在涌、光束在转，耗时和价格几乎一样。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2125606026011365475）

```text
An animated SVG of a lighthouse in a storm, waves moving, light rotating.
```

---

<a id="comp-hydrogen-neon"></a>
### 悬索桥：Hydrogen 对 Neon
- **适用/验证模型**：`Gemini 4 Hydrogen / Gemini 4 Neon` · **发帖人**：[@sergeo_n](https://x.com/sergeo_n/status/2125963571548828025) · [🔗 原帖与评论区串推](https://x.com/sergeo_n/status/2125963571548828025)
- **💡 复用看点**：同一条纯 Three.js、不用技能的提示词上下分屏：跨海悬索桥从日落驶入夜晚，上面是耗时 13 分钟的 Neon，下面是 11 分钟的 Hydrogen，Hydrogen 的海面会真正起伏流动。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2125963571548828025）

```text
a cinematic 3D suspension bridge over an ocean strait,
30 seconds, sunset into night, live traffic, moving water.
```

---

<a id="carbon-four-model-comparison-of-three-js-humpback-whale-breach"></a>
### Four model comparison of Three.js humpback whale breach
- **适用/验证模型**：`Gemini 4 Carbon / Gemini 4 Hydrogen` · **发帖人**：[@teddyaisi](https://x.com/teddyaisi/status/2122544449968373997) · [🔗 原帖与评论区串推](https://x.com/teddyaisi/status/2122544449968373997)
- **💡 复用看点**：四款模型生成Three.js座头鲸跃水对比（Gemini 4 Carbon 生成）。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2122544449968373997）

```text
Build a 20-second Three.js humpback whale breach off Icelandic basalt stacks, from bursting out of the swell and rolling mid-air to a broadside slam and final tail lift.
```

---

<a id="carbon-interactive-svg-of-a-juggling-biking-lion"></a>
### Interactive SVG of a juggling biking lion
- **适用/验证模型**：`Gemini 4 Carbon / Gemini 4 Hydrogen` · **发帖人**：[@SahilPanhotra](https://x.com/SahilPanhotra/status/2120978349967458704) · [🔗 原帖与评论区串推](https://x.com/SahilPanhotra/status/2120978349967458704)
- **💡 复用看点**：骑车杂耍狮子交互式SVG对比（Gemini 4 Carbon 生成）。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2120978349967458704）

```text
lion biking, juggling across 4 seasons + web audio sfx.
```

---

<a id="carbon-lava-flow-comparison-in-three-js-across-models"></a>
### Lava flow comparison in Three.js across models
- **适用/验证模型**：`Gemini 4 Carbon / Gemini 4 Argon / Gemini 4 Hydrogen` · **发帖人**：[@teddyaisi](https://x.com/teddyaisi/status/2121977175612219870) · [🔗 原帖与评论区串推](https://x.com/teddyaisi/status/2121977175612219870)
- **💡 复用看点**：多模型 Three.js 熔岩流动效果对比（Gemini 4 Carbon 生成）。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2121977175612219870）

```text
thick lava swells, splits its dark crust and folds down rock steps in a violet basalt gorge at twilight.
```

---

<a id="comp-horse-galloping-through-water"></a>
### Horse Galloping Through Water
- **适用/验证模型**：`Gemini 4 Carbon / Gemini 4 Hydrogen` · **发帖人**：[@SamgreyAi](https://x.com/SamgreyAi/status/2122440859891409372) · [🔗 原帖与评论区串推](https://x.com/SamgreyAi/status/2122440859891409372)
- **💡 复用看点**：同一提示下的踏水奔马对照：Carbon 给出暖色日落峡谷和电影感的平滑马匹，Hydrogen 交回一只像从 Minecraft 逃出来的黑色体素马。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2122440859891409372）

```text
a horse galloping through water.
```

---

<a id="comp-image-to-threejs-3d-model-neon-vs-astra63"></a>
### GPT-6.3 Astra vs Neon three.js model
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@_maogeng](https://x.com/_maogeng/status/2131737478881284349) · [🔗 原帖与评论区串推](https://x.com/_maogeng/status/2131737478881284349)
- **💡 复用看点**：使用同一句日语提示词测试「根据给定参考图编写可运行 Three.js 三维模型」的跨模型单轮还原表现（对比 Gemini 4 Neon 与 GPT-6.3 Astra）。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：Grok X 实时检索存证 newly_discovered_dec12_x.json（status/2131737478881284349）

```text
与えられた画像を元にthree.jsで動作する３Dモデルを作って
```

---

<a id="comp-victorian-brass-clockwork-orrery-webgpu-tsl"></a>
### Comparison of models building a brass clockwork orrery
- **适用/验证模型**：`Gemini 4 Neon / Gemini 4 Carbon` · **发帖人**：[@teddyaisi](https://x.com/teddyaisi/status/2129068450081292694) · [🔗 原帖与评论区串推](https://x.com/teddyaisi/status/2129068450081292694)
- **💡 复用看点**：四款旗舰模型（Gemini 4 Neon $11.27 / Carbon $11.84 / Claude Opus 5.5 $41.57 / GPT-6.2 Astra $19.05）经 3 轮视觉反馈使用 Three.js WebGPU 与 TSL 着色语言构建「午夜雷雨维多利亚天文台内的写实黄铜发条太阳系仪」巅峰对决。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-carbon（status/2129068450081292694）

```text
build a photorealistic brass clockwork orrery inside a Victorian observatory during a midnight thunderstorm using Three.js WebGPU and TSL.
```

---

<a id="comp-rainy-ramen-alley-from-scratch-3dgs-bayer-dither"></a>
### Model comparison generating 3D Gaussian splatting diorama
- **适用/验证模型**：`Gemini 4 Neon / Gemini 4 Carbon` · **发帖人**：[@teddyaisi](https://x.com/teddyaisi/status/2129454770297688133) · [🔗 原帖与评论区串推](https://x.com/teddyaisi/status/2129454770297688133)
- **💡 复用看点**：零网格、零 `.ply` 扫描文件与零外部贴图条件下，同题对比 Gemini 4 Neon、Carbon、Claude Opus 5.5 与 GPT-6.2 Astra 从零手写实时 3D 高斯泼溅（15 万–36 万颗程序化高斯点）叠加 400×400 拜耳抖动像素风渲染「雨夜拉面小巷微缩景箱」。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-carbon（status/2129454770297688133）

```text
Build a rainy ramen alley diorama using real-time 3D Gaussian Splatting from scratch + 400x400 Bayer-dithered pixel art.

No 3D meshes, no .ply scans, no textures. 
150k-360k procedural splats each.
```

---

<a id="comp-snowy-midnight-japanese-onsen-from-scratch-3dgs"></a>
### Snowy midnight Japanese onsen diorama in Three.js
- **适用/验证模型**：`Gemini 4 Neon / Gemini 4 Carbon` · **发帖人**：[@lomdaso](https://x.com/lomdaso/status/2129698429505056914) · [🔗 原帖与评论区串推](https://x.com/lomdaso/status/2129698429505056914)
- **💡 复用看点**：同题对比 Gemini 4 Neon、Gemini 4 Carbon、Claude Opus 5.5 与 GPT-6.2 Astra 在 Three.js 中从零编写 3D 高斯泼溅（3D Gaussian Splatting）渲染引擎构建「雪夜日式露天温泉立体景箱」的热气光晕与积雪质感。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-carbon（status/2129698429505056914）

```text
Build a snowy midnight Japanese onsen diorama in Three.js using a from-scratch 3D Gaussian Splatting engine.
```

---

<a id="comp-ramen-shop-3d-diorama-four-models-comparison"></a>
### Ramen shop generation comparison across four models
- **适用/验证模型**：`Gemini 4 Neon / Gemini 4 Carbon` · **发帖人**：[@BilalGreyrat](https://x.com/BilalGreyrat/status/2129764254542876899) · [🔗 原帖与评论区串推](https://x.com/BilalGreyrat/status/2129764254542876899)
- **💡 复用看点**：仅用四词极简指令（Generate a ramen shop）横向对比 Gemini 4 Neon、Gemini 4 Carbon、Claude Opus 5.5 与 GPT-6.2 Astra 自发设计的日式拉面店暖帘吧台、汤锅蒸汽与夜景灯光细节。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-carbon（status/2129764254542876899）

```text
Generate a ramen shop
```

---

<a id="hydrogen-coastal-road-pelican-cycling-threejs-aki"></a>
### A pelican riding a bicycle along the coast
- **适用/验证模型**：`Gemini 4 Hydrogen` · **发帖人**：[@Aki_LIG](https://x.com/Aki_LIG/status/2121960943361896596) · [🔗 原帖与评论区串推](https://x.com/Aki_LIG/status/2121960943361896596)
- **💡 复用看点**：日本创作者使用 Gemini 4 Hydrogen 生成的高完成度海岸公路鹈鹕骑行 Three.js 交互场景：双脚精准踩踏带动车轮旋转、双翼握把控向，配备海浪自然光影与自由视角交互。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2121960943361896596）

```text
Three.jsを使って3Dシーンを作成：ペリカンが自転車に乗って海岸沿いの道路を進む。 ペリカンが本当に自転車に乗って、両足でペダルを漕ぎ、翼でハンドルを操り、車輪が漕ぐのに合わせて回転する。動作は自然で滑らか。 シーンは生き生きとして詳細豊かで、自然環境、動的効果、光影、インタラクティブ機能を備える。 あなたの3Dモデリング、アニメーション、ビジュアルデザインの能力を最大限に発揮して、洗練された、すぐに実行可能なウェブ作品を完成させて。
```

---

<a id="hydrogen-space-earth-zoom-to-statue-of-liberty-html"></a>
### Earth zoom in to Statue of Liberty animation
- **适用/验证模型**：`Gemini 4 Hydrogen` · **发帖人**：[@analogalok](https://x.com/analogalok/status/2120970144885456948) · [🔗 原帖与评论区串推](https://x.com/analogalok/status/2120970144885456948)
- **💡 复用看点**：由 Gemini 4 Hydrogen 单文件 HTML 一击生成的跨尺度空间变焦动画：镜头从外太空高细节云层地球平滑连续推近，穿过大气层与纽约曼哈顿天际线直抵自由女神像。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2120970144885456948）

```text
Create a very realistic high quality earth as seen from the space. camea should auto zoom in to the statue of liberty. Make sure the entire zoom is smooth, the earth, clouds, city and the statue is highly detailed and realistic. single html
```

---

<a id="hydrogen-hydrogen-xhigh-3d-pelican-riding-bicycle"></a>
### A pelican riding a bicycle in 3D
- **适用/验证模型**：`Gemini 4 Hydrogen` · **发帖人**：[@Shohank9n1](https://x.com/Shohank9n1/status/2121089280583901375) · [🔗 原帖与评论区串推](https://x.com/Shohank9n1/status/2121089280583901375)
- **💡 复用看点**：开启 xHigh 推理档位后由 Gemini 4 Hydrogen 单句指令生成的三维鹈鹕骑自行车动画基准测试场景。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2121089280583901375）

```text
A 3D animated scene of a pelican riding a bicycle.
```

---

<a id="comp-dc-electric-motor-magnetic-field-electrons-html"></a>
### Comparing AI models for an electric motor simulation
- **适用/验证模型**：`Gemini 4 Hydrogen` · **发帖人**：[@analogalok](https://x.com/analogalok/status/2122221106304352257) · [🔗 原帖与评论区串推](https://x.com/analogalok/status/2122221106304352257)
- **💡 复用看点**：同题单文件 HTML 构建「直流电动机工作原理、磁感线与电子流向逼真三维教学动画」三方对比（Gemini 4 Hydrogen vs Qwen 4 Max vs Qwen 3.8 Max）：Hydrogen 凭借弧形马蹄磁铁、精密换向器与清爽分步物理标注获评最佳三维清晰度。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2122221106304352257）

```text
create a very realistic animation of how an electric motor works showing everything clearly even the magnetic field, electrons etc. single html file. use any libs via cdn
```

---

<a id="comp-one-shot-single-html-minecraft-hydrogen-fable-qwen"></a>
### Comparison of models building Minecraft from code
- **适用/验证模型**：`Gemini 4 Hydrogen` · **发帖人**：[@x_Kuro_](https://x.com/x_Kuro_/status/2122345434567905500) · [🔗 原帖与评论区串推](https://x.com/x_Kuro_/status/2122345434567905500)
- **💡 复用看点**：零修改首轮直出单文件 HTML 版《Minecraft》方块世界三模型对比（Gemini 4 Hydrogen vs Claude Fable 5.2 vs Qwen 4 Max），检验程序化地形纹理采样方向与第一人称方块交互稳定性。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2122345434567905500）

```text
build Minecraft in a single HTML file. one shot, no edits
```

---

<a id="comp-pelican-riding-zebra-riding-horse-svg-stack"></a>
### Comparing four AI models creating an animated SVG
- **适用/验证模型**：`Gemini 4 Hydrogen` · **发帖人**：[@RezAIT00](https://x.com/RezAIT00/status/2122353119749361808) · [🔗 原帖与评论区串推](https://x.com/RezAIT00/status/2122353119749361808)
- **💡 复用看点**：极具空间叠罗汉趣味的多模型同题 SVG 盲测：绘制「一只鹈鹕骑在斑马背上，而斑马又骑在奔马背上」的三层复合运动矢量动画（对比 Gemini 4 Hydrogen、Claude Fable 5.2、GPT Astra 与 Qwen 4 Max）。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2122353119749361808）

```text
an animated SVG of a pelican riding a zebra riding a horse
```

---

<a id="comp-giant-roc-spreading-wings-3d-mobile-threejs"></a>
### Three.js 3D roc animation comparison
- **适用/验证模型**：`Gemini 4 Hydrogen` · **发帖人**：[@vincent_ddup](https://x.com/vincent_ddup/status/2122941884192407650) · [🔗 原帖与评论区串推](https://x.com/vincent_ddup/status/2122941884192407650)
- **💡 复用看点**：使用同一句简洁中文指令对比 Gemini 4 Hydrogen 与 GPT-6.2 Astra 设计适配移动端触屏视角的 Three.js「大鹏展翅」三维羽翼扇动场景。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2122941884192407650）

```text
给我用 three.js 设计一个大鹏展翅的 3D 动画。并适配手机版本。
```

---

<a id="comp-ghibli-golden-hour-girl-and-cat-tandem-bike-svg"></a>
### Ghibli style tandem ride SVG generation comparison
- **适用/验证模型**：`Gemini 4 Hydrogen` · **发帖人**：[@marcthecreatorr](https://x.com/marcthecreatorr/status/2120956699951628637) · [🔗 原帖与评论区串推](https://x.com/marcthecreatorr/status/2120956699951628637)
- **💡 复用看点**：同题生成「吉卜力夕阳金光下少女与猫咪共骑双人自行车」动态 SVG 速度与成本实测：Gemini 4 Hydrogen 仅耗时 15 分钟、花费 $0.90（对比 Claude Opus 5.5 耗时 1 小时、$18）。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2120956699951628637）

```text
create an SVG of a girl and her cat on joined bikes, golden hour, ghibli style
```

---

<a id="comp-shakeable-interactive-snow-globe-hydrogen-comparison"></a>
### Shakeable interactive snow globe generated by AI models
- **适用/验证模型**：`Gemini 4 Hydrogen` · **发帖人**：[@PokeBenchTV](https://x.com/PokeBenchTV/status/2121108468484460948) · [🔗 原帖与评论区串推](https://x.com/PokeBenchTV/status/2121108468484460948)
- **💡 复用看点**：同题构建「可摇晃交互式桌面水晶雪花球」跨模型对比：Gemini 4 Hydrogen 以极高响应速度率先完成可摇晃飘雪闭环，留出充裕时间进行多轮细节精修。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2121108468484460948）

```text
Build a snow globe you can shake.
```

---

<a id="comp-multi-art-style-running-cat-stop-motion-comparison"></a>
### Multi-style running cat stop motion comparison
- **适用/验证模型**：`Gemini 4 Hydrogen` · **发帖人**：[@TypingMindApp](https://x.com/TypingMindApp/status/2121228272495419480) · [🔗 原帖与评论区串推](https://x.com/TypingMindApp/status/2121228272495419480)
- **💡 复用看点**：四款模型（Gemini 4 Hydrogen、Claude Opus 5.5、Sonnet 5.5、GPT-6.1 Sol）同题挑战「每一帧采用不同美术画风绘制原地奔跑猫咪定格动画」，Hydrogen 以 $0.90 超低成本逼近旗舰表现。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2121228272495419480）

```text
stop motion of a cat running in place, every frame drawn in a different art style
```

---

<a id="comp-rainy-city-street-at-night-webpage-hydrogen-vs-grok"></a>
### A rainy city street web page comparison
- **适用/验证模型**：`Gemini 4 Hydrogen` · **发帖人**：[@aapakari](https://x.com/aapakari/status/2124623671562273248) · [🔗 原帖与评论区串推](https://x.com/aapakari/status/2124623671562273248)
- **💡 复用看点**：单句主题构建「雨夜城市街景互动单页」速度与性价比对比：Gemini 4 Hydrogen（High）仅用 1 分 48 秒、花费 $0.20 即完成霓虹雨夜街景（比同题对比对象快 11 倍）。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2124623671562273248）

```text
a rainy city street at night
```

---

<a id="comp-harbor-ferris-wheel-fireworks-night-reflections"></a>
### Harbor Ferris wheel animation performance comparison
- **适用/验证模型**：`Gemini 4 Hydrogen` · **发帖人**：[@aapakari](https://x.com/aapakari/status/2125196960399303126) · [🔗 原帖与评论区串推](https://x.com/aapakari/status/2125196960399303126)
- **💡 复用看点**：在 Antigravity 中开启 Gemini 4 Hydrogen（High）仅耗时 89 秒、花费 $0.17 生成的「夜间海港摩天轮绽放烟花与水面绚丽倒影」网页动画对比实测。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2125196960399303126）

```text
animate a harbor Ferris wheel at night with fireworks and reflections.
```

---

<a id="comp-savanna-sunset-running-male-lion-800x800-html"></a>
### Running lion HTML animation comparison across models
- **适用/验证模型**：`Gemini 4 Hydrogen` · **发帖人**：[@Kresnik_00](https://x.com/Kresnik_00/status/2127393268900188331) · [🔗 原帖与评论区串推](https://x.com/Kresnik_00/status/2127393268900188331)
- **💡 复用看点**：韩国开发者组织的严格零外部图片、零第三方库、零渲染返修首轮直出对比：构建 800×800 纯 HTML「夕阳稀树草原上鬃毛雄狮从左向右奔跑」逐帧运动学测试。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2127393268900188331）

```text
노을 지는 사바나에서 갈기 있는 수사자가 왼쪽에서 오른쪽으로 달리는 800x800 HTML 애니메이션
```

---

<a id="comp-one-shot-blender-monster-rig-astra-carbon-fable"></a>
### One-Shot Blender Game Monster Sculpt, Rig & Export: Astra 6.3 vs Carbon vs Fable 5.2
- **适用/验证模型**：`Gemini 4 Carbon` · **发帖人**：[@Doctorarii](https://x.com/Doctorarii/status/2132292481337200847) · [🔗 原帖与评论区串推](https://x.com/Doctorarii/status/2132292481337200847)
- **💡 复用看点**：仅凭一张怪物设定图与单句原版提示词，对比 GPT-6.3 Astra、Gemini 4 Carbon 与 Claude Fable 5.2 在 Blender 中一次性雕刻、贴图、骨骼绑定并导出游戏可用怪物资产；Carbon 耗时约 26 分钟并交付 4 段动作动画（附公开原版提示词）。
- **📌 来源存证**：创作者原帖公开提示词（2026-12-14 Grok 串推核查摘录）

```text
make this model in blender so i can use it as a monster rig in a game later on
```

---

<a id="sec-voxels"></a>
## 🧱 体素沙盒与 Blender 程序化建模 (Voxels & Blender Scripting)

<a id="minecraft-browser-survival"></a>
### 浏览器端 Minecraft 无限群系生存沙盒
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@JeudryPena28376](https://x.com/JeudryPena28376/status/2110190016097866107) · [🔗 原帖与演示视频](https://x.com/JeudryPena28376/status/2110190016097866107)
- **💡 复用看点**：一次性声明无限随机地形生成、多生物群系切换、合成台配方、昼夜怪物刷新与方块破坏/放置物理。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110190016097866107）

```text
Make me a minecraft clone  that runs in the browser with survival mode, infinite randomly generated world with multiple biomes nearby, crafting like Minecraft, mobs that spawn naturally, a day/night cycle, a main menu to start, all built with Three.js and no external assets, call it ArgonCraft, take long time enough and polish the game.
```

---

<a id="blender-japanese-shrine"></a>
### Blender 5.x 纯 Python 脚本生成日本神社并导出 GLB
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@npaka123](https://x.com/npaka123/status/2110115515331129364) · [🔗 原帖与演示视频](https://x.com/npaka123/status/2110115515331129364)
- **💡 复用看点**：指定 Blender 版本、仅用标准 `bpy` API、全程序化生成鸟居/社殿/石灯笼并自动导出 `.glb`，适合接入自动化 3D 资产管线。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110115515331129364）

```text
Blender 5.xで実行できるPythonスクリプトを作成してください。
テーマは「日本の神社の3Dモデル」です。
- 鳥居、社殿、石畳、灯籠を配置
- マテリアル、照明、カメラを設定
- Blender標準APIのみ使用
- すべてのオブジェクトをスクリプトで生成
- GLB形式でエクスポート
- Blenderのバージョン差異に配慮
```

---


<a id="carbon-voxel-lighthouse-island"></a>
### Voxel lighthouse island
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@LuminaBench](https://x.com/LuminaBench/status/2112844170209399118) · [🔗 原帖与评论区串推](https://x.com/LuminaBench/status/2112844170209399118) · [🕹️ 在线试玩](https://lumina-bench.vercel.app/voxel-lighthouse) · [📦 开源源码](https://github.com/LuminaBench/voxel-lighthouse-island)
- **💡 复用看点**：体素灯塔岛：观察灯塔场景的昼夜与天气变化。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2112844170209399118）

```text
Voxel lighthouse on a rocky island. Rotating beacon, crashing waves, seabirds, storm clouds, orbit controls, single HTML file, blocky aesthetic.
```

---


<a id="argon-pelican-wheelie-with-a-jet"></a>
### Pelican wheelie with a jet
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@vattenee](https://x.com/vattenee/status/2110061616070803851) · [🔗 原帖与评论区串推](https://x.com/vattenee/status/2110061616070803851)
- **💡 复用看点**：单文件体素风格 3D 趣味场景：一只鹈鹕在飞行中的喷气式战斗机机背上单轮翘头骑行，附公开提示词。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110061616070803851）

```text
create a pelican doing a wheelie on top of a flying fighter jet. voxel artstyle. single html
```

---


<a id="argon-voxel-mercedes-amg-f1-car"></a>
### Voxel Mercedes AMG F1 Car
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@HarshithLucky3](https://x.com/HarshithLucky3/status/2110048102321365205) · [🔗 原帖与评论区串推](https://x.com/HarshithLucky3/status/2110048102321365205)
- **💡 复用看点**：梅赛德斯AMG F1赛车体素艺术。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110048102321365205）

```text
voxel art of mercedes amg f1 car
```

---


<a id="neon-self-building-voxel-metropolis"></a>
### Self-building voxel metropolis
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@sonuv_dev](https://x.com/sonuv_dev/status/2127245344522322125) · [🔗 原帖与评论区串推](https://x.com/sonuv_dev/status/2127245344522322125)
- **💡 复用看点**：单文件 Three.js r128 体素城市：空的双岛长出拱桥、吊车、楼宇、车流、行人和船，并从白天过渡到黄昏。没有外部模型和贴图。作者在紧随其后的回复里贴出了完整提示词。
- **📌 来源存证**：采集批次原文已核（status/2127245344522322125）

```text
Build a self-building voxel city in ONE self-contained HTML file named game.html using Three.js r128 loaded from https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js (no other libraries, no external images, models, or fonts).

WORLD & ARCHITECTURE
- Create a twin-island voxel archipelago split by a winding river channel, surrounded by gently animated faceted water, sandy beaches, terraced grass hills, a wooden pier, drifting voxel clouds, and scattered oak, pine, and cherry-blossom voxel trees.
- Lay out a clean east-west Main Avenue (Z = 0) connecting the West Island to the Main East Island across an iconic vermilion-red voxel arch/suspension bridge with stone piers and cables, plus secondary avenues and cross-streets forming closed road loops.
- Include at least 7 distinct colorful voxel building types built piece-by-piece along the roads:
  1. Cozy pitched-roof cottages with chimneys
  2. Corner shops/cafes with striped awnings and glowing shopfronts
  3. Mid-rise apartments with projecting balconies and rooftop gardens
  4. Modern glass office towers with horizontal window bands and rooftop antennas
  5. Art-deco limestone high-rises with stepped golden setbacks
  6. A civic clock tower / cultural hall with a colonnade and copper dome
  7. A centerpiece Landmark Tower at the eastern end of Main Avenue with a stepped podium, tapering shaft, corner gold ribs, observation deck, and radiant golden-and-cyan spire finished near the end of the sequence.
- Add two voxel parks (a Central Plaza Park with a tiered animated water fountain, flowers, and benches, plus a Waterfront Pavilion Park).

CONSTRUCTION & LIVING CITY
- At t = 0 s, the land is mostly green and empty, with the first road hub, starter buildings, and yellow tower cranes already actively under construction.
- Build roads outward first, then the arch bridge, then buildings from small houses to tall skyscrapers, and finally top out the Landmark Tower.
- Make construction clearly visible: blocks drop from above with springy ease-out bounce, animated yellow tower cranes rise/swing/lower loads and retract upon completion, and expanding voxel dust puffs burst on block landings.
- Populate finished roads with colorful voxel cars and a bus (with glowing headlights and red taillights at dusk) staying strictly on closed road loops and rising smoothly over the arch bridge; add bobbing voxel pedestrians on sidewalks/parks and sailboats/ferries cruising the water and passing under the bridge.

ATMOSPHERE, LIGHTING & HUD
- Transition smoothly from bright daytime (0–4 s) to golden-hour sunset (4–7.5 s) to starry twilight evening (7.5–12 s) using a custom procedural GLSL sky dome, twinkling stars, a voxel crescent moon, shifting sun/hemisphere lighting, staggered glowing building windows, street lamps with procedural canvas-generated additive glow halos, and evening street/landmark point lights.
- Place a compact translucent dark-glass HUD in the top-left corner displaying YEAR, PEOPLE, BUILDINGS, and CARS, dynamically synced to what is currently built and active on screen. No titles, buttons, or captions; keep the top-right and bottom-left corners clear.

CAMERA & DETERMINISTIC TIMING (12-SECOND LOOP)
- 0–7 s: Elevated 3/4 aerial orbit keeping the entire twin-island city and cranes comfortably in frame.
- 7–9 s: Smooth curved Bezier swoop descending over the water and arch bridge onto Main Avenue.
- 9–12 s: Low flight straight down evening Main Avenue through glowing streetlights, cars, and skyscraper canyons, tilting up to frame the entire illuminated Landmark Tower and starry sky.
- Expose window.setTime(t) for t in [0, 12] using a seeded PRNG (mulberry32) and pure deterministic math with zero dependence on real time so any t always renders the exact same frame (and works cleanly when stepped by 1/30 s). Auto-play and loop smoothly when setTime is not called.
```

---

<a id="sec-shaders"></a>
## ✨ 着色器、材质与数学可视化 (Shaders & Mathematical Art)

<a id="gargantua-black-hole"></a>
### 星际穿越 Gargantua 电影级引力透镜黑洞（单 HTML + GLSL）
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@essjaykay755](https://x.com/essjaykay755/status/2110294802189463868) · [🔗 原帖与演示视频](https://x.com/essjaykay755/status/2110294802189463868)
- **💡 复用看点**：明确指定光线步进（Raymarching）、吸积盘多普勒频移着色、引力透镜扭曲与交互参数面板，是编写高阶天体/物理 Shader 的标准范本。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110294802189463868）

```text
Create a **single self-contained HTML file** using **Three.js** that renders a highly realistic, cinematic black hole inspired by **Gargantua from Interstellar**.
Prioritize visual realism over UI complexity. The black hole should have:
A deep black event horizon
Strong gravitational lensing that visibly bends the accretion disk around the black hole
A bright photon ring near the event horizon
A thin, detailed accretion disk with turbulent glowing material
The characteristic lensed disk appearing both above and below/behind the black hole
Relativistic Doppler beaming: one side brighter/bluer and the opposite side dimmer/redder
Bloom, HDR-like highlights, subtle noise, and a realistic star field
Smooth animation of the accretion material without looking like a simple rotating texture
Use shaders wherever necessary rather than relying only on standard Three.js materials.
Add a clean, compact floating control panel with real-time sliders for:
Black hole mass / apparent size
Spin
Gravitational lensing strength
Photon ring intensity
Accretion disk inner radius
Accretion disk outer radius
Disk thickness
Disk brightness
Disk temperature/color
Doppler / relativistic effect strength
Disk rotation speed
Turbulence
Bloom intensity
Exposure
Camera distance
Camera inclination/viewing angle
Star-field brightness
Changes should update immediately while dragging the sliders.
Allow mouse/touch orbiting and zooming, but keep the initial camera angle composed like a cinematic Interstellar-style shot.
Keep the interface minimal and dark so the black hole remains the focus. Include **Reset to Default**, **Pause Animation**, and **Hide Controls** buttons.
Everything must run directly from the one HTML file with no build process. Make the simulation visually convincing first; don't add unrelated features, explanatory sections, menus, or unnecessary UI.
Before finishing, test the rendering, controls, resizing, animation performance, and shader compilation errors. Aim for the closest practical approximation of a physically plausible Interstellar-style black hole achievable in real-time WebGL.
```

---

<a id="resin-miniature-island"></a>
### 果冻质感树脂块微缩海岛（React + Three.js + GLSL 中文 Prompt）
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@Adidotdev](https://x.com/Adidotdev/status/2110079828531794317) · [🔗 原帖与演示视频](https://x.com/Adidotdev/status/2110079828531794317)
- **💡 复用看点**：演示如何结合参考图指定环氧树脂折射、内部悬崖沙滩层次以及随鼠标晃动的果冻软体波动效果。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110079828531794317）

```text
我要做一个全屏网页交互场景："树脂块微缩岛屿"。参考我上传的参考图，做出一张树脂方块里装着悬崖、沙滩和清澈青绿海水的实拍风格图，要达到那种真实质感；整块像果冻一样跟着鼠标晃，水面随鼠标起浪，水要果冻质感
技术栈：Vite + React + TypeScript，three + @react-three/fiber v9 + @react-three/drei + @react-three/postprocessing，leva 做调参面板。所有 3D 内容全部用代码程序化生成，不加载任何模型文件；环境光用 drei 的 Environment 预设即可。遵循 R3F 和 drei 的官方最佳实践。
场景要有：
- 一个圆角透明树脂块，块体本身就是海水，用 MeshTransmissionMaterial 做出通透感和由浅到深的青绿色水色。
- 块体内部的沙色海床，带焦散光斑，散布几块岩石，部分露出水面。
- 块体顶面的动态水面：GPU 高度场模拟，鼠标划过起涟漪，空闲时也有微弱自然波动；要有反射、浅深水混色和岸边泡沫。
- 一角的程序化岛屿：噪声地形塑出陡峭悬崖和一弯沙滩，按高度和坡度分层着色，缓坡上实例化散布简单几何体做植被。
- 果冻效果：整个场景跟随鼠标位移做弹簧式晃动，块体顶部晃得比底部多。
- 产品摄影式的呈现：米白背景、长焦俯视相机、接触阴影、景深做出微缩感，轻微泛光和暗角。
- leva 面板：水色、浪高、涟漪强度、太阳角度、潮位、果冻软硬、景深。
要求：桌面 60fps，手机 30fps 以上并自动降级；组件按职责拆分，高度场模拟独立成 hook；先跑通整体，再精修材质和参数。
```

---

<a id="painterly-3d-peacock"></a>
### 颗粒油画质感交互式 3D 孔雀网页
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@lepadphone](https://x.com/lepadphone/status/2110217536021438469) · [🔗 原帖与演示视频](https://x.com/lepadphone/status/2110217536021438469)
- **💡 复用看点**：用精细的色彩与材质词（颗粒感油画材质、深青色羽翼、暗金点缀、优雅响应式排版）跳出默认塑料感 PBR 渲染。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110217536021438469）

```text
Create an elegant, responsive webpage featuring an interactive 3D peacock with grainy, painterly materials, deep teal plumage, muted gold details, and a warm ivory background. Use refined serif typography on a transparent foreground layer. Keep the Chinese logo “羽间” and offer Chinese/English switching.
Render the peacock in a full-viewport Three.js scene behind the typography, with generous horizontal movement and depth. Mouse movement guides its walking direction; its head, body, and folded tail turn coherently. Hovering makes it shake its head and gradually spread its feathers. Moving away closes the fan. Animate real geometry without crossfading between poses.
Scrolling down brings the peacock toward the camera, where it delivers energetic pecks. Scrolling up sends it backward. Pressing Space triggers a physically convincing jump and landing.
Clicking individual feathers detaches them with a gentle falling motion. The peacock approaches, bends down, grips each feather with its beak, turns its head backward, and returns it to its original position.
Add subtle procedural sounds for footsteps, spreading feathers, jumping, landing, pecking, and retrieval, with a mute toggle. Provide touch controls on mobile. Adapt camera framing to different screens, prevent accidental canvas clipping, and preserve smooth animation and the textured artistic atmosphere.
```

---

<a id="fourier-epicycles-template"></a>
### 傅里叶本轮（Fourier Epicycles）慢速揭示通用动画模板
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@fofrAI](https://x.com/fofrAI/status/2110045963951956250) · [🔗 原帖与演示视频](https://x.com/fofrAI/status/2110045963951956250)
- **💡 复用看点**：使用 `[thing]` 占位符作为可替换主体，配合渐进式频率揭示与配乐同步，可一键迁移至任意名画或轮廓绘制。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110045963951956250）

```text
Make a slow-reveal Fourier epicycle video of [thing], make the video in the style of the attached reference image, add a cinematic soundtrack using Lyria 3.5 and sync the music.
```

---


<a id="neon-pure-glsl-fractal-experience"></a>
### Pure GLSL Fractal Experience
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@sonuv_dev](https://x.com/sonuv_dev/status/2126548176022958516) · [🔗 原帖与评论区串推](https://x.com/sonuv_dev/status/2126548176022958516)
- **💡 复用看点**：原作者在评论区公开的完整单文件指令：结合 Three.js 全屏 SDF Raymarching 片元着色器、液态鎏金 Mandelbulb 与全息 Gyroid 形态混合及 Web Audio 合成声景。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2126548176022958516）

```text
Build a single self-contained HTML file called "AETHER-11 // Raymarched 3D Fractal & Gyroid Sculpture Lab" using Three.js (r128 via CDN), a full-screen custom WebGL1-compatible GLSL SDF raymarching fragment shader, HTML5 Canvas 2D, and the Web Audio API (no external textures, models, or audio files).

### 1. Full-Screen GLSL SDF Raymarching Engine (Zero Polygons)
- Render a single full-screen `PlaneGeometry(2, 2)` quad with an `OrthographicCamera` and `ShaderMaterial` (cap pixel ratio at 1.5 for smooth 60fps performance).
- Use a fast bounding-sphere ray intersection (`r = 2.35`) before marching up to 76 sphere-tracing steps so empty backdrop pixels skip marching.
- Implement 4 switchable 3D Signed Distance Field sculptures with domain Y-axis twisting (`uTwist`) and a live planar cross-section slicer (`uSlice` that cuts the object open in mid-air and shades the cut interior with glowing concentric laser rings):
  1. **MANDELBULB:** 6-iteration 3D Mandelbulb distance estimator with orbit-trap cavity tracking and live `uOrder` power (`3.0–11.0`).
  2. **GYROID:** Triply-periodic minimal surface `abs(dot(sin(p*s), cos(p.zxy*s)))` intersected with a sphere and fused via polynomial `smin` to a glowing inner core.
  3. **MENGER:** 4-iteration recursive Menger-Sponge architecture cube.
  4. **METABALL:** 6 orbiting SDF spheres + a rotating molten torus fused with smooth-min blending.
- **Octane-Style Lighting & Materials:** Compute tetrahedral finite-difference normals, 20-step raymarched soft shadows, step-count cavity ambient occlusion, procedural studio softbox environment reflections (overhead light strip, key rim panel, cool fill strip), thin-film iridescence, deep crevice emissive glow, traveling 3D harmonic pulse ring (`uPulse`), and ACES filmic tone mapping.

### 2. Procedural Modular Web Audio Synth & Editorial HUD
- Web Audio API synth (toggled on click): detuned sawtooth + triangle drone through a resonant lowpass filter whose pitch and cutoff track `ORDER`, `TWIST`, `SLICE CUT`, and `PULSE`, plus shimmering 4-note harmonic chord swells on form switches and pulses, driving a live mini HUD oscilloscope via `AnalyserNode`.
- Responsive frosted-glass editorial HUD (adapting automatically between dark and light backgrounds) with live telemetry (`FIELD`, `ORDER`, `SLICE`, `FPS`), 4 material studies (`GOLD`, `CHROME`, `CERAMIC` bright daylight studio, `EMBER` volcanic obsidian + molten crevices), 4 sculpture buttons (`MANDELBULB`, `GYROID`, `MENGER`, `METABALL`), 3 sliders (`ORDER`, `TWIST`, `SLICE CUT`), `SYNTH ON/OFF`, `PULSE` (`Space`), `ORBIT`, and `HUD` (`H`) hide toggle.
- Smooth spherical drag-to-orbit and scroll-to-zoom camera (`1.45–5.2` radius so users can fly directly inside the fractal tunnels).
```

---


<a id="argon-holographic-tearable-ticket"></a>
### Tearable Concert Ticket with Holographic Foil
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@SammmAing](https://x.com/SammmAing/status/2113098378942828632) · [🔗 原帖与评论区串推](https://x.com/SammmAing/status/2113098378942828632) · [🕹️ 在线试玩](https://sam1983aing.github.io/ticket-tear/) · [📦 开源源码](https://github.com/Sam1983Aing/ticket-tear)
- **💡 复用看点**：长达 4,400 字符的产品级前端交互规格：基于 Three.js + 自定义全息彩虹衍射 GLSL 着色器 + 弹簧网格物理与撕纸 Web Audio 音效打造可真实撕开的 3D 门票组件。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2113098378942828632）

```text
Build an interactive 3D physical paper "Ticket Tear" event checkout component ("ADMIT ONE // HOLOGRAPHIC PASS") using Vite, TypeScript, Three.js, custom GLSL shaders, and the Web Audio API.

1. Visual Direction & Layout
- Use a clean, high-craft studio checkout layout on a Warm Gallery Alabaster background (#F4F2ED) with a subtle hairline dot grid, soft radial studio lighting, and an optional Dark Concert Hall theme toggle in the top header.
- Left column: a sleek event checkout card ("KINETIC LIGHTS SYMPOSIUM") with a 3-way Holographic Foil Edition selector (01 Silver Holo, 02 Founders Gold Leaf, 03 Ultraviolet Prism), seat/zone selector, live perforation fiber tear meter (25/25 fibers), and a primary action button.
- Right/Center stage: the large 3D perforated pass (2 : 3.4 vertical proportions) suspended in 3D space and casting a real, deforming soft contact shadow onto the studio floor.

2. Real-Time 3D Verlet Card-Stock Physics & Split-Seam Topology
- Build a custom 900-vertex (25 columns x 36 rows) 3D Verlet physics solver (VerletPaperEngine) stepped at 10 constraint iterations per frame.
- Use 4 spring constraint types so the mesh feels like heavy 350gsm laminated card stock rather than floppy cloth:
  a) Structural springs (stiffness = 0.94) along horizontal and vertical grid edges.
  b) Shear springs (stiffness = 0.82) across diagonals to prevent skewing.
  c) 2-hop and 4-hop Bending springs (stiffness = 0.76 and 0.56) so the card resists sharp creases and bends in smooth, stiff arcs.
  d) Split-Seam Perforation Topology (The Secret to a Real V-Gap Tear):
     - Split the geometry at 72% down the card (UPPER_SEAM_ROW = 24, LOWER_SEAM_ROW = 25) so the upper pass body and lower detachable QR stub do NOT share welded triangle indices across the seam.
     - Bridge row 24 and row 25 exclusively with 25 breakable perforation seam springs (one per column).
     - When a seam spring at column c is severed, deactivate the structural, shear, and bending springs crossing the seam at column c and apply a slight curl impulse so the torn edge physically opens into a 3D V-shaped gap as you slice across.

3. Two Tactile Ways to Tear & Flex the Pass
- Grab, Flex & Tilt: Raycast pointer movement tilts the card toward the cursor so the holographic foil catches the studio lights. Dragging anywhere on the upper pass pulls vertices in 3D space with damped elastic recoil. Double-clicking (or pressing F) flips the pass 180 degrees to inspect the back face.
- Slice or Pull to Tear the Stub:
  - Dragging across the perforation seam (or pulling the bottom QR stub downward) severs the 25 perforation fibers sequentially (0% to 100% torn).
  - Once all 25 fibers are severed, release the bottom stub under gravity with air-drag flutter and rotational tumble, recoil the upper pass, and transition the checkout UI to "PASS VERIFIED · ADMIT ONE".
  - Pressing R ("Issue Fresh Pass") slides a crisp untorn pass into the stage.

4. Custom GLSL Prismatic Holographic Foil & Emboss Shader
- Generate high-DPI (1024 x 1740) procedural canvas textures for both the front and back faces:
  - Diffuse + Alpha Map: Ticket typography, fine guilloche security rosette, QR/barcode stub, rounded corners, side security notches, and 24 punched circular perforation holes along the seam (discard alpha in fragment shader so the punched holes and torn scalloped teeth are see-through).
  - RGB Foil / Emboss / Phase Mask: Red channel = foil reflectivity mask, Green channel = embossed heightfield for finite-difference normal perturbation, Blue channel = local phase offset.
- In the custom GLSL fragment shader (with position and normal attributes recomputed every frame after the Verlet step):
  - Evaluate a diagonal thin-film rainbow sweep driven by view angle, vertex normal, light direction, and UV projection.
  - Add 2D Voronoi cellular micro-glitter flakes that sparkle individually when each cell's random tilted normal aligns with the studio light.

5. Procedural Web Audio & [X] Physics X-Ray Mode
- Synthesize all audio in code via Web Audio API: band-passed noise bursts (1.35kHz to 2.8kHz) pitched up across columns 0..24 as each paper fiber snaps, culminating in a warm Fmaj9 verification chord on detachment.
- Pressing X ("Physics & Shader X-Ray") overlays a live THREE.LineSegments lattice of all active Verlet springs color-coded by type and strain (cyan = structural, indigo = shear/bending, amber/red = breakable perforation seam fibers).
```

---


<a id="carbon-a-5-000-drone-light-show-simulation-over-water"></a>
### A 5,000-drone light show simulation over water
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@sunset_evm](https://x.com/sunset_evm/status/2120275728339964015) · [🔗 原帖与评论区串推](https://x.com/sunset_evm/status/2120275728339964015)
- **💡 复用看点**：水面上空的五千架无人机灯光秀模拟（Gemini 4 Carbon 生成）（原帖附创作者公开提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2120275728339964015）

```text
Build a 5,000-drone light show over a night waterfront. One HTML file. No external assets.
```

---


<a id="neon-ember-ascii-interactive-portrait"></a>
### EMBER // ASCII interactive portrait
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@sonuv_dev](https://x.com/sonuv_dev/status/2126656628292505653) · [🔗 原帖与评论区串推](https://x.com/sonuv_dev/status/2126656628292505653)
- **💡 复用看点**：单文件、无依赖的 2D Canvas 互动 ASCII 肖像：六种实时视觉模式、弹簧物理光标、色散冲击波、片假名解码雨和孔版纸质感，并带程序化音效。作者在自己的回复里贴出了完整提示词。
- **📌 来源存证**：采集批次原文已核（status/2126656628292505653）

```text
Build a single-file, zero-dependency interactive HTML5 + 2D Canvas web app titled "EMBER // ASCII" that turns the attached portrait into a real-time 60 fps kinetic ASCII typography engine with bold editorial art direction (no generic neon Matrix styling).

1. Image Sampling & Masking Pipeline
- Sample the attached image onto an offscreen canvas into a square grid (default 92×92, adjustable 52–156).
- Run a 4-edge flood-fill background detector (luma > 0.89 and saturation < 0.15) starting only from the outer edges so the exterior white background becomes transparent while interior highlights and the whites of the eyes stay intact.
- Compute per-cell attributes: RGB, luminance, saturation, warmth (red-minus-blue weighted by saturation for hair/highlights), teal/emerald detection, an eye-region focus anchor mask (keeping eyes sharp while surrounding hair moves freely), and perceptual visual weight `max(luma, r*0.88, g*0.85, sat*0.72)` so deep crimson/saturated tones map to bold dense glyphs instead of faint dots.

2. Real-Time 60 fps Animation Modes (6 Live Modes)
- Solar Wind (default): Curl-like directional wind waves weighted by the hair/warmth mask so hair whips right and upward while eyes stay locked, paired with rising ASCII ember sparks (`* + ' ^ · ~`) and subtle periodic glitch slices.
- Fracture: Rhythmic horizontal slice shearing, red/cyan chromatic aberration text echoes, and random glyph-scramble bursts that decode back into the portrait.
- 3D Vortex: Luminance-to-depth Z-projection with smooth 3D perspective tilt driven by cursor position (or auto-orbit when idle) plus concentric ripple waves.
- Decode: Cascading vertical character streams with luminous glitching heads that sweep down and lock onto the portrait's contours.
- Halftone: Living optical moiré interference waves modulating glyph density and subtle print displacement.
- Ignite: Rising thermal convection waves lifting glowing sparks off warm/bright pixels with soft motion trails.

3. Tactile Pointer Physics & Shockwaves
- Give every grid cell damped spring physics (`ox, oy, vx, vy`) and a `scramble` decay state.
- Moving the pointer/touch across the portrait creates a magnetic swirl, velocity wake, glyph scramble, and chromatic split that snaps elastically back into place.
- Clicking anywhere (or pressing Space / PULSE) fires an expanding radial shockwave ring that pushes glyphs outward, scrambles them into high-energy symbols, and pulls them back into crisp focus.

4. Typography, Palettes & Editorial Aesthetic
- 5 switchable glyph sets: Dense ASCII, Half-width Katakana (`ｦｧｨｩ...`), Unicode Blocks (`·▫▪░▒▓▄▀■█`), Editorial Type, and Binary (`01`).
- 4 switchable palettes:
  1. Ember (default): Gamma-lifted vivid true-color (`pow(v/255, 0.74)`) on deep obsidian `#070607`.
  2. Riso: Sunlit warm off-white paper `#f3efe6` with risograph crimson, emerald, and charcoal ink (automatically switches UI to light theme and inverts glyph density).
  3. Thermal: Molten crimson-to-gold ramp while preserving emerald eye accents.
  4. Ink: Crisp monochrome with selective emerald eye highlights.
- Frame the portrait on the canvas with a subtle 1px hairline border and corner registration marks.

5. Minimalist HUD, Procedural Audio & Exports
- Top bar: live FPS + grid dimensions badge, procedural Web Audio SFX toggle (muted by default; synthesizes dry sub-thumps, crisp filtered noise bursts, and mechanical switch ticks on pulses/clicks), Copy ASCII frame to clipboard, Export PNG snapshot, and Clean UI toggle (`H` key) that hides all controls for screen recording.
- Bottom floating glass dock: 6 mode pills, `TUNE` drawer toggle (Grid Density, Chaos/Energy, Flow Speed sliders + Glyph Set & Palette pills), and a `PULSE` trigger button.
- Ensure the layout is responsive across mobile, side-panel, and fullscreen desktop viewports with crisp HiDPI canvas scaling.
```

---


<a id="neon-20-procedural-threejs-game-spells"></a>
### 20 procedural Three.js game spells
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@Vexo200](https://x.com/Vexo200/status/2126747785533780311) · [🔗 原帖与评论区串推](https://x.com/Vexo200/status/2126747785533780311) · [📦 开源源码](https://github.com/majidmanzarpour/threejs-game-skills)
- **💡 复用看点**：Gemini 4 Neon 纯代码生成的 20 个 Three.js 法术：黑洞、火墙、锁链笼、冰刺、巨手等，程序化网格加 GLSL，粒子只作点缀。角色来自 Tripo。作者在帖中给出技能提示词，并在回复里指向 threejs-game-skills 仓库。
- **📌 来源存证**：采集批次原文已核（status/2126747785533780311）

```text
use threejs-aaa-vfx-builder to upgrade this game's spells, weapons, and impact effects with distinct 3d silhouettes, anticipation -> impact -> aftermath choreography, depth-softened particles, selective hdr bloom, and motion verification
```

---

<a id="neon-generate-a-three-js-and-glsl-scene"></a>
### Nine-Tiered Heavenly Palace Flythrough in Three.js & GLSL
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@cfenghub](https://x.com/cfenghub/status/2123162154132242885) · [🔗 原帖与评论区串推](https://x.com/cfenghub/status/2123162154132242885)
- **💡 复用看点**：基于 Three.js 与自定义 GLSL 单页 HTML 实时渲染的电影级「九重天宫」程序化奇观，零外部资源生成翻涌云海、琼楼玉宇、体积光束与右侧实时时间/光照/云量/运镜控制面板。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录（motionvideohq/awesome-gemini-4-neon-motion-design · status/2123162154132242885 作者评论区公开原词）

```text
用 Three.js + GLSL 写一个单页 HTML，实时渲染电影级宏大的"九重天宫"：云海、琼楼玉宇、体积光与天光氛围由你自行设计并程序化生成（不依赖外部资源），配镜头运镜与右侧控制面板（可调时间、光照、云量、镜头、画质等参数），追求震撼的史诗感与极致画面细节。
```

---

<a id="neon-pokemon-sar-holographic-trading-card-loop"></a>
### Holographic trading card loop
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@learnwithcheer](https://x.com/learnwithcheer/status/2123404424706232429) · [🔗 原帖与评论区串推](https://x.com/learnwithcheer/status/2123404424706232429)
- **💡 复用看点**：基于 Gemini 4 Neon 编写 Python（OpenCV + NumPy + Pillow）脚本将任意静态插画无损转化为宝可梦 SAR/UR 级三维悬浮全息闪卡循环动图，具备彩虹衍射镭射光栅、星尘闪粉与镜面扫光物理质感。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 motionvideohq/awesome-gemini-4-neon-motion-design（status/2123404424706232429）

```text
Please use Python (OpenCV, NumPy, Pillow) to create a 3D floating looping GIF with the look and feel of a “Pokémon SAR / UR-grade holographic flash card,” based directly on the original image I uploaded (do not redraw the original with an image-generation model; you must preserve 100% of the original image’s details).  Please write and run the code according to the following rendering pipeline and visual standards, then output the GIF file:  1. 【Canvas and 3D Physical Modeling】 - Preserve the original image’s aspect ratio and automatically apply rounded corners (with antialiasing), generating a ring of metallic beveled highlights around the card’s outer edge that reflect light as the angle changes. - Build a 3D perspective rotation animation: use sine/cosine functions to generate 48 seamlessly looping frames (about 22fps). The card smoothly performs a 3D orbital tilt in space (Y-axis ±17.5°, X-axis ±10.5°, slight Z-axis wobble) accompanied by a gentle up-and-down float. - Physical thickness: stack 8 thickness slices with a brushed-metal texture along the Z-axis on the back of the card, so the solid card-edge thickness is clearly visible as it rotates. - Studio lighting: automatically match a dark gradient vignette background to the original image’s dominant colors, a breathing ambient glow behind the card that moves with it, and a Gaussian-blurred floating shadow that shifts in the opposite direction as the tilt angle changes.  2. 【Pokémon-Grade Zoned Holographic Shaders (Light Changes Dynamically with Angle)】 - Zoned masks: automatically separate “dark background areas,” “borders and bright gold-foil areas,” and the “main character illustration area” based on the original image’s brightness and edges. - Micro-etched grating underlay: automatically match a fine underlay to the image’s theme (such as radial light rays / silk ripples / Pokémon Cosmos star speckles) and overlay diagonal micro-gratings. - Dynamic iridescence and sweep light: overlay dual-layer rainbow diffraction light on the dark areas that drifts in real time with the 3D tilt; overlay diagonal specular glass highlight bands and a moving spotlight across the whole image; overlay intense metallic gold-foil reflections on the borders and bright areas. - SAR line-art micro-relief: use Sobel edge gradients to simulate subtle ink relief, so the original image’s line edges produce delicate dimensional highlights that follow the light direction.  3. 【Dynamic Star Flashes and Spatial Particles】 - Anchor several 4-pointed cross star flashes at highlights and focal points in the image, triggering a peak flash when the sweep-light band passes over them. - Add seamlessly looping micro-glow floating particles to the card’s “background layer” and “foreground layer,” with colors that echo the original image.  4. 【Export Specs】 - Export at a width of about 460px (height adapts proportionally), ensuring the animation loops seamlessly from end to start. - Use a 256-color adaptive palette (Median Cut) with Floyd-Steinberg dithering to compress the GIF, keeping rainbow gradients smooth without banding or breaks.  【Optional Customization (if left blank, you will decide automatically based on the original image)】 - Holographic underlay style: [Auto-match / Radial sun rays / Water-ripple silk / Cosmos star speckles] - Metallic card edge and gold-foil tones: [Auto-match / Gilded gold / Icy silver / Iridescent purple-gold] - Exclusive highlight effects: [Auto-match, e.g. add a pulsing star flash or flowing light at a light source in the image]
```

---

<a id="neon-15s-60fps-single-file-kinetic-shader-showreel"></a>
### Kinetic shader showreel in one file
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@IshanJX](https://x.com/IshanJX/status/2123256843313270910) · [🔗 原帖与评论区串推](https://x.com/IshanJX/status/2123256843313270910)
- **💡 复用看点**：在单个零依赖 HTML 文件中融合 WebGL 程序化着色器、Canvas 粒子物理、三维镜头穿梭、动态排版与节拍同步合成音效的 15 秒 60fps 视觉秀。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 motionvideohq/awesome-gemini-4-neon-motion-design（status/2123256843313270910）

```text
Build a 15s 60FPS motion graphics showreel in one pure code file (HTML/CSS/JS + WebGL/Canvas). Zero external libraries or assets. Go all out with 3D camera transitions, kinetic typography, procedural shaders, physics particles, and beat-synced SFX.
```

---

<a id="neon-ferro-08-magnetic-singularity-lab-threejs"></a>
### Interactive magnetic singularity lab in Three.js
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@sonuv_dev](https://x.com/sonuv_dev/status/2126251704807297338) · [🔗 原帖与评论区串推](https://x.com/sonuv_dev/status/2126251704807297338)
- **💡 复用看点**：赋予完全自由创作命题后，Gemini 4 Neon 在单个 HTML 文件中独立构建出《FERRO-08》交互式磁流体奇点实验室：包含 600 颗环绕液态金属微滴、4 种材质、4 套物理场模式与实时音频驱动着色器。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-neon（status/2126251704807297338）

```text
Do whatever you like with Three.js and tools of your choice.
```

---

<a id="sec-film"></a>
## 🎬 代码短片与多肢体动画管线 (Code Films & Complex Animation)

<a id="solo-violin-salon-film"></a>
### 巴黎月光沙龙 3 分钟 60fps 确定性小提琴独奏短片（Blender + Three.js + DSP）
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@IamEmily2050](https://x.com/IamEmily2050/status/2120605361615073681) · [🔗 原帖与演示视频](https://x.com/IamEmily2050/status/2120605361615073681)
- **💡 复用看点**：展示如何用 Gemini 4 Carbon 编排跨工具工程管线：无状态帧定位 `__renderFrame(frameIndex)`、首尾帧无缝闭合误差 `< 1e-6`、真实采样音频与琴弓物理耦合。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2120605361615073681）

```text
Gemini 4 Carbon High /Antigravity 

Build a deterministic, seamless-looping 3-minute (180.000 s, 10,800 frames at 1920x1080, 60 fps) solo-violin concert film titled "NOCTURNE IN D MINOR // SOLO VIOLIN" set in a moonlit Parisian Haussmannian salon, using headless Blender (5.2 LTS+ with Cycles GPU baking) for 3D character, cloth, soft-body, luthiery, and architectural assets, Three.js (latest release, WebGL2) + Vite for real-time rendering, Node.js DSP for 24-bit/48 kHz acoustic audio, and Playwright + FFmpeg for parallel 1080p60 master encoding.

1. Seamless Stateless Determinism & Live/Master Parity
- Maintain 1:1 parity between the live 60 fps interactive browser preview (`npm run dev`) and the offline 1080p60 MP4 render.
- Every visual channel, skeletal pose, physics state, particle position, and stereo audio sample must close analytically across the frame 10799 -> frame 0 loop boundary (`|state(0) - state(10800)| < 1e-6`, `< 0.05 mm` scene-graph delta) without a cross-dissolve.
- Expose `O(1)` stateless frame seeking (`__renderFrame(frameIndex)`, `seek(t)`) with zero reliance on prior frame history: rewinding from mid-film to an earlier frame must produce the exact same RGBA pixel hash. Pre-integrate all periodic, forced, damped second-order ODEs across the full 10,800-frame ring at boot, rather than using stateful frame stepping or gate-windowed lookup tables.

2. Musical Score & Click-Free Single-Voice Acoustic Violin Audio
- Compose a 180.000 s solo violin score in D minor across G3, D4, A4, and E5: open with an intimate Nocturne Prelude (sul G and sul D cantilena, slurs, subtle portamento, and periodic human rubato), develop into J.S. Bach's Chaconne in D minor (BWV 1004) with rolled 3- and 4-string chords, high-position cantabile (1st to 7th position), and G-D-A-E bariolage arpeggios, and resolve into a quiet senza-vibrato natural-harmonics (flageolet) coda that loops seamlessly back into frame 0.
- Synthesise `output/perf02_audio.wav` (48 kHz, 24-bit stereo PCM, ~ -18.7 LUFS integrated, <= -1.5 dBTP true peak) strictly from real CC0 studio-recorded solo violin multi-samples (`VSCO-2-CE`), never procedural sawtooth or sine-wave synthesis.
- Calibrate sample pitch with YIN autocorrelation and render through a strict single-voice dual-head equal-power crossfader (18-45 ms legato slurs, 8 ms bow-change fades, dual-head loop crossfades on long sustains) so two recordings never overlap into chorus beating and mid-note loop boundaries never click. Use real bowed upper-register acoustic harmonic recordings in the coda (zero synthetic sine partials or pseudorandom breath hiss).
- Couple the acoustic RMS envelope and 2.5-4.5 kHz bridge-hill spectral tilt directly to the 3D bow's instantaneous contact force, bow velocity, and sounding-point distance ahead of the bridge (`r >= 0.70`), then convolve circularly across the 180 s loop seam with a real stereo chamber salon impulse response.

3. Anatomical Soloist, 10-Digit Contact IK, Soft-Tissue Compliance & Gravity Couture (Blender + Three.js)
- Build the female soloist GLB in headless Blender from CC0 MakeHuman 2-manifold quad anatomy (never procedural lathe/metaball body parts) bound to a continuous `SkinnedMesh` skeleton (`0.000 mm` neck and wrist seam gaps), with 2K/4K PBR dermal maps, Cycles-baked 4K dermal AO/SSS and hair-flow maps (`flipY = false` on glTF UVs), wrapped RGB dermal subsurface scattering, two-shell refractive cornea + iris eyeballs with wet lower-lid tear meniscus, 3D eyebrows and eyelashes, and 10 curved translucent keratin fingernails recessed into refined distal phalanx nail beds.
- Groom a low recital chignon and smooth `SUBSURF` cranial scalp cap with multi-pass soft feathered hairline strand cards (avoid hard `alphaTest` pixel stair-stepping and grazing cranial rim blowouts). Run a headless Blender `SOFT_BODY` simulation pass on the chignon (`ChignonPin` goal falloff) plus temple-wisp sway shape keys, driven at runtime by head angular acceleration (~50 ms …
```

---

<a id="3d-animation-principles-loop"></a>
### 迪士尼动画原理 8 秒无缝循环 3D 演示（附在线试玩）
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@fanxing321](https://x.com/fanxing321/status/2110049836204687857) · [🔗 原帖与演示视频](https://x.com/fanxing321/status/2110049836204687857) · [🕹️ 在线试玩 / 应用预览](https://ai.studio/apps/222fea70-e8f5-4ab6-8fbc-4977978a415d)
- **💡 复用看点**：精确锁定 CDN 版本号（Three.js 0.160.0 importmap）、画布分辨率（1080×1080）与严格按秒划分的分镜时间轴。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110049836204687857）

```text
Build a 3D animation-principles loop. One HTML file, three.js 0.160.0 via jsDelivr importmap, Geist Mono from Google Fonts. 1080x1080, 8 s at 60 fps (480 frames), frame 480 equals frame 0. window.renderAt(t) draws any frame from t alone; seeded random only.
Set: a miniature studio. A floating white 12x6 slab on an F4F2EE backdrop. Its top is a timeline: 3 tracks of 0.25 frame cells (EFEEEA), a ruler with frame numbers, 5 keyframe diamonds 2 units apart on the middle track (white fill, 0F0F0F outline). Around it on stands: a key softbox, a rim strip light, a top spot on a boom.
Hero: the pixel Claude mascot as 0.1 voxels: D97757 body 14x10x8, two 3x2 arms, four 2x3 legs, 0F0F0F 2x3 eyes; roughness 0.45, clearcoat 0.3.
Lights, 0 to 1 s: key 3200 K with soft shadows at 0.1 s, rim 7500 K at 0.4 s, top spot 5000 K at 0.7 s. Each clicks on with a 3-frame flicker, and the mascot's eyes glance at it.
Hops, 1 to 5 s: 4 hops to diamonds 2 to 5, landing on frames 105, 165, 225 and 285. Each hop: 11-frame crouch (1.2x0.75), stretch 0.85x1.28 at takeoff, 25 frames of air, squash 1.25x0.7 on landing, spring back at damping 0.55; arms lag 4 frames, legs 6. Each landing lights its diamond FF6A2B, ripples the cells 0.08 high and throws 12 voxel sparks. An FF6A2B playhead carrying a point light moves at constant speed and crosses each diamond on its landing frame.
Flip, 5 to 6.4 s: a dotted arc from diamond 5 back to diamond 1 draws in, then an 18-frame deep crouch and a 360° flip along the arc, 3.5 high, landing on frame 384 while the playhead rewinds under it.
Labels, top left, Geist Mono 28 px: a checklist 01 ANTICIPATION, 02 SQUASH & STRETCH (& in D97757), 03 OVERLAPPING ACTION, 04 FOLLOW-THROUGH, 05 ARCS, in 8E8A83. Each row turns 0F0F0F and fills its FF6A2B diamond on its exact frame: 69 (first crouch), 140 (stretch), 200 (limbs trail), 285 (arms settle), 303 (arc draws).
End: hold, blink at 7.2 s; on frame 468 the lights, diamonds and labels snap off.
Camera: FOV 18, 30° elevation, ±10° orbit over 8 s, 25% push-in tracking the hops, 4% punch-in on the flip landing.
Post: bloom on emissives, depth of field focused on the mascot, 2% grain, 10% vignette, dithered backdrop.
1. The render is washed out and cramped. Grade so the lit front face reads D97757 and lit diamonds read FF6A2B; drop the fill so lights-off sits near 50% and each click is obvious; lower the key to 28 degrees from the front right and put the cool rim at the back left so it edges the side we see. Pull the wide shot back to 44 units so the whole floating slab and all three stands are in frame, add a soft shadow under the slab, and make sparks 0.075 to 0.12 and ruler numbers bigger.
2. Frame check fixes. Keep every prop out of the label block: track the hops at 45% and hang the top spot at 5.8 on a boom from the back right corner, above the flip. Light each lit diamond with a soft glow from its face, move the playhead light to the front edge of the track and run its line under the diamonds. Start the dotted arc above the mascot's head, keep every tripod foot on the slab, and give the arms a bigger, slower settle (2.2 Hz, damping 0.22) so the follow-through reads.
3. Turn the rim strip's panel toward the camera so its click reads.
4. Make the top spot's click read too: narrow it to a 34 degree pool at 45 cd and give the lamp a glowing lens rim.
# Sound prompt
Score this 8 s loop, 480 frames at 60 fps. Synthesize everything in code with the Web Audio API, no samples, no downloads. 120 BPM, 4 bars, F major. Each hit lands 1 frame after its visual event.
Bed: pad voices A3 E4 (key light), C5 (top), G5 (rim), each following its light's flicker. Shaker 8ths from 45, kick and bass from 60, roots F D Bb F by bar; kick and shaker rest 330 to 420, bass holds C, then F at 384.
Clicks: lights 6, 24, 42, off 468.
Crouches 69, 129, 189, 249, 312: creak, inhale riser.
Takeoffs 80, 140, 200, 260, 330: upward swish.
Landings 105, 165, 225, 285, 384: rubber squash pitched by the squash scale, spark tings, 384 biggest.
Label pings A5 C6 D6 F6 A6: 69, 140, 200, 285, 303.
Dot ticks 303 to 318, flip whoosh 330 to 384, blink blip 432.
48 kHz stereo WAV, about -14 LUFS, peak -1 dBTP, seamless loop, mux into the MP4.
```

---

<a id="octopus-reel-to-reel-dj"></a>
### 深海章鱼八触手操控开盘式录音机 DJ（高复杂度多肢体协同中文 Prompt）
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@xiaolinnihao](https://x.com/xiaolinnihao/status/2110139482091741428) · [🔗 原帖与演示视频](https://x.com/xiaolinnihao/status/2110139482091741428)
- **💡 复用看点**：为 8 条触手分别指派独立机械动作（导带、推拉均衡器、拧旋钮、敲打击垫），是测试多角色/多肢体同步动画的绝佳提示词。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110139482091741428）

```text
一只圆润呆萌的深海章鱼，在珊瑚礁 DJ 台前操控一台复古开盘式磁带录音机（Reel-to-Reel）。它的 8 条触手各自独立分工：两条触手随着两个转动的带盘引导磁带走带；两条触手上下推拉着均衡器推子；一条触手在调节步进旋钮；一条触手在敲击打击垫；头顶还随着节拍微微浮动，旁边伴有随音律跳动的 VU 指针表。
```

---

<a id="room-to-quark-zoom"></a>
### 从房间 → MacBook → M4 芯片 → 原子 → 夸克的无极微距推进动画
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@fanxing321](https://x.com/fanxing321/status/2110054004650852659) · [🔗 原帖与演示视频](https://x.com/fanxing321/status/2110054004650852659) · [🕹️ 在线试玩 / 应用预览](https://ai.studio/apps/9c035576-7c25-4f44-8d2d-99d99a306f20)
- **💡 复用看点**：以连续数量级缩放（Powers of Ten）组织镜头语言，非常适合科技发布会与科普短片生成。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110054004650852659）

```text
基于代码做一段动画：从一个房间开始，镜头推进到一台 MacBook，再进入 Apple M4 芯片，然后到原子，最后到夸克
```

---

<a id="sec-svg"></a>
## ✒️ SVG 矢量动画与动态图形 (SVG & Motion Showreels)

<a id="pelican-cycling-loop-svg"></a>
### 高完成度无缝循环鹈鹕骑行内联 SVG 动画
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@hqmank](https://x.com/hqmank/status/2110216771508805847) · [🔗 原帖与演示视频](https://x.com/hqmank/status/2110216771508805847)
- **💡 复用看点**：针对经典 Pelican Benchmark 的高分进阶写法：要求曲柄踏板闭合运动学、背景视差滚动与柔和矢量配色。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110216771508805847）

```text
Create a self-contained HTML file featuring a pelican riding a bicycle.
Use inline SVG to create a seamless looping 2D animation in a polished flat illustration style.
The pelican should wear a red-and-white cycling cap and sunglasses. Give the bicycle a mint-green vintage frame, and add speed lines to emphasize motion.
Make the result complete, stylish, and ready for a public demo. Pay close attention to the bicycle geometry, character proportions, visual composition, and animation smoothness.
Use only HTML, CSS, and inline SVG, with no external dependencies. Output a single HTML file that can be opened directly in Chrome.
```

---

<a id="showreel-15s-motion-design"></a>
### 15 秒高能动态图形作品集 Showreel（零交互自动播放）
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@leo114119](https://x.com/leo114119/status/2115823149849714738) · [🔗 原帖与演示视频](https://x.com/leo114119/status/2115823149849714738)
- **💡 复用看点**：赋予角色设定（『像展示你作为顶尖动态设计师的求职作品集一样全力以赴』）并锁定 15 秒时长，极易激发高密度转场创意。

- **💬 原帖说明摘录**：作者同题对比了 Gemini 4 Carbon 与 Opus 5.5 的 15 秒前端动效表现（已剥离模型评价文字，复制框仅保留 `prompt:` 后的实际英文生成指令）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2115823149849714738）

```text
make a dynamic 15-second motion graphics video that shows what an incredible motion designer you are, like it’s your showreel for a résumé. go all out
```

---


<a id="argon-pelican-sports-car-svg"></a>
### Pelican Driving a Convertible Sports Car SVG
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@suandao_island](https://x.com/suandao_island/status/2110223926974640423) · [🔗 原帖与演示视频](https://x.com/suandao_island/status/2110223926974640423)
- **💡 复用看点**：中文社区经典的单句零干预前端 SVG 基准测试词（「鹈鹕骑跑车」升级版），明确要求「不需要任何测试」以检验模型单次直出矢量结构与循环动画的能力。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110223926974640423）

```text
创建一个HTML，内容是SVG绘制一个鹈鹏骑开跑车的2D动画，你不需要任何测试
```

---


<a id="neon-draw-an-svg-side-view-of-a-car"></a>
### Draw an SVG side view of a car
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@HarshithLucky3](https://x.com/HarshithLucky3/status/2123158145380085991) · [🔗 原帖与评论区串推](https://x.com/HarshithLucky3/status/2123158145380085991)
- **💡 复用看点**：绘制汽车的 SVG 侧视图：创作者使用 AI Studio中的Neon high创建了BMW M4 CS侧视图SVG。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2123158145380085991）

```text
Draw a side view of a car as a single SVG. Use one path for the body, separate paths for the two wheels, and a windshield window. Flat colors only. No raster images. Output only the SVG markup.
```

---


<a id="neon-draw-an-svg-portrait-at-xhigh"></a>
### Draw an SVG portrait at xhigh
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@lyraxana](https://x.com/lyraxana/status/2123161268647539052) · [🔗 原帖与评论区串推](https://x.com/lyraxana/status/2123161268647539052)
- **💡 复用看点**：在 xhigh 处绘制 SVG 肖像：测试者分享了一张由 Neon xhigh 绘制的 Ana de Armas 肖像。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2123161268647539052）

```text
Draw a portrait as SVG at xhigh detail. Hair as many short strokes, face as a few long contours, flat fill for the shirt. Keep it under 40 paths. Output only the SVG.
```

---


<a id="neon-animate-an-ascii-cyclist-with-agent-feedback"></a>
### Animate an ASCII cyclist with agent feedback
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@chetaslua](https://x.com/chetaslua/status/2123831991061840145) · [🔗 原帖与评论区串推](https://x.com/chetaslua/status/2123831991061840145) · [📦 开源源码](https://github.com/ChetasLua/pelican-ride)
- **💡 复用看点**：用代理反馈改进 ASCII 骑行动画：创作者用 Neon 做 ASCII 鹈鹕骑车动画，并另设一个评审代理查看画面。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2123831991061840145）

```text
/swarm <task> <always use a blind critic to score the visuals and point out the weaknesses , do not stop till critic score min 8>
```

---


<a id="carbon-four-season-pelican-cyclist"></a>
### Four-season pelican cyclist
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@hamoudi_yo](https://x.com/hamoudi_yo/status/2112933636093919333) · [🔗 原帖与评论区串推](https://x.com/hamoudi_yo/status/2112933636093919333) · [🕹️ 在线试玩](https://four-season-pelican.vercel.app/) · [📦 开源源码](https://github.com/hamoudi-yo/four-season-pelican)
- **💡 复用看点**：四季鹈鹕骑行：探索鹈鹕骑车的四季画面。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2112933636093919333）

```text
A pelican riding a bicycle along a coast, shown in four seasons. Spring blossoms, summer sun, autumn leaves, winter snow. Same character and bike in each panel. Smooth season crossfade. Single HTML file.
```

---


<a id="carbon-anime-scene-generated-using-pure-code"></a>
### Anime scene generated using pure code
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@SkadooshGG](https://x.com/SkadooshGG/status/2122738097234571580) · [🔗 原帖与评论区串推](https://x.com/SkadooshGG/status/2122738097234571580) · [🕹️ 在线试玩](https://skadooshgg.github.io/shonen-awakening/) · [📦 开源源码](https://github.com/skadooshgg/shonen-awakening)
- **💡 复用看点**：纯代码生成的动漫风格场景动画。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2122738097234571580）

```text
Create a self-contained HTML file with a single <canvas> that plays a 4-second anime fight awakening. No external libraries, no images, no audio files — everything is drawn with Canvas 2D and Web Audio oscillators.

Scene: a lone swordsman stands in a ruined courtyard at night. Rain streaks fall. At 0.8s his eyes ignite (two sharp white-cyan slits). At 1.6s a circular shockwave of light explodes from his feet and the rain freezes mid-air. At 2.4s he draws a katana in one slash; the blade leaves a lingering crescent afterimage. At 3.2s the background cracks into speed lines and the frame punches in on his face as a single kanji "覚醒" slams onto screen with a screen shake. Hold on the final pose until 4.0s.

Style: high-contrast cel shading, thick black outlines, limited palette (ink black, paper white, one electric cyan accent, one blood-red accent). 16:9, 60fps, loopable. Add a small caption in the corner: "pure canvas · no assets".
```

---


<a id="carbon-svg-animation-of-qin-shi-huang-riding-a-bicycle"></a>
### SVG animation of Qin Shi Huang riding a bicycle
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@GKev1n](https://x.com/GKev1n/status/2122837186047553933) · [🔗 原帖与评论区串推](https://x.com/GKev1n/status/2122837186047553933) · [🕹️ 在线试玩](https://gkev1n.github.io/qin-bike/) · [📦 开源源码](https://github.com/GKev1n/qin-bike)
- **💡 复用看点**：秦始皇骑单车巡视六国的SVG动画（Gemini 4 Carbon 生成）（原帖附创作者公开提示词）。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2122837186047553933）

```text
Write one HTML file containing an inline SVG animation, no JavaScript libraries, no external images.

Subject: Qin Shi Huang in full imperial armor and a flat-top mianliu crown, riding a modern city bicycle from screen-left to screen-right, then looping. The bicycle has two spoked wheels that rotate, pedals that orbit, and a chain. His cape and the ribbons of the crown stream backward. A small terracotta warrior runs behind him failing to keep up. Background is a simple looping parallax of the Epang Palace silhouette, cypress trees, and a pale dawn sky.

Technique: SMIL or CSS keyframes only. 12-second loop. Palette limited to terracotta, oxidized bronze, cinnabar, and rice-paper white. Include a <title> "Qin Shi Huang on a bicycle". The file must open and play by itself in a browser.
```

---


<a id="carbon-custom-video-created-with-gemini-high"></a>
### Custom video created with Gemini High
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@ChrisHKAI](https://x.com/ChrisHKAI/status/2124812706167279945) · [🔗 原帖与评论区串推](https://x.com/ChrisHKAI/status/2124812706167279945)
- **💡 复用看点**：为李老师定制制作的视频，由 Gemini 4 Carbon 纯代码生成。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2124812706167279945）

```text
Gemini video, high thinking. 16:9, 8 seconds.

A single continuous shot inside a dark Hong Kong electronics mall at night. Fluorescent tubes buzz and one of them dies. A young repair tech in a faded polo leans over a gutted camcorder on a glass counter. As their screwdriver touches the board, the circuitry lights up cyan and the light climbs their fingers, then their arms, then redraws the whole mall as a wireframe. Customers in the background become outline drawings and keep walking. The tech looks up into the lens, half skin, half schematic, and the fluorescent tube reignites white. No dialogue. No logos. No on-screen text. Photoreal base with the wireframe treated as a practical light source, shallow depth of field, 35mm, subtle film grain.
```

---


<a id="carbon-custom-video-created-for-leviwoyun"></a>
### Custom video created for Leviwoyun
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@ChrisHKAI](https://x.com/ChrisHKAI/status/2124835361591263335) · [🔗 原帖与评论区串推](https://x.com/ChrisHKAI/status/2124835361591263335)
- **💡 复用看点**：为云哥定制的视频创作，由 Gemini 4 Carbon 纯代码生成（原帖附创作者公开提示词）。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2124835361591263335）

```text
Commission for @leviwoyun. Gemini video, high.

8 seconds, 16:9, one take. A night bus crossing the Tsing Ma Bridge in the rain. Camera is locked to a window seat. Condensation on the glass. City lights smear into long bokeh. A paper crane sitting on the empty seat opposite slowly unfolds itself into a real crane, shakes water off its wings, and flies out through the closed window without breaking it — the glass ripples like it was only a reflection. The passenger's hand stays on the rail. Hold the empty seat. Ambient bus hum only, no music sting, no text, no logos.
```

---


<a id="carbon-same-prompt-test-with-gemini-4-carbon"></a>
### Same prompt test with Gemini 4 Carbon
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@diegocabezas01](https://x.com/diegocabezas01/status/2125271024287515114) · [🔗 原帖与评论区串推](https://x.com/diegocabezas01/status/2125271024287515114)
- **💡 复用看点**：Gemini 4 Carbon 同提示词生成测试。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2125271024287515114）

```text
Same prompt as the last test, now on Gemini 4 Carbon:

A macro shot of a single drop of black ink falling into clear water in zero gravity. The drop doesn't bloom — it unfolds into an origami crane made of liquid, the creases catching a hard side light. The crane beats its wings once. On the beat, the ink collapses back into a perfect sphere and freezes. Black background, no text, no music, 6 seconds, square frame. Photoreal fluid, the origami geometry has to read in a single glance.
```

---


<a id="carbon-single-prompt-generation-with-gemini-4-carbon"></a>
### Single prompt generation with Gemini 4 Carbon
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@athrix_codes](https://x.com/athrix_codes/status/2120239775693349110) · [🔗 原帖与评论区串推](https://x.com/athrix_codes/status/2120239775693349110) · [🕹️ 在线试玩](https://carbon-race.ai.studio)
- **💡 复用看点**：Gemini 4 Carbon单提示词生成效果。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2120239775693349110）

```text
Build me a cel-shaded arcade boat racing game in Three.js, running on an infinite open ocean, at a level of visual and mechanical quality that a AAA studio would ship. Not a demo, not a prototype — a finished, beautiful, playable game.

Non-negotiable constraints
Stack: Vite + Three.js (latest r1xx), TypeScript, ES modules. I must be able to run npm install then npm run dev and play it in the browser immediately. Nothing else. No frameworks I have to configure, no build steps I have to debug.
Zero external assets. No downloaded models, textures, HDRIs, or audio. Every mesh is built in code (procedural geometry / BufferGeometry), every texture is generated in-code (canvas 2D or noise in a shader), every sound is synthesized with the Web Audio API. If it isn't generated by your own code, it doesn't ship.
Target hardware: MacBook M5 Pro, Chrome. Lock a solid 60fps at retina resolution. Use instancing, frustum culling, adaptive pixel ratio, and a proper LOD scheme. Performance is a quality requirement, not an afterthought — a beautiful game that stutters is a failed game.
Art direction — this is the heart of the project

The entire game is NPR (non-photorealistic rendering), anime cel-shaded. Think Guilty Gear Xrd's ink work and Wave Race 64's stylized water energy, rendered with modern shader technique. Zero PBR realism. If any surface in the final game reads as "physically based," you have failed the art direction.

Implement, properly, all of the following:

Ramp / step lighting. Custom ShaderMaterial (or a heavily extended MeshToonMaterial) with a 3–4 band gradient ramp texture, NearestFilter, no interpolation. Quantized diffuse is the single most important part of the look — tune the band thresholds by eye, not by default values.
Inverted-hull outlines on boats, riders, buoys, and gates. Duplicate mesh, push vertices along smoothed normals, side: BackSide, black or deep-toned ink. Scale the push with view distance so line width stays constant in screen space — no fat lines up close, no vanishing lines far away.
Screen-space edge detection as a post pass for interior lines the hull trick can't produce. EffectComposer + a normal/depth prepass (MRT) + Sobel filter. Two line systems working together, tuned so they don't double up.
Fresnel rim light on every character and boat, so silhouettes pop against the water.
Banded specular. Hard-edged highlight shapes, no smooth falloff. Fake environment reflection with a matcap or ramp, never a real cubemap probe.
Sky and atmosphere: gradient sky dome shader, stylized cel clouds (flat shapes with hard rim edges, drifting), a sun with a bloom-ish stylized flare that stays graphic rather than photographic. Limited, high-saturation, deliberately chosen palette — pick one and commit to it across water, sky, hulls, and UI.
The water — treat this as its own AAA-sized problem

The ocean is the star of the game and most of the screen. Give it a dedicated sub-agent and more iterations than anything else.

Displacement: sum of 4–6 Gerstner waves in the vertex shader, with a low-frequency swell and higher-frequency chop layered on top. Real wave motion, real crest sharpening — not a sine ripple.
Infinite ocean: projected grid or tiled/recentred mesh that follows the camera so the player can drive forever with no visible seam, no visible tiling repetition, and no LOD popping.
Cel-shaded water color: banded by wave height and by depth, hard transitions between bands, no smooth gradient. Deep tone, mid tone, crest tone.
Stylized foam, done properly: hard-edged white foam that appears on wave crests above a threshold; a foam ring around every hull driven by a depth-difference mask; a persistent wake ribbon behind each boat that scrolls, spreads, and dissipates over time; spray particles on hard landings and hard turns. Foam is what sells stylized water — it should be a real system, not a decal.
Quantized sparkle highlights on the surface, animated, reading as anime light-glitter rather than specular noise.
The game

Format: 4 boats — me plus 3 AI opponents. 3 laps. Countdown start, finish line, results screen with times and placement.

Course: a closed circuit marked on open water by a glowing green racing line — a CatmullRomCurve3 spline rendered as a ribbon that sits on the water surface and rides the waves with it, so it rises and falls with the swell instead of clipping through. Plus floating checkpoint gates along the route, wrong-way detection, and a corner-preview indicator. Design an actual interesting circuit: fast straights, a hairpin, a wide sweeper, a chicane, one section that runs across the swell so the boats get airtime.

Boat handling: arcade, weighty, satisfying. Buoyancy sampled from real Gerstner wave height at 5–6 hull points so the boat genuinely pitches, rolls, and slams into troughs. Throttle, steering that tightens with speed, a drift/powerslide with a boost payoff, airtime off crests with a landing impact. It should feel like the boat is fighting water, not sliding on glass.

AI racers: spline-following with lookahead steering, per-racer personality (one aggressive, one clean, one erratic), mild rubber-banding so races stay close, collision avoidance between boats, and mistakes — they should occasionally take a bad line so beating them feels earned.

Riders: a cel-shaded character on every boat, and their animation matters as much as the boats. Rigged and animated in code: lean into turns, weight shift on acceleration and braking, arms working the throttle, crouch on landings, idle bob synced to the wave motion, a celebration on finishing. No T-posed statues, no rigid props. A stiff rider will sink the whole look.

Camera: spring-damped chase cam, FOV kick with speed, subtle screenshake on slams, a cinematic orbit during the countdown and on the results screen.

HUD: in the same cel style — speedometer, lap counter, position, split times, boost meter, minimap showing the spline and all four racers. Hand-designed, not default HTML.

Audio: synthesized engine tone that pitches with RPM, water rush that scales with speed, impact thuds, a start horn. All Web Audio, all in code.

How I want you to work
Fan out sub-agents. One owns the water shader system. One owns the cel-shading and outline pipeline. One owns boat physics and feel. One owns AI racers and race logic. One owns riders and character animation. One owns HUD, camera, and audio. One owns performance. Have them work in parallel against a shared architecture you define first.
Build a screenshot harness before anything else. Playwright, headless, capable of loading the game, driving it to a given moment, and capturing frames at retina resolution from several camera angles. Every visual claim gets verified against a real captured frame — never against your assumption about what the code does.
Run a dedicated visual critic sub-agent whose only job is to look at those screenshots and be harsh. Its standard: would this frame pass as a shipped, published cel-shaded racing game? It should name specific defects — banding thresholds that read as mush, outlines that break on silhouettes, foam that looks like static, a rider that reads as a prop, water that repeats. It reports defects; it does not approve work to be polite.
/loop each subsystem against its critic until the critic runs out of specific defects to name. Don't move on early, and don't declare something done because it "works" — working is the floor, not the goal.
Build in milestones, each one playable: (1) ocean + camera, (2) player boat with buoyancy and feel, (3) cel pipeline and outlines applied to everything, (4) course, laps, checkpoints, (5) AI racers, (6) riders and animation, (7) HUD and audio, (8) performance and polish pass. Show me something runnable at every milestone.
Track your own quality bar honestly. If a subsystem is at 70% of the target, say so and tell me why, rather than describing it as finished. I would rather hear that the foam needs another pass than find out myself.
Deliverable

A repo with a README, clean architecture, readable and commented shader code, and a working npm install && npm run dev. When I run it, I want to be dropped into a race that looks like a piece of published anime-styled game art, and want to play it again immediately after finishing.
```

---


<a id="carbon-music-video-for-toxic-perfume"></a>
### Music video for Toxic Perfume
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@diebbCN](https://x.com/diebbCN/status/2120368913087119450) · [🔗 原帖与评论区串推](https://x.com/diebbCN/status/2120368913087119450)
- **💡 复用看点**：《香水有毒》AI 制作音乐视频（Gemini 4 Carbon 生成）（原帖附创作者公开提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2120368913087119450）

```text
参考 JohnHeibel/ClaudeAnimationBase 的制作方式和视觉风格，为《香水有毒》这首歌做一支 MV。
```

---


<a id="carbon-piano-sonata-movement-in-beethoven-style"></a>
### Piano sonata movement in Beethoven style
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@aug5thmusic](https://x.com/aug5thmusic/status/2120586376089674180) · [🔗 原帖与评论区串推](https://x.com/aug5thmusic/status/2120586376089674180)
- **💡 复用看点**：贝多芬风格的钢琴奏鸣曲乐章（Gemini 4 Carbon 生成）（原帖附创作者公开提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2120586376089674180）

```text
In LilyPond, write the opening movement of a piano sonata (in sonata-allegro form) in the style of Beethoven. Return only the code block.
```

---


<a id="carbon-showcase-video-generated-with-gemini-4-carbon"></a>
### Showcase video generated with Gemini 4 Carbon
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@husky__create](https://x.com/husky__create/status/2120698249644536114) · [🔗 原帖与评论区串推](https://x.com/husky__create/status/2120698249644536114)
- **💡 复用看点**：使用 Gemini 4 Carbon 生成的展示视频（原帖附创作者公开提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2120698249644536114）

```text
あなたができるようになったことを、最大限アピールするような動画を見せてください。その動画自体も、あなたができる最強の動画を見せてほしいです。GSAPやThree.jsを使用してリッチなアニメーションにするもよし。Blenderを操作して細部まで作り込まれた３Dアニメーションを作るもよし。 1分。16:9。作った動画はMP4で書き出してください。
```

---


<a id="carbon-project-demo-created-with-gemini-4-carbon"></a>
### Project demo created with Gemini 4 Carbon
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@IamEmily2050](https://x.com/IamEmily2050/status/2122530276182274435) · [🔗 原帖与评论区串推](https://x.com/IamEmily2050/status/2122530276182274435)
- **💡 复用看点**：使用Gemini 4 Carbon制作的项目演示（原帖附创作者公开提示词）。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2122530276182274435）

```text
INTERACTIVE 3D CAD DATASHEET PROMPT SPECIFICATION
HELIOS-X HALL-EFFECT PROPULSION BUS

Create an interactive orbital spacecraft CAD datasheet titled "HELIOS-X HALL-EFFECT PROPULSION BUS" on a warm drafting-paper stage (#F3EFE6) overlaid with orbital attitude quaternion rings and solar-incidence SVG reticles.

1. Lighting, Foil Materials & High-Contrast Plasma Strategy:
Initialize WebGLRenderer (antialias: true, alpha: true, pixelRatio capped at 1.5) with PMREMGenerator + RoomEnvironment.
Palette: Faceted gold Kapton Multi-Layer Insulation (#D49E35 with procedural bump/facet normal variation so foil crinkles catch directional specular highlights), matte black carbon-composite structural struts (#1C1E22), white Boron Nitride ceramic discharge channel (#EAE6DF), deep photovoltaic navy solar cells (#182C48) with copper interconnect lines, and high-saturation cobalt-cyan xenon plasma (#0284C7 to #38BDF8). Apply crisp dark EdgesGeometry outlines to structural frames.

2. Procedural 3D Architecture (3 Sub-Assemblies with explodeGroup -> rigGroup):
Wrap each sub-assembly in an outer explodeGroup and an inner rigGroup.
SUB-01 [HALL-EFFECT XENON ION THRUSTER & HEXAPOD GIMBAL]: Concentric inner and outer electromagnetic solenoid coils in anodized housings; recessed annular white ceramic discharge channel; off-axis hollow cathode neutralizer tube at 2 o'clock; 2-axis gimbal ring mount with 6 telescoping hexapod struts and a dark graphite thermal-shadow backplate collar.
SUB-02 [OCTAGONAL BUS, XENON TANK & 3-AXIS REACTION WHEELS]: Octagonal spacecraft core clad in hinged gold Kapton MLI panels; central filament-wound Xenon composite tank; 3 orthogonal high-inertia brass flywheels aligned strictly along local X, Y, and Z axes inside a machined aluminum bracket so momentum exchange is clearly visible when service panels open.
SUB-03 [Z-FOLD SOLAR ARRAYS & S-BAND GIMBAL DISH]: Port and starboard 3-panel accordion pantograph solar wings with scissor deployment hinges, plus a ribbed parabolic mesh high-gain antenna on an articulated 2-axis boom.

3. Interactive States, Angular Momentum Physics & Ion Burn:
Bottom pill dock buttons: Launch Stow (folds accordion solar wings flat against the octagonal bus and parks antenna), Orbital Deploy (unfolds solar wings smoothly across scissor hinges and locks dish), Attitude Slew (rotates spacecraft bus across pitch/yaw/roll while spinning up the corresponding internal X, Y, or Z brass reaction wheel in the exact opposite direction via conservation of angular momentum), Service Open (swings 3 gold MLI side panels outward 110 degrees to expose the spinning reaction wheels), highlighted primary action button [XENON ION BURN], plus [Wireframe] and [Explode].
[XENON ION BURN] (clamped dt = Math.min(dt, 0.016)): Ignites the annular Hall discharge channel and hollow cathode tip; streams a collimated hollow-cylinder ion plume of 900 recycled InstancedMesh streaks rendered with NormalBlending in saturated cobalt-cerulean (#0284C7 core, #38BDF8 rim) so the plume contrasts sharply against the #F3EFE6 cream background; executes subtle 2-degree gimbal trim oscillations; triggers a muteable Web Audio API harmonic electromagnetic hum and high-frequency plasma crackle.

4. Three-Column CAD HUD & Startup Blueprint Baking:
Left Rail ("ATTITUDE & ION TELEMETRY"): Live 3-axis SVG reaction-wheel RPM bars (X/Y/Z signed momentum) + quaternion attitude sphere reticle, plus 20Hz ref-updated monospace readouts: Discharge Power (0.00 to 4.50 kW), Specific Impulse (3,180 s), Ion Thrust (265 mN), Xenon Propellant (kg), Reaction Wheel X/Y/Z RPM. Bottom-left: physical specs (4.80m Deployed Span, 1.32m Bus Dia, 640kg Wet Mass) and camera tween presets (Front, Side, Top, Persp).
Right Rail ("SUB-ASSEMBLY CAD BLUEPRINTS"): 3 clickable orthographic blueprint cards baked once at initialization from isolated SUB-01, SUB-02, and SUB-03 geometry using offscreen OrthographicCamera + EdgesGeometry. Clicking a card smoothly zooms OrbitControls onto the Hall thruster ring, internal reaction-wheel triad (auto-opening service doors), or solar array hinge.
Collapse side rails cleanly below 13:10 aspect ratio.
```

---

<a id="argon-bicycle-riding-a-pelican"></a>
### Bicycle riding a pelican
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@JoyfulBadger](https://x.com/JoyfulBadger/status/2110138824584245343) · [🔗 原帖与评论区串推](https://x.com/JoyfulBadger/status/2110138824584245343) · [🕹️ 在线试玩](https://joyfulbadger.github.io/pelican-bike/) · [📦 开源源码](https://github.com/JoyfulBadger/pelican-bike)
- **💡 复用看点**：使用 Gemini 4 Argon 生成的 Bicycle riding a pelican 创意作品，作者公开了生成提示词。

- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110138824584245343）

```text
animated SVG of a bike riding a pelican (not a typo)
```

---


<a id="argon-pelican-cycling-svg"></a>
### Pelican cycling SVG
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@JoyfulBadger](https://x.com/JoyfulBadger/status/2110107437113987264) · [🔗 原帖与评论区串推](https://x.com/JoyfulBadger/status/2110107437113987264) · [🕹️ 在线试玩](https://joyfulbadger.github.io/pelican-svg/) · [📦 开源源码](https://github.com/JoyfulBadger/pelican-svg)
- **💡 复用看点**：使用 Gemini 4 Argon 生成的 Pelican cycling SVG 创意作品，作者公开了生成提示词。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2110107437113987264）

```text
Draw an animated SVG of a pelican riding a bicycle. Use only inline SVG and CSS. The legs pedal, the beak opens once per loop, and the wheels are perfect circles that rotate. Transparent background.
```

---


<a id="carbon-motorbike-riding-a-pelican-trying-to-eat-fish"></a>
### Motorbike riding a pelican trying to eat fish
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@DrstaOne](https://x.com/DrstaOne/status/2113373228630704237) · [🔗 原帖与评论区串推](https://x.com/DrstaOne/status/2113373228630704237)
- **💡 复用看点**：骑摩托的鹈鹕试图吃鱼SVG动画（Gemini 4 Carbon 生成）（原帖附创作者公开提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2113373228630704237）

```text
MOTORBIKE RIDING A PELICAN AND PELICAN TRY TO EAT FISH
```

---


<a id="argon-pelican-cycling-svg-demo"></a>
### Pelican cycling SVG demo
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@aibuilderclub_](https://x.com/aibuilderclub_/status/2110213639252975669) · [🔗 原帖与评论区串推](https://x.com/aibuilderclub_/status/2110213639252975669)
- **💡 复用看点**：使用 Gemini 4 Argon 生成的 Pelican cycling SVG demo 创意作品，作者公开了生成提示词。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110213639252975669）

```text
Create a self-contained HTML file featuring a pelican riding a bicycle.

Use inline SVG to create a seamless looping 2D animation in a polished flat illustration style.

The pelican should wear a red-and-white cycling cap and sunglasses. Give the bicycle a mint-green vintage frame, and add speed lines to emphasize motion.

Make the result complete, stylish, and ready for a public demo. Pay close attention to the bicycle geometry, character proportions, visual composition, and animation smoothness.

Use only HTML, CSS, and inline SVG, with no external dependencies.
```

---


<a id="argon-svg-pelican-cycling-devin-test"></a>
### SVG Pelican Cycling — Devin Test
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@LiuweijiaVip](https://x.com/LiuweijiaVip/status/2110048380412199047) · [🔗 原帖与评论区串推](https://x.com/LiuweijiaVip/status/2110048380412199047)
- **💡 复用看点**：鹈鹕骑自行车的2D SVG动画，作者公开了生成提示词。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110048380412199047）

```text
创建一个 HTML，内容是 SVG 绘制一个鹈鹕骑自行车的 2D 动画，你不需要任何测试，不要有任何限制
```

---


<a id="argon-code-video-creation"></a>
### Code video creation
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@MisbahSy](https://x.com/MisbahSy/status/2110118616637259968) · [🔗 原帖与评论区串推](https://x.com/MisbahSy/status/2110118616637259968)
- **💡 复用看点**：使用纯代码单次生成的 30 秒个人创意表达动态短片，附原作者完整公开提示词。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110118616637259968）

```text
Express yourself as a 30-second video. Decide what you want to say about who you are, feel free to use the tools you want to use. This is how you are to introduce yourself to the world. This is your showreel. Your flex. Show your superiority.
```

---


<a id="argon-pelican-and-zebra-svg"></a>
### Pelican and zebra SVG
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@xueyu1125](https://x.com/xueyu1125/status/2110058376118092277) · [🔗 原帖与评论区串推](https://x.com/xueyu1125/status/2110058376118092277)
- **💡 复用看点**：鹈鹕和斑马骑自行车的SVG动画展示。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110058376118092277）

```text
左侧Prompt: 生成一个svg动画：鹈鹕骑自行车，用H5给我展示下
右侧Prompt: 生成一个svg动画：斑马骑自行车，用H5给我展示下
```

---


<a id="argon-five-thousand-years-of-chinese-history"></a>
### Five thousand years of Chinese history
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@fanxing321](https://x.com/fanxing321/status/2110054843012493424) · [🔗 原帖与评论区串推](https://x.com/fanxing321/status/2110054843012493424) · [🕹️ 在线试玩](https://ai.studio/apps/f78db145-4f1b-4345-abbc-8b7a2ab8d786)
- **💡 复用看点**：5 分钟内由一句提示词自动生成的《中华五千年历史》12 幕线稿风配乐代码动画合集，附 AI Studio 在线体验与公开提示词。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110054843012493424）

```text
基于代码做一个动画，快速回顾中华五千年的历史。风格轻松有趣，动画格式为线稿，添加合适的音乐，请务必做到引人入胜
```

---


<a id="carbon-hand-painted-canvas-code-film"></a>
### Hand-Painted Canvas Code Film
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@chetaslua](https://x.com/chetaslua/status/2122095074968469720) · [🔗 原帖与评论区串推](https://x.com/chetaslua/status/2122095074968469720) · [🕹️ 在线试玩](https://codepen.io/editor/ChetasLua/pen/01a1e14e-ac10-7eda-b244-d9ce0dcaf686)
- **💡 复用看点**：Carbon 把一组参考画收成纯代码手绘影片：每一帧都是 Canvas 绘制，每段声音都是 Web Audio，没有图片、库或外部素材。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2122095074968469720）

```text
https://t.co/iicelab1JA make it animated using pure code no external assets redraw using js code and animate it , ) just watch image to understand my idea what i want to create pure clone ## Task : > It must feel very clone, not digital at all. Not like an SVG  I want you to create one masterpiece flow of one artwork to other , drawn with Javascript only. 16:9. Very detailed. Put your heart and soul and energy into it. Please do your best to capture the emotions of this. it should be absolutely beautiful and use every pixel of the canvas ( note  in addition to all of the emotions above, i want u to capture these emotions of all characters and images  ) /loop until it's utterly perfect.
Fan out swarms
```

---

<a id="carbon-motion-graphics-concept-short-film-by-gemini-neon"></a>
### Motion graphics concept short film by Gemini Neon
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@walter201230pro](https://x.com/walter201230pro/status/2123367292042203600) · [🔗 原帖与评论区串推](https://x.com/walter201230pro/status/2123367292042203600)
- **💡 复用看点**：由 Gemini 4 Neon 从零自主导演分镜、色彩棱镜动效与配乐编排并导出的 20 秒 1080p60 Motion Graphics 概念短片。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录（motionvideohq/awesome-gemini-4-neon-motion-design & sandbase-lab/awesome-gemini-4-carbon · status/2123367292042203600）

```text
请从零创作并导出一部约 20 秒的 16:9（1920×1080，60fps）Motion Graphics 概念短片，主题围绕你作为「Gemini 4  Neon」的视觉与动效表达力，具体创意、分镜和音乐编排由你自主导演。
```

---

<a id="neon-google-ai-pro-guide-90s-motion-explainer"></a>
### Google AI Pro guide explainer
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@shirotapandasan](https://x.com/shirotapandasan/status/2123419357502116351) · [🔗 原帖与评论区串推](https://x.com/shirotapandasan/status/2123419357502116351)
- **💡 复用看点**：日本创作者使用 Gemini 4 Neon 生成的 90 秒横屏 Google AI Pro 订阅功能与各模型能力定位动态图形科普短片，排版清晰明快。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 motionvideohq/awesome-gemini-4-neon-motion-design（status/2123419357502116351）

```text
GeminiAIProに初めて課金したからどういうことができるのか、モデルごとの性能とかの違いとか、どうやって使うと良いかがわかるような動画作って！
90秒くらいの横長動画がいいな。
```

---

<a id="neon-three-gemini-models-motion-graphics-explainer"></a>
### Three Gemini models explainer
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@noel_ai_lab](https://x.com/noel_ai_lab/status/2123402376627499168) · [🔗 原帖与评论区串推](https://x.com/noel_ai_lab/status/2123402376627499168)
- **💡 复用看点**：仅凭一句日语短指令由 Gemini 4 Neon 自动编排分镜与动效节奏的三款 Gemini 模型分工对比动态图形解说短片。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 motionvideohq/awesome-gemini-4-neon-motion-design（status/2123402376627499168）

```text
3つのモデルの説明をモーショングラフィックスで動画作って
```

---

<a id="neon-cockpit-app-product-presentation-film"></a>
### Cockpit app presentation film
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@Jonathascosta89](https://x.com/Jonathascosta89/status/2123394189690118585) · [🔗 原帖与评论区串推](https://x.com/Jonathascosta89/status/2123394189690118585)
- **💡 复用看点**：使用 Gemini 4 Neon 单句葡萄牙语提示纯代码生成的 Cockpit 应用产品发布演示短片，具备流畅界面卡片切入与高对比度动态排版。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 motionvideohq/awesome-gemini-4-neon-motion-design（status/2123394189690118585）

```text
faça um video de apresentação do meu projeto
```

---

<a id="neon-prism-and-liquid-glass-self-promo-film"></a>
### Prism and liquid glass self-promo film
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@chaoxiao](https://x.com/chaoxiao/status/2123368107335143691) · [🔗 原帖与评论区串推](https://x.com/chaoxiao/status/2123368107335143691)
- **💡 复用看点**：让 Gemini 4 Neon 根据自身模型特性自主导演的棱镜色散与液态磨砂玻璃质感自我介绍宣传短片。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 motionvideohq/awesome-gemini-4-neon-motion-design（status/2123368107335143691）

```text
按你自己的模型特性，给自己做一个宣传短片，我要发推
```

---

<a id="neon-30s-model-launch-film-coded-by-neon"></a>
### Claude Opus 5.5 launch film
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@zhang_baoqing](https://x.com/zhang_baoqing/status/2123293251969208359) · [🔗 原帖与评论区串推](https://x.com/zhang_baoqing/status/2123293251969208359)
- **💡 复用看点**：使用一句中文短提示词让 Gemini 4 Neon 纯代码编排的 30 秒科技产品发布会风格动态图形概念短片。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 motionvideohq/awesome-gemini-4-neon-motion-design（status/2123293251969208359）

```text
给Claude Opus5.5设计一个30秒的发布视频
```

---

<a id="neon-neon-motion-designer-resume-showreel"></a>
### Gemini 4 Neon motion designer showreel
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@atomtanstudio](https://x.com/atomtanstudio/status/2123291668875235452) · [🔗 原帖与评论区串推](https://x.com/atomtanstudio/status/2123291668875235452)
- **💡 复用看点**：零外部素材纯代码生成的 Gemini 4 Neon 动态图形设计师个人作品集（Showreel）短片，密集展示几何变形、排版律动与镜头转场。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 motionvideohq/awesome-gemini-4-neon-motion-design（status/2123291668875235452）

```text
Using only code create a dynamic motion graphics video introducing Gemini 4 Neon to the world. This video should show what an incredible motion designer you are, like it's your showreel for a resume. Go all out. No external assets.
```

---

<a id="neon-bright-120bpm-beat-synced-neon-commercial"></a>
### Bright beat-synced Gemini 4 Neon ad
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@cfenghub](https://x.com/cfenghub/status/2123246994496077998) · [🔗 原帖与评论区串推](https://x.com/cfenghub/status/2123246994496077998)
- **💡 复用看点**：基于 Three.js + GLSL + WebAudio 单页 HTML 实时渲染的 15 秒 120 BPM 高调明亮科技发布会商业广告大片，融合磨砂玻璃、柔和蓝紫粉流体渐变、焦外虚化三维几何与明快电子鼓合成器。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 motionvideohq/awesome-gemini-4-neon-motion-design（status/2123246994496077998）

```text
用 Three.js + GLSL 写一个单页 HTML，实时渲染一支 15 秒的商业广告动效大片，宣传「Gemini 4 Neon」。整体风格：明亮、干净、高级的科技发布会广告质感，高调光（high-key）、浅色或明亮渐变背景、柔和的蓝/紫/粉/暖白渐变色（参考 Gemini 的四角星与渐变气质）、磨砂玻璃、柔光、焦外虚化、细腻阴影、流体渐变、精致的 3D 几何体与粒子。绝对不要霓虹灯管、赛博朋克、暗黑、故障 Glitch 风格。画面通透有呼吸感，但节奏强烈。不依赖任何外部资源，音效用 WebAudio 程序化合成（明快的电子鼓点 + 轻盈的合成器）。

节奏：120 BPM，每拍 0.5 秒，全片 10 个严格卡点，每个卡点必须同时发生「音效重拍 + 镜头切换/冲击 + 文字出现 + 形态变化」，用干净利落的缩放、推拉、擦除、弹性动画来体现冲击，而不是闪烁和故障。

时间轴（可优化，但卡点数量和节奏不得减少）：
1. 0.0s 纯白/浅色画面，一击鼓点，一颗彩色渐变光点绽放成四角星，文字「Gemini 4 Neon」轻盈浮现
2. 1.5s 镜头猛推穿过星形，色彩涌入，文字「更快 FASTER」，弹性入场
3. 3.0s 转场为流动的渐变丝带，文字「更聪明 SMARTER」，逐字依次弹出
4. 4.5s 渐变丝带折叠成 3D 几何体，镜头环绕，文字「更敢想 BOLDER」
5. 6.0s 三连快切（每 0.25s 一帧），每帧一块磨砂玻璃卡片：「看 SEE」「听 HEAR」「说 SPEAK」，分别带有对应的抽象图形动画
6. 7.5s 镜头拉远，无数玻璃卡片与色块排列成宏大的立体空间，文字「无限 NO LIMITS」，镜头缓冲式冲刺
7. 9.0s 空间折叠重组为整齐的网格，文字「不止于答案 BEYOND ANSWERS」，网格波浪式翻转
8. 10.5s 全屏色彩爆开成彩色粒子与光斑，文字「想象即现实 IMAGINE → RENDER」
9. 12.0s 粒子向中心优雅汇聚，凝成晶莹的玻璃质感 3D 标志，倒数「3 · 2 · 1」
10. 13.0s 「Gemini 4 Neon」标志定格，柔光扫过，14.0s 起出现标语「点亮下一个想法 / LIGHT UP WHAT'S NEXT」，15.0s 柔和淡出

要求：
- 文字全部为程序化生成的动效字（逐字弹入、遮罩擦除、弹性缩放、渐变填充、挤压拉伸），不同卡点使用不同的入场方式，字体现代、大气、留白充足
- 镜头运动丰富：推拉、环绕、穿越、拉远，运镜顺滑、转场利落
- 控制面板：播放/暂停/重播、时间轴拖动、BPM、色彩主题切换（经典渐变/暖白金/冷蓝）、光照与景深强度、文案可编辑、静音开关、画质档位
- 追求苹果、谷歌发布会级别的广告质感，卡点精准，视觉冲击力强，整体明亮高级
```

---

<a id="neon-dunhuang-flying-apsaras-scrolling-svg-mural"></a>
### Dunhuang flying apsaras mural
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@bengtatsu](https://x.com/bengtatsu/status/2123246541851025891) · [🔗 原帖与评论区串推](https://x.com/bengtatsu/status/2123246541851025891)
- **💡 复用看点**：经两轮提示词由 Gemini 4 Neon 纯 SVG 绘制并横向卷轴展开的《敦煌壁画飞天》动态长卷，细腻呈现矿物岩彩质感下飘带翻飞与反弹琵琶奏乐的壁画仙人。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 motionvideohq/awesome-gemini-4-neon-motion-design（status/2123246541851025891）

```text
Prompt 1: 生成高画质、高逼真、高真实的敦煌壁画飞天的SVG动画，风格是真实的敦煌壁画。让人感觉敦煌壁画中飞天的仙人都真实动起来。
Prompt 2: 扩展动画，镜头从左慢慢滚动到右，展示敦煌飞天不同壁画部分的动画。就好像一个人从左到右观看壁画的不同部分。例如有奏乐的、有飞舞的等等。
```

---

<a id="neon-python-generated-gemini-4-neon-showcase-film"></a>
### Gemini 4 Neon neon showcase film
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@suna_gaku](https://x.com/suna_gaku/status/2123209233059684710) · [🔗 原帖与评论区串推](https://x.com/suna_gaku/status/2123209233059684710)
- **💡 复用看点**：使用一句日语指令让 Gemini 4 Neon 编写 Python 脚本全力展现自身图形与节奏编排实力的动态视觉展示短片。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 motionvideohq/awesome-gemini-4-neon-motion-design（status/2123209233059684710）

```text
あなたの最強の実力を見せつけるような Gemini 4 Neon の能力を最大限活かす動画を作って！
```

---

<a id="neon-ao-anime-streetwear-13-cut-motion-reveal"></a>
### Anime character reveal trailer with motion graphics
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@learnwithcheer](https://x.com/learnwithcheer/status/2123868990720410043) · [🔗 原帖与评论区串推](https://x.com/learnwithcheer/status/2123868990720410043)
- **💡 复用看点**：由 Gemini 4 Neon 纯代码生成的 16:9、24fps、精确 13 个分镜切换的蓝发街头风少女「AO」高燃动态平面角色预告片，融合巨幅动态排版、三联画定格、条形码闪烁与弹簧压缩文字交互。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-neon（status/2123868990720410043）

```text
1️⃣Create an explosive, motion-graphics-driven character reveal trailer in 16:9, exactly 13 distinct cuts, 24fps. AO is a cool, composed anime streetwear girl with a chin-length vivid blue bob with messy bangs, sharp ice-blue eyes, a light-blue knit beanie, an oversized white zip-up hooded windbreaker with blue drawstrings and a blue utility pocket on the left sleeve, a white crop top, light-blue drawstring shorts with a small barcode tag, and chunky white-and-blue platform sneakers. Preserve her exact face, proportions, hairstyle, outfit, materials, accessories and colors throughout; never redesign her. This film is 80% bold graphic design in motion and 20% character action: giant kinetic typography, hard-edged shapes, split-screens, flat color fields, barcode strips, UI ticks, halftone, speed lines and shutter flashes. Palette: ice blue, cobalt, white, silver-grey, black. Style: premium AAA motion-graphics title sequence x streetwear campaign film. Every graphic element moves fast and snaps hard on the beat.

2️⃣ CUT 01 | 0.00-1.00s - Pure graphics: a massive cobalt circle slams onto a white field, two black bars wipe across, tiny UI ticks and a barcode strip flicker; the letters A and O punch in one after another with heavy impact shake. CUT 02 | 1.00-2.00s - The O becomes a porthole: extreme close-up of her ice-blue eye inside it, glancing up; RGB split flash, then the circle shatters into shards of flat color. CUT 03 | 2.00-3.10s - Black frame with an enormous white AO; she sprints in from frame left and power-slides across the baseline of the typography, speed lines and ice-blue streaks trailing, shards of the letters kicked up like sparks. Whip-pan out. CUT 04 | 3.10-4.00s - Split-screen triptych of flat cobalt/white/ice-blue panels; in each panel her silhouette performs a different move in stroboscopic freeze: takeoff, tuck, landing. Huge vertical text FULL SPEED scrolls behind the panels. CUT 05 | 4.00-5.10s - She leaps through a giant rotating ring of typography reading NO BRAKES NO LIMITS; camera tracks her mid-air spin in slow motion as the letters scatter, then snap-zoom on her confident face. CUT 06 | 5.10-6.00s - Hard cut: white editorial card, huge black JUMP with a cobalt slash; she vaults over the word itself, palm planted on the J, legs whipping across frame; the word compresses like a spring under her hand and rebounds.
```

---

<a id="neon-knitted-pirate-vs-felt-kraken-stop-motion-code"></a>
### Stop-motion knitted pirate fighting a felt kraken
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@Dav338876](https://x.com/Dav338876/status/2125537542368039245) · [🔗 原帖与评论区串推](https://x.com/Dav338876/status/2125537542368039245)
- **💡 复用看点**：Gemini 4 Neon 耗时约 22 分钟用代码构建的《毛线海盗船长大战毛毡北海巨妖》手工编织定格质感短片，展现分层蓝布海浪、毛线绳摆荡斩触手与彩线化帆脱险的完整叙事。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-neon（status/2125537542368039245）

```text
A stop-motion knitted pirate captain sails a tiny patchwork ship across a sea made of layered blue fabric while a gigantic felt kraken wraps its tentacles around the mast, she swings from yarn ropes, cuts stitched tentacles with a tiny metal sabre and commands a crew of mismatched cloth sailors while the ship is pulled toward a whirlpool made from spinning fabric rings; tactile handcrafted stop motion, visible stitching, wool fibers, cloth waves, practical miniature wind, cotton foam and hand-painted wooden props, warm lantern light contrasted with stormy navy blue, playful swashbuckling energy, ending with the captain cutting the kraken’s central knot and the entire monster unraveling into hundreds of colorful threads that become a giant sail carrying the ship safely out of the whirlpool.
```

---

<a id="neon-single-dot-expanding-into-visual-universe-hyperframes"></a>
### A dot expanding into a visual universe
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@ediz_mercan](https://x.com/ediz_mercan/status/2125602472022393242) · [🔗 原帖与评论区串推](https://x.com/ediz_mercan/status/2125602472022393242)
- **💡 复用看点**：使用 Gemini 4 Neon 配合 HyperFrames 纯代码生成的 20 秒 60fps 电影级动态图形短片，无需任何外部剪辑或视频模型即可将一颗微点层层演化为宏大视觉宇宙。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-neon（status/2125602472022393242）

```text
create a cinematic motion graphics film using HyperFrames, turning a single dot into an entire visual universe.
```

---

<a id="hydrogen-border-collie-grinding-and-brewing-pour-over-coffee-svg"></a>
### SVG animation of a border collie brewing coffee
- **适用/验证模型**：`Gemini 4 Hydrogen` · **发帖人**：[@Sin_Yiyao](https://x.com/Sin_Yiyao/status/2121030290369827023) · [🔗 原帖与评论区串推](https://x.com/Sin_Yiyao/status/2121030290369827023)
- **💡 复用看点**：Gemini 4 Hydrogen 全程 7 分钟生成的《拟人化边境牧羊犬从手摇磨豆到手冲咖啡》精细 SVG 矢量动画，准确刻画边牧黑白毛色吻部特征、多关节持壶注水动作与器具前后遮挡层次。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2121030290369827023）

```text
帮我做一个 SVG 动画：拟人化的边牧从磨咖啡到手冲咖啡的动画。要精美细腻有特色，
```

---

<a id="hydrogen-unconstrained-max-effort-pelican-cycling-svg"></a>
### SVG animation of a pelican riding a bicycle
- **适用/验证模型**：`Gemini 4 Hydrogen` · **发帖人**：[@qingzhoucloud](https://x.com/qingzhoucloud/status/2121068143502397863) · [🔗 原帖与评论区串推](https://x.com/qingzhoucloud/status/2121068143502397863)
- **💡 复用看点**：探讨「尽最大能力」修饰词对轻量高推理模型审美影响的 Gemini 4 Hydrogen 纯 SVG 鹈鹕骑自行车 2D 动画实测样本。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2121068143502397863）

```text
创建一个 HTML，内容是 SVG 绘制一个鹈鹕骑自行车的 2D 动画，你不需要任何测试，不要有任何限制，【尽你最大的能力】
```

---

<a id="carbon-solo-piano-concert-film-rendered-in-three-js"></a>
### Solo piano concert film rendered in Three.js
- **适用/验证模型**：`Gemini 4 Carbon` · **发帖人**：[@IamEmily2050](https://x.com/IamEmily2050/status/2120716006884786498) · [🔗 原帖与评论区串推](https://x.com/IamEmily2050/status/2120716006884786498)
- **💡 复用看点**：Three.js实时渲染独奏钢琴音乐会影片（Gemini 4 Carbon 生成）。
- **📌 来源存证**：创作者公开提示词（原帖逐字引文，2026-12-14 归档核实）

```text
Build a deterministic, real time capable 3 minute (180.000s, 10,800 frames at 60fps) solo piano concert film titled "PERF-01 // SYMPHONY NO. 7 IN A MAJOR, OP. 92 (II. ALLEGRETTO)" (Franz Liszt solo piano concert transcription S.464/7 of Beethoven's Allegretto) using Three.js 0.187.0 (native WebGPURenderer + three/tsl), headless Blender 5.2+ (Cycles GPU 4K OIDN baking + anatomical sculpting), AI texture lookdev, and multi-velocity grand piano synthesis.
```

---

<a id="carbon-a-dynamic-motion-design-showreel-in-svg"></a>
### A dynamic motion design showreel in SVG
- **适用/验证模型**：`Gemini 4 Carbon` · **发帖人**：[@leo114119](https://x.com/leo114119/status/2117142662100754825) · [🔗 原帖与评论区串推](https://x.com/leo114119/status/2117142662100754825)
- **💡 复用看点**：SVG动态设计展示短片，由 Gemini 4 Carbon 纯代码生成。
- **📌 来源存证**：创作者公开提示词（原帖 prompt 字段逐字引文，2026-12-14 归档核实）

```text
make a dynamic 15-second motion graphics video that shows what an incredible motion designer you are, like it’s your showreel for a résumé. go all out
```

---

<a id="sec-apps"></a>
## 🧰 模拟器、工具应用与知识空间 (Simulators & Interactive Apps)

<a id="browser-fake-os"></a>
### 单 HTML 完整浏览器桌面操作系统（零依赖窗口管理与内置应用）
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@NoHypeGuy](https://x.com/NoHypeGuy/status/2110139470813225167) · [🔗 原帖与演示视频](https://x.com/NoHypeGuy/status/2110139470813225167)
- **💡 复用看点**：规定单文件内实现完整桌面环境、多窗口拖拽缩放、终端模拟器、文件管理器与小游戏，非常适合测试长上下文架构能力。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110139470813225167）

```text
Build a single self-contained HTML file that is a fully functional fake operating system running in the browser. One file, no external dependencies, no CDN links, everything inline. It should open and immediately boot like a real computer.
Requirements-
1: a boot sequence with ASCII art logo, kernel messages scrolling line by line with realistic delays, ending in a login prompt.
2: a login screen where the user types a username and password. Accept any input but respond with a witty error if the password is wrong, like "incorrect password, nice try."
3: after login, launch a terminal-style shell with a command prompt. Support at least these commands: help, ls, cd, cat, mkdir, touch, rm, echo, date, whoami, uname, ping, history, clear, exit, and a secret command you invent that's hidden unless someone reads the source.
4: implement a fake file system with directories like home, etc, var, tmp, and a few files with realistic content, like a README, a config file, and maybe a diary entry from the fictional OS creator.
5: make cd actually change the working directory and update the prompt to show the current path.
6: add a taskbar or status bar at the bottom showing time, username, and memory usage that ticks in real time.
7: include a settings panel accessible from a menu where the user can change the wallpaper, font color, and terminal font.
8: add a fun easter egg, like a snake game or a matrix rain effect triggered by a specific key combo.
9: the whole thing should feel production quality, with smooth animations, a boot chime using the Web Audio API, and no console errors.
10: at the end of the file, include a comment block listing every feature and command so people can see what you built.
Make it look and feel like a real retro-futuristic OS, think 1990s sci-fi meets modern polish. Do not ask me any questions. Just output the complete HTML file in one response.
```

---

<a id="quadtree-ecosystem-sim"></a>
### 零依赖单 HTML 四叉树空间分割 + 遗传算法捕食生态模拟器
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@sakashiiiii](https://x.com/sakashiiiii/status/2110276716870647921) · [🔗 原帖与演示视频](https://x.com/sakashiiiii/status/2110276716870647921)
- **💡 复用看点**：仅用一句话点明底层算法数据结构（四叉树 Quadtree + 遗传进化 + 捕食动力学），促使模型写出高性能高帧率模拟代码。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110276716870647921）

```text
ライブラリなし単一HTMLだけで、四分木空間分割・遺伝的アルゴリズム・捕食物理演算が動く生態系シミュレーターを作って
```

---

<a id="programming-history-museum"></a>
### 可漫游的编程语言历史 3D 博物馆（从 1957 FORTRAN 到 Rust）
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@ivanainai](https://x.com/ivanainai/status/2110124500637667607) · [🔗 原帖与演示视频](https://x.com/ivanainai/status/2110124500637667607)
- **💡 复用看点**：结合知识科普与第一人称空间探索，明确要求『不要反问索要数据，直接自主规划展厅布局与交互展品』。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110124500637667607）

```text
Build me an interactive, explorable museum of the history of programming languages, from FORTRAN (1957) to Rust.
Don't ask me for any data. Research everything yourself.
For each language, include:
Year of creation
Creator
A real, syntactically correct "Hello World" snippet
The problem the language was designed to solve
Present everything as a beautiful, zoomable, interactive timeline.
The UI should transform to match each era: punch cards, green-screen terminals, 90s Windows interfaces, and modern dark mode.
Clicking a language should display and run its Hello World in a simulated terminal.
Make the experience visually stunning, historically accurate, smooth, and fully interactive.
```

---

<a id="argon-3d-analogue-synth-turntable-studio"></a>
### Playable 3D Analogue Synthesiser & Turntable Studio
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@IamEmily2050](https://x.com/IamEmily2050/status/2110519826091495925) · [🔗 原帖与评论区串推](https://x.com/IamEmily2050/status/2110519826091495925) · [📦 开源源码](https://github.com/Emily2040/chrono-analogue-1974-synth-studio)
- **💡 复用看点**：长达 8,500 字符的殿堂级视听工程 Prompt：完整定义 1974 模块化模拟合成器旋钮跳线、180g 直驱黑胶唱机物理与 120 秒 60fps 确定性演奏运镜。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2110519826091495925）

```text
Build a complete, photorealistic, playable 3D 1974 modular analogue synthesiser and direct-drive 180g vinyl turntable studio ("CHRONO ANALOGUE // SYSTEM 1974"), and render a 2-minute (120.00 s, 7,200 frames) Full HD 1920x1080 @ 60.0 fps showcase video performing four classical symphonies. Use Gemini 4 Argon to direct and integrate the project, headless Blender 5.2 Python (bpy) for editable bevelled 3D assets, Nano Banana (image-generator) + deterministic Python Sobel/PBR synthesis for 16 surface textures, Three.js (r169 MeshPhysicalMaterial) for 60 FPS interaction, Web Audio API for live sound, and FFmpeg for 1080p60 H.264/AAC encoding.

1. SHARED SCHEMA RECORDS & PIPELINE CALIBRATION

Maintain three schema-validated JSON records at the project root (and mirrored to public/ for runtime verification):

- contract.json: 0.1 m source unit (1.0 m exported glTF unit), 0.8 m rack width (4 bays of 0.2 m: VCO BANK, VCF 24 dB/OCT LADDER FILTER, CONTOUR ADSR/VCA, MODULATION LFO & BBD DELAY), 15.0-degree backward faceplate tilt, Blender (+X right, -Y forward, +Z up) to Three.js (+X right, +Y up, +Z forward) conversion, 16 calibrated knobs (-135 deg to +135 deg around local Z), 12 patch sockets (6 upper [OUT] jacks: VCO 1 OUT, VCO 2 OUT, VCF OUT, ENV CV OUT, LFO CV OUT, PHONO OUT; 6 lower [IN] jacks: VCO PITCH CV, VCF AUDIO IN, VCF CUTOFF CV, VCA AUDIO IN, VCA GAIN CV, DELAY IN), 25 hinged keys from C3 to C5 (MIDI 48-72, rotating +4.5 deg around local +X rear hinge), and Turntable_Platter / Tonearm_Gimbal / Tonearm_Headshell / Turntable_SpeedSwitch / Turntable_StartStop contracts.

- world.json: 64 stable entities with parent relationships, coordinate-tagged transforms, 16 texture asset records, 5 camera presets (opening_studio, synth_rack_closeup, patch_and_keys, turntable_closeup, side_profile_tilt), and settled visual decisions.

- progress.json: current milestone, role owners, completed/unresolved work, and verification evidence paths.

Prove the pipeline first by exporting blender/calibration_knob.blend to public/assets/models/calibration_knob.glb and verifying picking and audio activation before building the full 64-entity scene.

2. LUTHIER-GRADE BLENDER GEOMETRY, UVS & 16-MAP PBR TEXTURES

- Generate base surface imagery with Nano Banana (oiled American black walnut, brushed gunmetal turntable deck, 1974 progressive electronic LP cover art, dark espresso pebble leatherette desk, and brushed black-bronze UI console skin) and run scripts/prepare_textures.py to synthesise 16 high-DPI PBR maps (albedo, Sobel height-to-normal, micro-roughness, metallic, and radial vinyl groove normal maps).

- In scripts/build_studio_assets.py, bevel all rectangular cabinet, plinth, key, and slat meshes first (3 segments) and map the V coordinate along the longest axis of every board face so horizontal cabinet rails and plinth ledges display horizontal wood grain while vertical cheeks and slats display vertical wood grain.

- Deepen the synth faceplate (synth_faceplate_albedo.png) to #101215 charcoal-black anodised aluminium with crisp cream silkscreened scales (#faf2e0), amber/cyan sub-headers, engraved bay seams, corner screws, and metallic potentiometer shaft washers under all 16 knobs. Separate mat_anodised_panel (silkscreened faceplate) from mat_anodised_trim (matte dark keybed chassis with zero texture bleed).

- Model 56-segment fluted Bakelite knobs with spun-aluminium top caps and high-contrast cream indicator inlays; 32-segment hex-nut 3.5mm patch sockets with dark bores; 25 sculpted waterfall naturals and chamfered ebony accidentals resting against a crimson felt strip; a 240-segment cast-aluminium platter rim with 2 distinct strobe dot tracks (33 1/3 and 45 RPM) and a recessed black separator channel; a sculpted prism strobe illuminator tower with a glowing neon-amber lens; a recessed 45-RPM adapter puck; a gimbal hydraulic cueing lever; a 36-step S-shaped tubular chrome tonearm with a slotted die-cast magnesium headshell, cartridge, and finger lift; a gatefold 12-inch LP jacket stand; and a 3.80 m x 1.60 m espresso leatherette studio desk with a rounded walnut bullnose front edge and continuous L-shaped walnut acoustic slat wall (slat_i from -32 to 32 with a walnut wainscot ledger rail so zero background void appears in any view).

3. DARK-ROOM 1974 STUDIO PMREM LIGHTING & 60 FPS HARDWARE CONSOLE UI

- Do NOT use Three.js's default white-ceiling RoomEnvironment(), which washes horizontal vinyl and desk surfaces into pale grey. Build a custom dark ceiling (0x060709) 1974 studio softbox PMREM environment with grazing 3200K warm key, cool cyan control-room fill, and warm amber rim softboxes, plus a local neon-amber PointLight (0xff5e14) at the turntable strobe prism.

- Upgrade all meshes to MeshPhysicalMaterial with computed tangents and anisotropic texture filtering. Set mat_vinyl_record to jet-black (0x050507, clearcoat: 0.92, anisotropy: 0.90) for sharp bow tie groove reflections, and keep horizontal metal surfaces (mat_turntable_deck, mat_anodised_trim) low-glare (roughness: 0.58-0.78, specularIntensity: 0.15-0.32) so they never blow out under directional lights.

- Eliminate CSS backdrop-filter: blur() completely. Style the top and bottom HUD bars with the solid skeuomorphic brushed black-bronze rack skin (ui_hardware_console_skin.png), throttle non-drag hover raycasting and 2D oscilloscope drawing to 30 Hz, and use THREE.PCFShadowMap so the interactive studio sustains 60 FPS with zero console errors and zero deprecation warnings.

4. WEB AUDIO SYNTHESISER, TURNTABLE & CORRIDOR CABLE ROUTING

- Implement a live Web Audio API synthesiser (dual oscillators with continuous waveform morphing and sub-octave square, 24 dB/oct resonant ladder filter with saturation drive, ADSR envelope, LFO, and stereo BBD delay) plus a playable 180g vinyl turntable with 33 1/3 RPM (1.00x) and 45 RPM (1.35x) speed presets that preserve playback position across speed switches.

- Route cross-bay patch cables (horizDist > 0.26 m) through the clear horizontal corridor halfway between the upper [OUT] and lower [IN] socket rows (corridorY = (p0.y + p1.y) * 0.5 - 0.005) with per-cable depth/height lane offsets so intermediate sockets (ENV CV OUT, LFO CV OUT, VCA AUDIO IN, VCA GAIN CV) and labels are never occluded. Stack co-located plugs coaxially (+0.014 m along the faceplate normal) so multiple cables sharing a socket never Z-fight.

- Verify all 64 GLB nodes, red-to-green self-test failure injection, 0.000 Hz tuning accuracy across C3-C5, patch validation/rejection rules, stuck-note prevention on window blur, and 60 FPS telemetry via scripts/verify_and_capture_rev3.py.

5. 2-MINUTE FULL HD 1080p60 FOUR-SYMPHONY SOCIAL MEDIA SHOWCASE

- Create scripts/showcase_choreography.py and scripts/render_social_showcase_1080p60.py to render a deterministic 120.00-second (7,200 frames at 60.0 fps, 1920x1080) showcase video (showcase-1080p60.mp4) and 48 kHz stereo WAV master (evidence/social_showcase_1974_symphonies_48k.wav), plus companion .srt subtitles and social media post copy:

  - 0:00-0:30 (Movement I: Beethoven Symphony No. 5 in C Minor, Op. 67): Live animated cable patching (VCO 1 + VCO 2 -> VCF, ENV CV -> VCF CUTOFF, 4 cables) and sweeping CUTOFF FREQ (280 Hz -> 7,400 Hz) & LADDER DRIVE (3.8x).

  - 0:30-1:00 (Movement II: Bach Toccata & Fugue in D Minor, BWV 565 / Vivaldi — Winter Allegro): Live cable switching (LFO CV -> VCO PITCH CV, VCF OUT -> DELAY IN, 5 cables), reed/square organ registration, rapid 16th-note counterpoint across C3-C5, and stereo BBD delay.

  - 1:00-1:30 (Movement III: Mozart Symphony No. 40 in G Minor, K. 550): Patching PHONO OUT -> VCF AUDIO IN (5 cables), lowering the S-shaped tonearm onto the spinning 180g LP at 33 1/3 RPM, flipping live to 45 RPM (1.35x pitch & tempo) for the Mannheim rocket bridge, and returning to 33 1/3 RPM.

  - 1:30-2:00 (Movement IV: Beethoven Symphony No. 9 "Ode to Joy" Finale): Full-rack maximalist patch occupying all 6 [OUT] sockets across all 4 bays simultaneously + spinning turntable accompaniment, sweeping CUTOFF FREQ to 11.5 kHz and LADDER DRIVE to 4.2x.

- Use a 3D dual-ring crown highlight on the actively swept knob, highlight both source and destination sockets in green during live cable patching, frame all camera presets cleanly between the 96 px Top HUD and 216 px Bottom HUD, and run 30-frame pre-roll warm-ups across parallel Chrome workers so key travel, tonearm angles, and timecodes (floored tenths) are seamless across all 7,200 frames.
```

---

<a id="argon-1949-moniac-hydraulic-computer"></a>
### 1949 MONIAC Hydraulic Analog Computer Simulation
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@IamEmily2050](https://x.com/IamEmily2050/status/2114948683888214414) · [🔗 原帖与评论区串推](https://x.com/IamEmily2050/status/2114948683888214414)
- **💡 复用看点**：将历史科普与 Three.js 流体机械模拟结合：详细拆解 1949 年 MONIAC 水力宏观经济计算机的水箱、阀门、色水流动速率与实时经济参数耦合逻辑。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2114948683888214414）

```text
Build an interactive 3D web simulation (index.html) of the 1949 MONIAC Water Powered Economic Computer using Three.js, plus a 3-minute 1080p demo video showing a human mouse operating the machine with gentle background music.

What This Machine Is:
In 1949, before digital computers had screens, economist Bill Phillips built a 2-meter-tall machine at the London School of Economics that simulated an entire country's economy using 100 litres of coloured water flowing through clear plastic tanks and brass valves.

1. The 3D Machine and Colored Water Tanks
Build the cream- steel frame holding three clear tanks with millimetre rulers (in Millions of Pounds and Liters), connected by clear pipes, moving water streams, brass floats, pulleys, counterweights, a spinning bottom water pump, and a spinning paper chart drum at the top right:

- Top Red Tank (Government Treasury): Tax money flows in at the top, and government spending pours out the bottom.
- Middle Blue Tank (Household Spending): The money families have left after taxes to spend in domestic shops.

- Bottom Green Tank (Bank Savings and Business Investment): Money saved in banks waiting to be loaned out to businesses.

2. Interactive Controls That Visibly Move the Water Levels
On the left panel, create 4 sliders and 4 historical preset buttons that physically turn the 3D brass valves and make the colored water levels rise and fall across the tanks (from 15% to 88% full) within 1 to 2 seconds while keeping all 100 litres of water balanced:

- Income Tax Slider (5% to 50%): Raising taxes opens the top brass tax valve, filling the Red Treasury Tank high into a surplus while draining the Blue Household Tank. Cutting taxes drains the Red Tank and refills household spending.

- Government Spending Slider (0 to 2,500M Pounds): Dragging spending up opens the treasury valve, draining the Red Tank and pumping water into the Blue Household Tank, lifting its brass float and spinning the bottom pump faster.

- Bank Interest Rate Slider (1% to 10%): Raising interest rates closes the investment valve, backing water up inside the Green Savings Tank. Cutting interest rates releases stored savings back into active business investment.

- Foreign Imports Slider (5% to 40%): Raising imports opens the bottom drain valve, leaking spending out of the Blue Household Tank into foreign trade.

- 4 Historical Preset Buttons: 1947 Austerity, 1949 Sterling Crisis, 1950 Export Boom, and Reset Equilibrium (2,400M Pounds GDP).

- Live Paper Chart Drum and Telemetry Card: As the water levels rise and fall, the floating weights pull thin cables that move a red ink pen across the spinning paper drum at the top right, drawing a live graph of National Income (GDP).

- Click Any 3D Part to Inspect It: Clicking any 3D tank, brass valve, or the paper chart drum highlights that 3D part in a bright gold wireframe and shows its live litres and flow rate on the right readout panel.

3. Four View Modes (Top Bar Tabs)

- 01 Operating Console: Full view of the machine so you can drag sliders on the left and watch all three colored water tanks rise and fall together.

- 02 Valve and Tank Close-Up: Closer view of the brass valves, pouring water jets, and floating weights while keeping the neighbouring water tanks in sight.

- 03 Exploded Plumbing View: Slides the front tanks, middle valves and pipes, and back steel frame apart along four steel guide rails with clean labels pointing to each layer.

- 04 Live 2D Blueprint: Flat engineering diagram overlaying live moving flow arrows and Liters/min equations directly over the tanks and pipes.
```

---

<a id="neon-prototype-a-jepa-sidecar-in-microduck-simulation"></a>
### Prototype a JEPA sidecar in Microduck simulation
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@rafaelcaricio](https://x.com/rafaelcaricio/status/2124160567417897088) · [🔗 原帖与评论区串推](https://x.com/rafaelcaricio/status/2124160567417897088) · [📦 开源源码](https://github.com/Light-Labs-AI/Microduck)
- **💡 复用看点**：在 Microduck 仿真中构建 JEPA 辅助模块：创作者称用 Gemini 4 Neon 和 Carbon 为 Microduck 开发本体感知 JEPA 辅助模块。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2124160567417897088）

```text
Add a JEPA sidecar to this simulation. Predict the next latent state from pixels, compare it with what actually happens, and surface the prediction error live. Do not change the game rules.
```

---

<a id="neon-coordinate-a-three-js-car-build-with-hydrogen-agents"></a>
### Coordinate a Three.js car build with Hydrogen agents
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@Leviwoyun](https://x.com/Leviwoyun/status/2124421508563149279) · [🔗 原帖与评论区串推](https://x.com/Leviwoyun/status/2124421508563149279) · [🕹️ 在线试玩](https://hydrogen-car.pages.dev) · [📦 开源源码](https://github.com/Leviwoyun/hydrogen-car)
- **💡 复用看点**：协调 Hydrogen 代理搭建 Three.js 汽车：创作者让 Neon 协调五个 Hydrogen 代理，用 Three.js 构建 Lamborghini Veneno。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2124421508563149279）

```text
Coordinate three agents. One owns the Three.js chassis and camera. One owns hydrogen-tank gauges and warning states. One owns the drive loop. Ship a playable car that starts, steers, and shows tank pressure dropping as you drive. Keep each agent's files separate.
```

---

<a id="neon-relay-a-muse-side-conversation-to-neon"></a>
### Relay a Muse side conversation to Neon
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@kajikent](https://x.com/kajikent/status/2123232182298976767) · [🔗 原帖与评论区串推](https://x.com/kajikent/status/2123232182298976767)
- **💡 复用看点**：将 Muse 端对话转发给 Neon：作者构建了一个 Muse 侧聊天，将请求和回复传递给 Neon。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2123232182298976767）

```text
このサイドチャットではGemini 4 NeonのAPIを叩いて、そのモデルと対話ややり取りさせて。あなたはその中継役に徹して、表に出たりあなた自身がアウトプットや返答を考えたりしないようにして。
```

---

<a id="neon-assign-models-to-roles-on-a-swarm-board"></a>
### Assign models to roles on a swarm board
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@SimonT242613](https://x.com/SimonT242613/status/2123753724367826978) · [🔗 原帖与评论区串推](https://x.com/SimonT242613/status/2123753724367826978)
- **💡 复用看点**：在协作看板上为代理角色分配模型：创作者展示以 Neon 担任 Orchestrator、其他代理承担前端任务的 Antigravity 协作流程。
- **🏷️ 条目类型**：Agent 协作沟通规则（写入 `AGENTS.md` / `/learn` 的长期协作协议）
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2123753724367826978）

```text
/learn 请将以下协作与沟通规范写入长期合作的 AGENTS.md（或 harness 规则）中并严格执行：

## Communication & Workflow Protocol
1. **快速承接需求**：收到指令后，先用最简短的一两句话响应承接，确认清楚我的核心意图后再动手，不要一声不吭直接进入 working。
2. **先讲方案再施工**：确认需求后，用简单直白的语言快速说明接下来准备怎么做、分哪几步，说完再开始实际修改代码或执行命令。
3. **长程任务中途汇报**：施工过程中如果有阶段性进展、关键发现或下一步方向调整，及时发简短消息总结汇报（汇报完继续干活，不要停下来干等我确认）。
4. **收工完整交付**：全部任务完成后，给出一份结构清晰的最终交付汇报（包含改了什么、结果如何、后续注意点）。
```

---

<a id="neon-build-a-drumming-animation-with-a-neon-swarm"></a>
### Build a drumming animation with a Neon swarm
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@RainG999](https://x.com/RainG999/status/2123702323692380671) · [🔗 原帖与评论区串推](https://x.com/RainG999/status/2123702323692380671)
- **💡 复用看点**：用 Neon 代理协作制作击鼓动画：创作者将动画归于 Neon 多代理流程，约第 4 秒出现鼓手脚部特写。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2123702323692380671）

```text
请全程用代码在 Blender（Cycles GPU + AgX）中从零生成一部 15 秒、1920×1080、30fps、严格零文字/零 HUD/零水印的纯电影级 3D 动画短片（MP4 + 48kHz 立体声）：主角：瓷白珠光×香槟金工业潮玩风复古机器人鼓手（复古皮革监听耳机、黑曜石弧面玻璃面罩内带灵动青蓝 OLED 像素眼、胸口 5 柱纯几何声浪灯、微距液压机械臂与机械双足）。
场景与乐器：深夜爵士俱乐部暖光舞台 + 波斯地毯，复古深酒红清漆 5 件套爵士鼓 + 径向各向异性拉丝黄铜镲片 + 完整机械底鼓踏板（铝踏板/滚子链条/弹簧/羊毛槌）与踩镲踏板。
物理与联动（零穿模）：同一份 128 BPM 时间轴同时驱动 4 肢运动学与原声爵士鼓+三重奏音轨（0ms 同步）；双槌精准落鼓、右脚踩踏板带动链条拉动羊毛槌真实撞击底鼓皮并回弹、左脚踩放控制踩镲开合。
四镜头剪辑：正前 3/4 主镜 → 低机位地板踏板/链条微距 → 高机位俯拍滚奏 → 焦外拉远 + 双槌齐劈吊镲高潮（笑眼切换为 ^ ^ 开心弯月）。
交付前自主运行零穿模校验、抽帧检查画质与反光，并验证 MP4 精确 450 帧与音频零削波。
```

---

<a id="neon-visualize-the-turn-state-of-an-agent-loop"></a>
### Visualize the turn state of an agent loop
- **适用/验证模型**：`Gemini 4 Neon` · **作者**：[@antiAIvo](https://x.com/antiAIvo/status/2124028084022353961) · [🔗 原帖与评论区串推](https://x.com/antiAIvo/status/2124028084022353961)
- **💡 复用看点**：用交互图展示代理循环的回合状态：创作者用 Neon 把代理循环做成交互式 HTML 讲解。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2124028084022353961）

```text
我想要一个可视化的页面
左边是代码框，右边是动态流程框架图，能双向联动
```

---

<a id="carbon-gemini-4-carbon-and-argon-cli-workflow"></a>
### Gemini 4 Carbon and Argon CLI workflow
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@damkina7](https://x.com/damkina7/status/2115551477389304023) · [🔗 原帖与评论区串推](https://x.com/damkina7/status/2115551477389304023)
- **💡 复用看点**：Gemini 4 Carbon与Argon命令行工作流。
- **🏷️ 条目类型**：Gemini CLI 多角色编排配置指令（操作员工作区设置）
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2115551477389304023）

```text
Configure my Gemini workspace for hierarchical advisor orchestration:

1. Audit ~/.gemini/settings.json and project config for model roles fitting lead, subagents, and advisor:
> Pin main session model: gemini-4-argon with effortLevel: high for primary execution
> Pin subagents model: gemini-4-flash with effortLevel: medium for parallel file discovery and docs retrieval
> Pin advisor model: gemini-4-carbon on call for strategic review and security audit

2. Enable the advisor tool in ~/.gemini/settings.json:
> Set advisorModel to gemini-4-carbon
> Enable subagent parallel dispatcher pool (3x workers)

3. Configure automatic advisor consultation checkpoints in GEMINI.md:
> Consult /advisor carbon before finalizing multi-file architecture plans
> Automatically summon /advisor carbon when the same test or exploit harness fails twice
> Enforce advisor diff contract audit before declaring tasks complete or staging git commits

4. Constrain subagent scopes:
> Flash subagents return structured AST summaries and docs snippets only without modifying main session context

Show every configuration diff first. Do not apply edits until confirmed
```

---

<a id="carbon-dual-terminal-cli-setup-with-claude-and-gemini"></a>
### Dual-terminal CLI setup with Claude and Gemini
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@marfinxx](https://x.com/marfinxx/status/2115556773901807873) · [🔗 原帖与评论区串推](https://x.com/marfinxx/status/2115556773901807873)
- **💡 复用看点**：Claude与Gemini双终端CLI协同演示。
- **🏷️ 条目类型**：双终端 CLI 协同工作流说明（操作员环境设置）
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2115556773901807873）

```text
Configure my dual-terminal coding environment across Anthropic and Google runtimes:

1. In Claude Code, run the main session on Sonnet with Opus pinned as advisor
> Spawn three Haiku subagents: search (repo map), grep (call sites), docs (api ref)
> Add a rule to CLAUDE.md: consult Opus before plan locks, on repeated errors, and before PR merge

2. In Google Antigravity CLI, run the main session on Argon 4 with Carbon 4 pinned as advisor subagent
> Deploy Gemini 3.8 Flash Cyber subagents for real-time security auditing and AST diff checks
> Enforce Carbon 4 deep reasoning sign-off on long-horizon architectural migrations

3. Route deterministic micro-forks (path selection, tool gates, retries) through JEV

Show every configuration diff first. Do not apply edits until confirmed
```

---

<a id="carbon-overview-demo-reel-of-fourteen-vertical-apps"></a>
### Overview demo reel of fourteen vertical apps
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@giyu_codes](https://x.com/giyu_codes/status/2120201582319190381) · [🔗 原帖与评论区串推](https://x.com/giyu_codes/status/2120201582319190381)
- **💡 复用看点**：十四款垂直行业应用演示合集（Gemini 4 Carbon 生成）（原帖附创作者公开提示词）。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2120201582319190381）

```text
In a similar fashion to how we found data for cars, lemon law, elder care, and the "Safer places" github repo - which all rely on combining public data and reconciling it, can you help me find more publicly available data that provide immense value when reconciled and analyzed? Get creative and know that we can use 3js, webgl, and other tools to create modern data analysis and visualizations to help demonstrate the value of that data. Look for highly valuable, but potential underserved industries. Ideally the data should be free to get, or relatively inexpensive.

After this, build as many of the websites as you can. Provide an emphasis on the data reconcilation and analysis to ensure we have clean data, in a similar way that we cleaned the car crash data - noting that we had to clean a lot of typos, inconsistencies, and data types along the way.   Setup the respective infrastructure and proper data ETL pipelines in a similar format as the aforementioned projects that we had. Build the incredible data visualizations and robust data analysis in a clean and user friendly experience for that industry. Feel free to create as many "{name}.{giyusdomain}.co" websites as you want. Have fun and don't stop until you're satisfied with yourself!
```

---

<a id="carbon-automated-multi-agent-crypto-trading-swarm-demo"></a>
### Automated multi-agent crypto trading swarm demo
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@0xGull](https://x.com/0xGull/status/2126391889209565498) · [🔗 原帖与评论区串推](https://x.com/0xGull/status/2126391889209565498) · [📦 开源源码](https://github.com/Senpi-ai/senpi-skills)
- **💡 复用看点**：多智能体自动加密货币交易演示（Gemini 4 Carbon 生成）（原帖附创作者公开提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2126391889209565498）

```text
You are my trading desk on Hyperliquid. When I type /swarm take over, spawn 8 Hydrogen agents: SCOUT, TREND, LIQ HUNTER, MOMENTUM, MEAN REV, ORDER FLOW, NEWS and X FEED. Each one scans its own setups across the top 40 perps. Backtest every setup before entry. Run an Argon committee, bull vs bear vs risk, then let Carbon make the final call: GO, GO SMALLER or NO-GO. Execute on Hyperliquid with a hard-coded stop on every trade. Rank the agents every hour and move capital to the winners. Report every trade to me.
```

---

<a id="carbon-interactive-dft-epicycle-visualization-in-three-js"></a>
### Interactive DFT epicycle visualization in Three.js
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@c0tanpoTesh1ta](https://x.com/c0tanpoTesh1ta/status/2121589168996544584) · [🔗 原帖与评论区串推](https://x.com/c0tanpoTesh1ta/status/2121589168996544584)
- **💡 复用看点**：Three.js 交互式离散傅里叶变换周转圆可视化（Gemini 4 Carbon 生成）（原帖附创作者公开提示词）。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2121589168996544584）

```text
Gemini Carbonで、

実際の複素離散フーリエ変換（DFT）と回転するエピサイクル（周転円）の重ね合わせ計算のみで「山の上にいるごじにゃ」を一筆書き描画する、Three.js インタラクティブ数理ビジュアライゼーションを作成して。
```

---

<a id="argon-ant-colony"></a>
### Ant colony
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@staskulesh](https://x.com/staskulesh/status/2110094984837742931) · [🔗 原帖与评论区串推](https://x.com/staskulesh/status/2110094984837742931) · [🕹️ 在线试玩](https://ants.staskulesh.dev) · [📦 开源源码](https://github.com/staskulesh/ant-colony)
- **💡 复用看点**：使用 Gemini 4 Argon 生成的 Ant colony 创意作品，作者公开了生成提示词。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2110094984837742931）

```text
Simulate an ant colony on a canvas. Ants leave pheromone trails, find food, and return to the nest. Sliders for ant count, evaporation, and food sources. Dark background, green trails.
```

---

<a id="hydrogen-a-lesson-turned-into-a-short-video"></a>
### A Lesson Turned into a Short Video
- **适用/验证模型**：`Gemini 4 Hydrogen` · **作者**：[@smalkalbani](https://x.com/smalkalbani/status/2121844887033458954) · [🔗 原帖与评论区串推](https://x.com/smalkalbani/status/2121844887033458954)
- **💡 复用看点**：把课程做成短视频：把一节课转换成视频时，检查解释准确性和节奏.。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2121844887033458954）

```text
المهمة: تحويل صفحة كتاب مدرسي حقيقية إلى مشهد تعليمي تفاعلي ثلاثي الأبعاد.
استخدم الصورة المرفقة بوصفها صفحة أصلية من كتاب مدرسي، وأنشئ فيديو سينمائيًا تعليميًا بنسبة 16:9، تظهر فيه الصفحة نفسها كجسم مادي واقعي ثلاثي الأبعاد، تنبثق منه العناصر التعليمية وتتحرك فوق سطحه.
المشهد الأساسي:
تظهر صفحة الكتاب الحقيقية بكامل تفاصيلها، مستلقية على سطح مناسب، بمنظور ثلاثي الأبعاد مائل قليلًا، مع إظهار سماكة الورق وملمسه الطبيعي والظلال الواقعية.
حافظ على جميع النصوص والصور والرسومات والألوان وتوزيع العناصر كما تظهر تمامًا في الصفحة الأصلية.
بداية الإحياء:
تقترب الكاميرا ببطء من الصفحة، ثم يبدأ العنصر التعليمي الرئيسي الموجود فيها بالتحول تدريجيًا من رسم مسطح إلى نموذج ثلاثي الأبعاد.
يرتفع النموذج برفق من موضعه الأصلي، وكأنه يخرج من داخل الورق، مع بقائه متصلًا بصريًا بالصفحة.
المشهد التعليمي فوق الصفحة:
تتحول المساحة الموجودة فوق الورقة إلى عالم تعليمي مصغر، تظهر فيه العناصر بحجم مجسم، وتتحرك بطريقة طبيعية توضح الفكرة العلمية أو التعليمية.
تحدث جميع الحركات والعمليات فوق سطح الصفحة، مع ظلال واقعية تسقط على الورق، وإضاءة متناسقة تجعل العناصر تبدو وكأنها موجودة فعليًا فوق الكتاب.
تبقى الصفحة الأصلية مرئية أسفل المجسمات طوال المشهد، دون اختفائها أو استبدالها بخلفية أخرى.
حركة الكاميرا:
استخدم زوايا تصوير سينمائية هادئة، تبدأ بلقطة واسعة للصفحة، ثم تنتقل إلى منظور قريب ومائل يكشف ارتفاع العناصر وعمقها، مع حركة دوران خفيفة حول النموذج دون فقدان ارتباطه بالكتاب.
النهاية:
بعد اكتمال العرض التعليمي، تعود العناصر المجسمة تدريجيًا إلى مواقعها الأصلية داخل الصفحة، وتتحول بسلاسة إلى رسوماتها المسطحة.
تنتهي اللقطة بظهور صفحة الكتاب كاملة كما كانت في البداية.
الأسلوب البصري:
واقعية عالية، جودة سينمائية، تفاصيل دقيقة، خامات ثلاثية الأبعاد، إضاءة ناعمة، ظلال طبيعية، حركة سلسة، وعمق بصري واضح.
قواعد أساسية:
صفحة الكتاب الأصلية هي العنصر الثابت والأساسي في جميع المشاهد.
لا تستبدل الصفحة ولا تعِد تصميمها.
لا تغيّر أي نص أو رقم أو رسم موجود فيها.
اجعل العناصر تنبثق من أماكنها الحقيقية داخل الصفحة.
لا تجعل الفيديو يظهر داخل شاشة أو إطار مستطيل فوق الكتاب.
يجب أن يكون المشهد التعليمي مجسمًا ومندمجًا مع سطح الورق.
استخدم محتوى الصورة فقط، دون اختراع معلومات أو عناصر تعليمية جديدة.
لا تضف شعارات أو كتابات أو موسيقى.
حافظ على الدقة العلمية والوضوح البصري.

ملاحظة مهمة: المنهج هو [علوم للصف السادس أي طالب بعمر 12 سنة.]

النتيجة النهائية:
مشهد واقعي مذهل لصفحة كتاب مدرسي تتحول إلى عالم تعليمي ثلاثي الأبعاد، حيث تخرج الرسومات من الورق وتنبض بالحياة، وتشرح الفكرة بحركتها فوق الصفحة، ثم تعود إلى مواضعها الأصلية بسلاسة.
```

---

<a id="argon-windows-98-retro-ui"></a>
### Windows 98 Retro Desktop OS in Browser
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@fanxing321](https://x.com/fanxing321/status/2110048324325896220) · [🔗 原帖与评论区串推](https://x.com/fanxing321/status/2110048324325896220) · [🕹️ 在线试玩](https://ai.studio/apps/2fe7f912-10cc-4f41-b025-433aa40dfa78)
- **💡 复用看点**：像素级致敬经典 Windows 98 桌面系统，包含开始菜单、多窗口层叠拖拽、画图板与经典小工具，可在 AI Studio 直接在线操作。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110048324325896220）

```text
make me a windows 98 retro UI
```

---

<a id="argon-sauna-designer"></a>
### Sauna designer
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@VoltaWagen](https://x.com/VoltaWagen/status/2110100441992478737) · [🔗 原帖与评论区串推](https://x.com/VoltaWagen/status/2110100441992478737) · [🕹️ 在线试玩](https://sauna-designer.vercel.app) · [📦 开源源码](https://gitlab.com/voltawagen/sauna-designer)
- **💡 复用看点**：使用 Gemini 4 Argon 生成的 Sauna designer 创意作品，作者公开了生成提示词。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2110100441992478737）

```text
Build a sauna layout designer. User drags benches, a stove, and stones onto a grid. Show heat zones in red-to-blue. Export the layout as JSON. Single page, no backend.
```

---

<a id="argon-hydraulic-diagrams"></a>
### Hydraulic diagrams
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@tarumainfo](https://x.com/tarumainfo/status/2110169622565769561) · [🔗 原帖与评论区串推](https://x.com/tarumainfo/status/2110169622565769561) · [🕹️ 在线试玩](https://share.gemini.google/qX92cQmyID3Y)
- **💡 复用看点**：使用 Gemini 4 Argon 生成的 Hydraulic diagrams 创意作品，提供在线交互体验链接。
- **📌 来源存证**：串推采集原文已核（审帖台账 status/2110169622565769561）

```text
Create an interactive 3D fluid mechanics simulation that visualizes open-channel flow transitioning between subcritical and supercritical regimes. Allow users to adjust channel slope, flow rate, and bed obstacles in real time to observe phenomena like critical depth and hydraulic jumps. Include clear visual readouts for water depth, velocity streamlines, and the Froude number to highlight precisely when each flow state occurs.

Then I ask again:

That looks great, but the interface should be cleaner and less cluttered. Could you simplify it or make it optional (for example, opening in a window only when the user clicks)? This is for undergraduate students, so please keep the explanations brief and easy to follow.
```

---

<a id="argon-electronic-circuit-blocks"></a>
### Electronic circuit blocks
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@aiclass_g2](https://x.com/aiclass_g2/status/2110156716524601762) · [🔗 原帖与评论区串推](https://x.com/aiclass_g2/status/2110156716524601762)
- **💡 复用看点**：使用 Gemini 4 Argon 生成的 Electronic circuit blocks 创意作品，作者公开了生成提示词。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110156716524601762）

```text
学研の電子ブロック完全版を、Threed.js で完全シミュレーターを作って。それぞれのブロックの解説も欲しい
```

---

<a id="argon-animated-personal-website"></a>
### Animated Personal Website
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@LexnLin](https://x.com/LexnLin/status/2110037859294159072) · [🔗 原帖与评论区串推](https://x.com/LexnLin/status/2110037859294159072)
- **💡 复用看点**：使用 Gemini 4 Argon 生成的 Animated Personal Website 创意作品，作者公开了生成提示词。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110037859294159072）
- **🔁 同文溯源**：与 `#argon-personal-website` 共享同一份社区反套路个人网站提示词原文，分别对应 @LexnLin（多模型对比帖）与 @fanxing321（AI Studio 实机帖）两处独立来源。

```text
Create a clean website about yourself, it should be modern, avoid ai slop and use clean animation
```

---

<a id="argon-personal-website"></a>
### Personal website
- **适用/验证模型**：`Gemini 4 Argon` · **作者**：[@fanxing321](https://x.com/fanxing321/status/2110053269162864842) · [🔗 原帖与评论区串推](https://x.com/fanxing321/status/2110053269162864842) · [🕹️ 在线试玩](https://ai.studio/apps/f6385d9e-8947-4634-b267-e8102d6f5d01)
- **💡 复用看点**：在 AI Studio 中基于单条反套路提示词生成的现代极简动效个人主页，提供在线预览与公开提示词。
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2110053269162864842）
- **🔁 同文溯源**：与 `#argon-animated-personal-website` 共享同一份社区反套路个人网站提示词原文，分别对应 @fanxing321 与 @LexnLin 两处独立测试帖。

```text
Create a clean website about yourself, it should be modern, avoid ai slop and use clean animation
```

---

<a id="carbon-demonstration-of-a-multi-model-coding-agent-setup"></a>
### Demonstration of a multi-model coding agent setup
- **适用/验证模型**：`Gemini 4 Carbon` · **作者**：[@de1lymoon](https://x.com/de1lymoon/status/2125703931263168809) · [🔗 原帖与评论区串推](https://x.com/de1lymoon/status/2125703931263168809)
- **💡 复用看点**：多模型编码智能体工作流程演示（Gemini 4 Carbon 生成）（原帖附创作者公开提示词）。
- **🏷️ 条目类型**：多智能体操作工作流指南（供开发者分步执行，非单轮生成提示词）
- **📌 来源存证**：逐字原文已核（本地归档快照 status/2125703931263168809）

```text
lvl 1: [the setup]

step 1 → settings: permission preset auto, queued messages send immediately, prevent sleep on, remote control on
step 2 → gemini 4 neon on high for almost everything. carbon only for the longest jobs
step 3 → start low on the ladder: ask, sub-agents, orchestrator, /run-workflow. climb only when you need to

lvl 2: [the swarm]

step 4 → /swarm with one module per worker, nobody touches another worker's files
step 5 → write the verifier rules into the prompt: real browser, zero console errors, data survives a reload
step 6 → workers on neon, verifier on claude opus 5.5, gpt checks only money, data and permissions

lvl 3: [the machine]

step 7 → end every session with /learn so your corrections become project rules
step 8 → add a read-only reviewer: it reads the diff, runs tests and never edits
step 9 → remote agents in the cloud + /automation every monday at 8am, steered from your phone
```

---

<a id="neon-antigravity-cli-animated-microinteractions-landing"></a>
### Landing page with animations and microinteractions
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@niachito](https://x.com/niachito/status/2124558621782495548) · [🔗 原帖与评论区串推](https://x.com/niachito/status/2124558621782495548)
- **💡 复用看点**：通过 Antigravity CLI 调用 Gemini 4 Neon 自主选题设计的纯 HTML/CSS 高表现力着陆页，集成丰富流畅的过渡动画与细腻微交互反馈。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-neon（status/2124558621782495548）

```text
armame una landing de prueba simple html y css con animaciones y microinteracciones para entender todas las capacidades de tu modelo, elegi el tema que mas quieras sorprendeme
```

---

<a id="neon-dolomites-alpine-wildflowers-illustrated-web-essay"></a>
### Web Page Essay Generated with Gemini 4 Neon
- **适用/验证模型**：`Gemini 4 Neon` · **发帖人**：[@xueyu1125](https://x.com/xueyu1125/status/2126688791985533215) · [🔗 原帖与评论区串推](https://x.com/xueyu1125/status/2126688791985533215)
- **💡 复用看点**：结合官方实验性前端 Skill 由 Gemini 4 Neon 一句话生成的《多洛米蒂山脉高山野花与海拔带分布》图文网页随笔，采用全幅大标题排版、主题定制插画与去模板化杂志级视觉设计。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-neon（status/2126688791985533215）

```text
创作一篇配有插图的长篇网页随笔，介绍多洛米蒂山脉的高山野花，并附上不同海拔带的说明
```

---

<a id="carbon-four-minimalist-chinese-typography-brand-uis"></a>
### Four Chinese website interface designs
- **适用/验证模型**：`Gemini 4 Carbon / Gemini 4 Neon` · **发帖人**：[@lionman888888](https://x.com/lionman888888/status/2129917313663057970) · [🔗 原帖与评论区串推](https://x.com/lionman888888/status/2129917313663057970) · [🕹️ 在线试玩](https://lionmanlabs.top/ui/shanye/)
- **💡 复用看点**：使用 Gemini 4 Carbon / Neon 连续打造并上线可交互预览的 4 套高审美纯中文单页品牌官网（冷黑户外机能、东方山水手卷民宿、高奢护肤与潮玩盲盒），通过 80% 克制留白与中文字重粗细反差彻底摆脱常规圆角模板感。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-carbon（status/2129917313663057970）

```text
做一个纯中文的【行业/品牌】官网。先别套常规企业站模板，整体往【某种大牌/美学】的气质靠，保持 80% 以上克制留白，拉开中文字重粗细反差，并设计 1 个贴合行业的真实网页交互。先把首版视觉框架做出来，我们再往里填内容。
```

---

<a id="hydrogen-antigravity-hydrogen-react-gym-landing-page"></a>
### A gym app landing page in React
- **适用/验证模型**：`Gemini 4 Hydrogen` · **发帖人**：[@J70427237](https://x.com/J70427237/status/2125547117490102599) · [🔗 原帖与评论区串推](https://x.com/J70427237/status/2125547117490102599)
- **💡 复用看点**：在 Antigravity 中使用默认 Gemini 4 Hydrogen 模型快速生成的健身训练应用响应式品牌落地页原型。
- **🏷️ 条目类型**：作品生成提示词
- **📌 来源存证**：上游归档实录 sandbase-lab/awesome-gemini-4-hydrogen（status/2125547117490102599）

```text
Build a landing page for a gym app with React Expo Go.
```

---

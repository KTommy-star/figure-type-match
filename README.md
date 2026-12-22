# figure-type-match

Match figure labels to the surrounding text at publication size. A portable Agent Skill with a local CLI for placed-image measurement, type planning and clean PNG relabeling. No API key or document upload needed.

> **TL;DR** — 图内标签按正文实际尺寸重排：`probe` 从任意页面尺寸的 PDF 读出正文主字号，`measure` 量出图的放置宽度，`fit` / `plan` 按角色倍率换算画布字号，`render` 把矢量标签画到无字底图上；macOS、Windows、Linux 通用，全程本地运行，不需要 API key 或上传文件。

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/editorial/hero-dark.svg">
    <img src="assets/editorial/hero.svg" alt="编辑插画：figure-type-match 字标旁漂浮着图表卡片（Calibration / Input / Output）、戴着 Aa 标签的紫色小团子、微笑钢笔、星星与尺子，右上角是 NO API KEY 贴纸" width="100%">
  </picture>
</div>

<p align="center">
  <a href="https://ktommy-star.github.io/figure-type-match/"><img alt="project website: ktommy-star.github.io/figure-type-match" src="https://img.shields.io/badge/website-figure--type--match-6A45FF?style=flat-square&amp;labelColor=1B1238"></a>
  <img alt="version 1.1.0" src="https://img.shields.io/badge/version-1.1.0-6A45FF?style=flat-square&amp;labelColor=1B1238">
  <img alt="license MIT" src="https://img.shields.io/badge/license-MIT-D01E77?style=flat-square&amp;labelColor=1B1238">
  <img alt="node 22.12 or newer" src="https://img.shields.io/badge/node-%E2%89%A5%2022.12-0A8CA6?style=flat-square&amp;labelColor=1B1238">
  <img alt="tests 4 passing" src="https://img.shields.io/badge/tests-4%20passing-4124C8?style=flat-square&amp;labelColor=1B1238">
  <img alt="local only, no upload" src="https://img.shields.io/badge/local%20only-%C2%B7%20no%20upload-2E2466?style=flat-square&amp;labelColor=1B1238">
</p>

<p align="center">
  <a href="https://ktommy-star.github.io/figure-type-match/"><b>项目主页</b></a> · <a href="#快速安装">快速安装</a> · <a href="#cli">CLI</a> · <a href="#worked-example">Worked example</a> · <a href="#三步流程-workflow">三步流程</a> · <a href="#license">License</a> · <a href="#contributing">Contributing</a>
</p>

---

## 快速安装

需要 Node.js 22.12+ 与 npm，macOS、Windows、Linux 通用。PDF 测量与正文探测另需 Poppler 的 `pdfimages` 与 `pdftohtml`（macOS：`brew install poppler`；Windows：`winget install oschwartz10612.Poppler` 或 `choco install poppler`；Linux：`apt install poppler-utils`）。安装到空闲的技能目录，其他 Agent 可替换目标父目录或直接读取本仓库 SKILL.md。

~~~sh
git clone https://github.com/KTommy-star/figure-type-match.git "$HOME/.codex/skills/figure-type-match"
cd "$HOME/.codex/skills/figure-type-match"
npm ci
npm test
~~~

> 用 $figure-type-match 调整论文中单栏和跨栏图的字号，正文说明尽量一致，保留标题层级，完成后重新编译并检查。

## CLI

~~~sh
node scripts/type.cjs measure manuscript.pdf 3
node scripts/type.cjs probe manuscript.pdf 3
node scripts/type.cjs fit manuscript.pdf 3 examples/layout.json --out resolved.json
node scripts/type.cjs plan examples/layout.json
node scripts/type.cjs render examples/layout.json clean.png labeled.png
~~~

- measure 输出指定页各嵌入位图的尺寸估计。根据 pdfimages 的整数 PPI 换算，存在舍入误差。它不检测正文字号；正文主字号由 probe 估计，或从 LaTeX、Word 样式、PDF 字体信息读取。
- probe 读取指定页的页面尺寸（pt）、正文主字号估计（按文字层字符数占比最大的字号，并给出候选字号、字体族与行距）以及各嵌入位图的放置尺寸。不假设任何纸张规格，任意页面尺寸与非标准版心都按实际点数计算。需要 Poppler 的 pdftohtml（与 pdfimages 同属 Poppler）；缺失时 body 为 null 并带 note，可用 --body 手动指定。
- fit 把 probe 的结果代入布局模板：正文字号取正文主字号（或 --body 覆盖），placedWidthPt 取页面中面积最大嵌入位图的放置宽度（或 --image N 选择第 N 张），输出各行目标字号并可用 --out 写出 resolved.json 供 render 使用。若模板宽高比与图片放置宽高比不一致、或主字号占比偏低，会在 warnings 中提示。macOS 与 Windows 使用同一套命令。
- plan 根据模板输出各行目标字号及画布单位。统一使用每英寸 72 点的 PDF 单位。毫米乘 72/25.4，TeX pt 乘 72/72.27。原图裁剪时应按裁剪前完整图片的放置宽度计算。
- render 需要标签已经移除的静态 8 位 sRGB PNG，无 ICC 或旋转。底图与布局宽高比必须相同，分辨率可以不同。fonts 可写本地 TTF/OTF 路径，或写 times、arial、courier 等字体名由系统字体目录自动解析（macOS、Windows、Linux）。输出保留输入像素尺寸，文字转成矢量路径再渲染。若目标存在或标签过长、越界、重叠、缺字则拒绝输出。出错返回非零状态。PNG 可能不保留元数据。

## Worked example

A 1200-unit diagram placed at 240 PDF points needs a 50-unit font for 10-point body text. At twice that print width the same label needs 25 units. A 2400-pixel export of the first layout draws the label at 100 pixels. Changing only raster DPI metadata does not solve text sizing.

Copy [the example](examples/layout.json) and set fonts to local TTF/OTF paths or family names such as times, arial or courier, which resolve from the system font folders on macOS, Windows and Linux. Set TEST_FONT to a Latin TTF to override the font used by the rendering test. Width and height describe the coordinate grid. Each label uses center x (or left edge when left is true), baseline y, maximum width, text, optional font index, six-digit hex color and role. Roles body, compact, heading and title default to 1, 0.9, 1.16 and 1.35 times bodyPt. Override via a top-level roles map or a per-label pt value. Use separate labels for separate lines. The renderer handles simple horizontal text; use native typesetting for math and complex scripts.

The Agent handles source selection, editable document changes and visual review using the host application's tools. The CLI does not erase text, OCR a flattened image, edit a Word file or run a document compiler. Tests cover sizing, rendering and rejection of unsafe layouts. Only synthetic labels and test graphics are used.

## 三步流程 Workflow

三张透明底的浅 / 深色自适应插画，把上面的三条命令串成一条流水线。图中数值取自 [examples/layout.json](examples/layout.json)（画布 `1200 × 600`、`placedWidthPt 240`、`bodyPt 10`）、`scripts/type.cjs` 的角色倍率与 Worked example。

任意页面尺寸的文章都走同一条流水线：`probe` 从 PDF 文字层读出正文主字号与页面尺寸，`fit` 把正文大小和面积最大位图的放置宽度代入模板并写出 `resolved.json`（`--image N` 可选第 N 张图，`--body` 可覆盖字号），再交给 `render`。图尊重正文：标签按正文字号折算，图版本身不改尺寸。macOS 与 Windows 使用同一套 Poppler 工具（`pdfimages` / `pdftohtml`）。

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/editorial/measure-dark.svg">
    <img src="assets/editorial/measure.svg" alt="第 01 步 measure 插画：第 3 页论文页面里嵌着一张带选区手柄的图，放大镜里是字母 A，黄色贴纸标出放置宽度 240 pt，紫色小团子指向页面" width="100%">
  </picture>
</div>

**`01` measure** — 从 `pdfimages` 的整数 PPI 估算每张嵌入位图在版面上的放置宽高（存在舍入误差）。图中 `240 pt` 是示例布局的 `placedWidthPt`。

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/editorial/plan-dark.svg">
    <img src="assets/editorial/plan.svg" alt="第 02 步 plan 插画：字号计划卡片列出 compact 0.9×、body 1.0×、heading 1.16×、title 1.35× 四条倍率条，黄色贴纸写着 10 pt × 1200 / 240 = 50 u 并高亮 50 u，紫色小团子指向卡片" width="100%">
  </picture>
</div>

**`02` plan / fit** — 把正文字号按角色倍率换算成画布单位：`compact 0.9×`、`body 1.0×`、`heading 1.16×`、`title 1.35×`。图中 `10 pt × 1200 / 240 = 50 u` 即 Worked example 的算法；`fit` 会把 PDF 里读到的正文主字号与放置宽度自动代入这一公式。

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/editorial/render-dark.svg">
    <img src="assets/editorial/render.svg" alt="第 03 步 render 插画：微笑钢笔在图表卡片上写出高亮的 Output 标签，右侧卡片列出 render 拒绝的四种情况 overlap、clipped、missing glyph、overwrite，下方贴纸写着 clean.png 指向 labeled.png" width="100%">
  </picture>
</div>

**`03` render** — 在无字底图上把标签转成矢量路径重绘。标签重叠、越出画布、缺字，或目标文件已存在时，render 拒绝输出并返回非零状态。

## License

- **代码与脚本**：MIT，见 [LICENSE](LICENSE)。
- **文档与本 README 的原创插画**：CC BY 4.0（署名 `figure-type-match · KTommy-star`）。品牌标志保留所有权利、不属于 CC BY 4.0；第三方依赖范围见 [NOTICE.md](NOTICE.md)。

## Contributing

- **欢迎提 Issue**：发现脚本 bug、示例或文档错误，或想补充新的角色倍率、平台说明与工作流示例，直接到 [Issues](https://github.com/KTommy-star/figure-type-match/issues) 开一条即可——写清现象、复现命令（或截图）与期望，有想法直接说。
- **引用（Citation）**：如果这个 Skill 对你的论文配图有帮助，欢迎注明项目名 `figure-type-match`、作者 `KTommy-star`、年份 `2026` 与仓库链接 [github.com/KTommy-star/figure-type-match](https://github.com/KTommy-star/figure-type-match)：

  > KTommy-star. (2026). figure-type-match: match figure labels to manuscript text at publication size [Computer software]. https://github.com/KTommy-star/figure-type-match

---

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo/tomphie-logo-dark.png">
    <img src="assets/logo/tomphie-logo.png" alt="Tomphie 签名标志：手写连笔 Tomphie 原笔画，黄色笔身配墨色描边、玫红与紫色叠影，右侧三条玫红、青色、黄色速度线" width="280">
  </picture><br>
  <sub>Designed &amp; maintained by <b>Tomphie</b> · <a href="https://github.com/KTommy-star">KTommy-star</a></sub>
</p>

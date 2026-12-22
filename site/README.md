# figure-type-match 项目主页

单文件静态站，部署在 GitHub Pages：<https://ktommy-star.github.io/figure-type-match/>

## 形态

- `index.html` — 唯一产物：CSS、JS、4 组插画（浅 / 深）、Tomphie 字标与 favicon 全部内联，运行时不请求任何外部资源，只保留指向 GitHub 的链接。
- `og-cover.png` — 1280 × 640 社交分享卡（`og:image` / `twitter:image`）。
- `src/` — 构建源：`style.css`、`body.html`、`app.js`、`build_site.py`（不随站点发布）。

## 页面内容

| 区块 | 内容 |
| --- | --- |
| 顶栏 | 品牌标、页内导航、动效开关、主题切换（自动 / 浅色 / 深色）、GitHub 入口 |
| Hero | README 同款 hero 插画（浅 / 深成对）+ 一句话 + 3 个按钮 + 3 个关键数字（5 命令 / 4 倍率 / 0 上传） |
| 三步流程 | `measure` / `plan`（含 `fit`）/ `render` 三张插画 + 说明 + 命令条（可复制），末尾三张说明卡：任意页面尺寸 · macOS/Windows/Linux · 图尊重正文 |
| 字号试算 | 交互计算：正文字号 × 角色倍率 × 画布宽 ÷ 放置宽度，与 `scripts/type.cjs plan` 同一公式；默认值为 `examples/layout.json` |
| 倍率与守卫 | 四个角色倍率条 + `render` 拒绝的四种情况（overlap / clipped / missing glyph / overwrite） |
| 快速安装 | 安装、三步命令与 `probe` / `fit` 代码卡（可复制）、依赖 chips（Node.js ≥ 22.12、macOS · Windows · Linux、Poppler pdfimages · pdftohtml、无需 API key）、README 触发语 |
| 边界 | 4 条口径说明（正文大小怎么读 / 单位换算 / CLI 不做什么 / 测试覆盖 4 个测试） |
| 页脚 | Tomphie 字标（浅 / 深成对）、链接与许可说明 |

## 交互与无障碍

- 主题：`自动 → 浅色 → 深色` 循环，写入 `localStorage['ftm-theme']`；无 JS 时按 `prefers-color-scheme` 显示。
- 动效：仅 Hero 的 3 枚星点闪烁（≤5 s 循环）；顶栏「动效」按钮可暂停，`prefers-reduced-motion: reduce` 默认关闭。
- 菜单锚点 `scroll-margin-top: 96px` 不被 66 px 粘性顶栏遮挡；`skip link`、`aria-pressed`、`aria-live` 结果区、键盘可达的关注样式。
- 390 px 真视口 `scrollWidth = 390`，无横向溢出；打印隐藏顶栏与按钮。

## 构建

```bash
python3 site/src/build_site.py            # 写入 site/index.html
python3 site/src/build_site.py --check    # 校验产物与源一致
```

`body.html` 用 `{{ART:hero}}` / `{{ART:measure}}` / `{{ART:plan}}` / `{{ART:render}}` / `{{ART:logo}}` 占位，构建时从 `assets/editorial/` 与 `assets/logo/` 读入浅 / 深 SVG 并内联。改了 `assets/src/` 的插画后依次运行 `python3 assets/src/build_art.py` 与 `python3 site/src/build_site.py`。

`og-cover.png` 由 `assets/editorial/hero-dark.svg` 叠在 1280 × 640 深色底上经 `rsvg-convert` 导出。

## 部署

`.github/workflows/pages.yml` 在 `site/**` 变更时把 `site/`（去掉 `src/` 与 `README.md`）推到发布分支（见 workflow）；GitHub Pages 以该分支根目录发布。

# Contributing to figure-type-match

欢迎通过 Issue 反馈问题或提出想法，不需要写代码。

## 可以反馈什么

- **Bug**：`measure` / `plan` / `render` 的结果与 README、`SKILL.md` 的描述不符；给出复现命令、输入文件（可最小化）与期望结果。
- **文档与示例**：README、`SKILL.md` 或 `examples/layout.json` 中不清楚、过时或错误的地方。
- **新的用法**：新的角色倍率、单栏 / 跨栏场景、字体或平台上的注意事项。

## 本地自检

```bash
npm ci
npm test                     # 2 tests：字号换算 + 渲染 / 越界 / 重叠 / 覆盖保护
```

`tests/type.test.cjs` 在非 macOS 系统上需要 `TEST_FONT` 指向一个拉丁 TTF；默认字体取自 `examples/layout.json`。

## 修改插画（可选）

README 中的 4 组浅 / 深色插画与 `assets/logo/` 下的 Tomphie 字标、图标都由 `assets/src/build_art.py` 从同一份几何生成，透明底、文字已转轮廓：

```bash
python3 assets/src/build_art.py            # 写入 assets/editorial/ 与 assets/logo/
python3 assets/src/build_art.py --check    # 校验重建结果与仓库一致
```

生成需要 `fontTools` 与三款 SIL OFL 字体（不随仓库分发，见 `assets/README.md`）。手改导出 SVG 会被下一次构建覆盖，请改 `assets/src/` 下的生成脚本。

## 边界

- CLI 不负责擦除原图文字、OCR、编辑 Word 文件或编译文档；这些由宿主 Agent 的工具完成。
- 请只提交合成的示例标签与测试图形，不要附带未公开的论文稿件或受限图片。
- 参与即表示你的贡献以仓库许可发布：代码 MIT，文档与原创插画 CC BY 4.0。

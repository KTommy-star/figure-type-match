---
name: figure-type-match
description: Match figure typography to manuscript body text at actual print size. Use when embedded figures have small labels, inconsistent fonts or single/double-column sizing problems in LaTeX, PDF, Word or slide layouts. 科研配图字号统一、图内文字重排、按正文实际字号匹配并回编检查；macOS / Windows / Linux 通用，任意页面尺寸都按正文实际点数折算。
---

# figure-type-match

从技能根目录运行命令，使用绝对路径指向用户文件；macOS、Windows（PowerShell / CMD）与 Linux 命令相同，路径含空格时加引号。脚本参数与环境见 README.md。PDF 测量与正文探测需要 Poppler（macOS `brew install poppler`，Windows `winget install oschwartz10612.Poppler` 或 `choco install poppler`，Linux `apt install poppler-utils`）；字体可写 TTF/OTF 路径或字体名（`times`、`arial`、`courier` 等）。

1. 找到实际使用的稿件、最终页面、图源和导出包，核对图号、文件名和版本。先保存原件。若用户只要图片，交付图片即可。若要求直接修改论文，更新实际引用及对应交付包。
2. 从排版源或 PDF 正文连续多行确认字体、字号与行距。排除标题、图注、页码、行号和上下标。以最终排版宽度计算，单栏和跨栏分别测量。先运行 `node scripts/type.cjs probe "$PDF" "$PAGE"`：读出页面尺寸（pt）、正文主字号估计（字符占比、候选字号、行距、字体族）与各嵌入位图放置尺寸；它不假设 A4 等纸张规格，任何页面尺寸与版心都按实际点数计算。需要位图清单时运行 `node scripts/type.cjs measure "$PDF" "$PAGE"`。按像素尺寸和页面位置辨别图片、缩略图和背景；对旋转、拼贴、非等比缩放或矢量图，检查文档变换矩阵或源文件，不能直接套用测量结果。裁剪时使用完整原图对应的宽度。正文主字号与排版源不一致时以排版源为准，并用 `--body` 覆盖。
3. 图尊重正文：以正文大小为基准，主说明 1.0 倍、窄框 0.9 倍、阶段标题 1.16 倍、图题 1.35 倍；遵循出版方字号要求。匹配实际字体与字重，字面高度有差异时比较同一行小写字母的视觉高度。保留变量斜体和单位。小框先移位、换行、扩框，必要时缩短重复说明并核对含义。不得改变结论、数据、定义和分支逻辑。
4. 优先在 SVG、PPTX、绘图脚本等可编辑源中调整。PNG 需要同构图的干净底图，优先隐藏原文字导出。按 examples/layout.json 建立独立模板（画布坐标与标签位置），再运行 `node scripts/type.cjs fit "$PDF" "$PAGE" template.json --out resolved.json`：把正文主字号与面积最大位图的放置宽度（或 `--image N` 第 N 张、`--body PT` 覆盖）代入模板，输出各行目标字号并写出可用模板；也可用 `plan` 手动规划。然后 `render resolved.json clean.png labeled.png` 在干净底图上重绘，禁止新旧文字叠印。复杂公式、竖排和混排优先使用原排版引擎。保留实验数据及图像内容。若调整画布，重新核算插入尺寸和裁剪；fit 报告宽高比不一致或主字号占比偏低时先核对再渲染。
5. 按项目原有方式重新编译或导出。查看实际页面和局部放大，检查字距、箭头、上下标、裁切与重叠。脚本仅检查文字之间及画布边界，不能判断文字是否挡住图形。发现问题时修改模板并输出新版本。再次 probe / measure，比较页数、分页、正文、交叉引用和编译警告。对交付源码包做解压重编译，项目有校验清单时同步更新。
6. 给出成品路径、正文与各层级折算字号、文案变化及未验证项。没有成稿或最终宽度时说明估算依据，不宣称已经印刷验证。

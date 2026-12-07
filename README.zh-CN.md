# LibTV Cookbook

**LibTV（liblib.tv）的可复现工作流手册：剧本 → 分镜 → 画面 → 视频 → 音频 → 剪辑。**

LibTV 是哩布哩布 AI（LiblibAI）的 AI 视频创作平台，核心是无限画布 + 节点工作流。本仓库是**非官方**社区手册：每个配方写清输入、节点结构、提示词、失败模式和验证状态。不是链接大全，也与官方无隶属关系。

[English](./README.md) · [网页版](https://dominic789654.github.io/libtv-cookbook/) · [从这里开始](./docs/getting-started.md) · [配方](./workflows/) · [提示词](./prompts/) · [模型](./models/)

> **状态标记**
> `hands-on` — 贡献者实际跑通，附日期与版本。
> `source-checked` — 根据官方文档或公开实测文章重构，未独立执行。
> `community` — 第三方资源，可用但未验证。
>
> **目前没有 `hands-on` 配方。** 跑通后欢迎 PR，附版本、消耗积分和踩坑。

## 收集什么

- **教程**：来自 B站、知乎、公众号、博客与 CSDN，按平台、难度、主题标注。
- **Demo**：值得看的公开作品，写清“看它学什么”。
- **可导入配方**：一个 JSON 文件，生成可直接粘贴给 LibTV Agent 或 OpenClaw + `libtv-skills` 的导入提示词。

不是又一个链接大全：教程写清覆盖范围，Demo 写清参考价值，配方能被重建。

## 30 秒导入

```bash
python3 tools/libtv_import.py import/examples/15s-product.json --format prompt
```

把输出粘给 LibTV Agent（或 OpenClaw + 官方 Skill）。它会建好节点，并在花视频积分之前停下。

[导入说明](./import/README.md) · [教程](https://dominic789654.github.io/libtv-cookbook/tutorials.html) · [Demo](https://dominic789654.github.io/libtv-cookbook/demos.html)

## 为什么做这个

大多数 LibTV 教程停在“注册 → 点模板 → 生成”。真正难的是：

- **跨镜头一致性**：第 3 镜和第 17 镜的主角脸、衣服对不上
- **改上游**：改一句台词，整条分镜和画面全部作废
- **成本**：抽卡烧积分比剪辑还快
- **复用**：这次摸出来的流程，下个项目又要重来

本手册把工作流当成**版本化产物**：提示词、节点类型、模型选择、失败模式放在一起。

## 从这里开始

1. [入门](./docs/getting-started.md)：节点类型、第一条 15 秒片子、什么叫“改上游下游自动更新”
2. [配方 01：第一条 15 秒](./workflows/01-first-15s.md)：最小完整链路
3. [提示词](./prompts/)：分镜表、画面提示词骨架、运镜、负面词、角色设定
4. [排障](./troubleshooting/)：连线类型不匹配、角色漂移、音画不同步、积分消耗

## 配方

| # | 配方 | 目标 | 状态 |
|---|------|------|------|
| 01 | [第一条 15 秒](./workflows/01-first-15s.md) | 从模板跑通完整链路 | source-checked |
| 02 | [9/25 宫格分镜](./workflows/02-grid-storyboard.md) | 先探索镜头再定稿 | source-checked |
| 03 | [角色一致性](./workflows/03-character-consistency.md) | 可复用的角色资产 | source-checked |
| 04 | [改上游](./workflows/04-upstream-change.md) | 改一句不重做全片 | source-checked |
| 05 | [15 秒产品广告](./workflows/05-product-ad.md) | 钩子 → 证明 → CTA | source-checked |
| 06 | [口播/数字人](./workflows/06-talking-head.md) | 脚本、配音、口型、字幕 | source-checked |
| 07 | [短剧批量](./workflows/07-short-drama-batch.md) | Agent 批量生产 | source-checked |
| 08 | [风格跳变](./workflows/08-style-jump.md) | 两条工作流，一条片子 | source-checked |
| 09 | [画布内粗剪](./workflows/09-in-canvas-edit.md) | 导出前先剪 | source-checked |
| 10 | [积分控制](./workflows/10-credit-control.md) | 算清“可用秒数”的成本 | source-checked |

## 资源

- [20+ 条已核对资源](./data/entries.json)：官方入口、Agent Skill、开源替代、模型家族、教程
- [模型笔记](./models/)：各模型适合什么；**不编价格**，自己测
- [Agent 接入](./agents/)：用 OpenClaw + 官方 `libtv-skills` 跑工作流
- [案例重构](./case-studies/)：三篇公开实测，重建成节点图，标 `source-based`

## 贡献

欢迎配方与纠错，先读 [CONTRIBUTING.md](./CONTRIBUTING.md)。唯一硬规则：**没实际跑过就不要标 `hands-on`**，标了就要写版本/日期/积分消耗。

## 许可

- 代码与站点生成器：[MIT](./LICENSE)
- 文档、配方、提示词：[CC0 1.0](./LICENSE-DOCS)

LibTV、LiblibAI、Seedream、Seedance、可灵、Wan、Hailuo、Vidu 等名称归各自所有者。本项目为独立社区项目。

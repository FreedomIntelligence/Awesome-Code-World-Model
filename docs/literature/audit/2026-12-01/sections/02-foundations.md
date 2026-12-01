# Sec2 · Foundations and Paradigm Evolution

[补漏总览](../section-gaps.md)

保留2.1–2.3。此节应建立范围和比较轴，细致系统比较放到Sec3–6。

## 2.1 范围

建议用三个问题筛选：是否维护可查询、可更新的世界状态；是否通过程序/引擎执行后果；是否把这些后果交给生成式视觉接口。缺少最后一项的WorldCoder、GIF-MCTS、PoE-World仍是必要的程序动力学背景，但不与视觉Code WM系统混成同一组。

WorldCoder摘要同时报告gridworld和task planning；PoE-World明确研究non-gridworld domains。现稿若排除它们，应解释视觉接口和主题范围，不能写成“只研究二维网格”。[WorldCoder](https://arxiv.org/abs/2402.12275)、[PoE-World](https://arxiv.org/abs/2505.10819)

GUI工作也按同一边界处理：Code2World与INC可以解释可渲染代码、隐藏状态和记忆干预，但其证据不能直接外推到3D物理世界。[Code2World](https://arxiv.org/abs/2602.09856)、[INC §5.3](https://arxiv.org/html/2611.32811v1)

## 2.2 演化

三阶段是本文的组织叙事，不是已经证明的统一技术成熟度顺序。Stage1并非“没有状态”，而是状态通常隐含在学习表示/历史中；Stage2中代码也可能实现概率模型；Stage3中的空间表示、学习动力学、生成渲染和语义控制尚需逐项组合证据。[World Models](https://arxiv.org/abs/1803.10122)、[DreamerV3](https://arxiv.org/abs/2301.04104)、[PoE-World](https://arxiv.org/abs/2505.10819)

补一段简短历史连接：Game Engine Learning→AutumnSynth/GIF-MCTS的可执行动力学；SceneCraft/GPT4Motion的场景程序和结构条件；再进入当前实时/闭环Code WM。历史方法不应挤占主体篇幅。[Game Engine Learning](https://ijcai.org/proceedings/2017/518)、[AutumnSynth](https://doi.org/10.1145/3571249)、[GIF-MCTS](https://arxiv.org/abs/2405.15383)、[SceneCraft](https://arxiv.org/abs/2403.01248)、[GPT4Motion](https://arxiv.org/abs/2311.12631)

## 2.3 形式化

明确哪些算子是综述抽象，哪些在系统中有实现。Two-timescale不要求每个方法都有运行时agent；离线生成全部proxy轨迹、chunk级控制和逐步在线交互应分别标注。共同符号可以保留，不据此推断所有系统都有写回、checkpoint或异步编辑。

**仍需补查：** 对主要系统逐一填“agent何时调用、产出什么、是否执行、是否写回”，然后再决定公式覆盖范围。闭源产品只引用公开功能，内部状态写“未披露”。

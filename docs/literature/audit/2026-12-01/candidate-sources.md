# 尚未入主库的来源：身份线索与用途

> 入库前历史快照：本页所列候选与题录建议现已处理，最新状态见[入库记录](../../ingestion/2026-12-01/README.md)及[全稿对齐](../../tex-alignment.md)。下文保留核查当时的状态。

[审计入口](README.md) · [现稿未关联键](../../section-alignment.md)

以下22个现稿引用键均已定位到具体一手来源，但仍未写入唯一主库，所以生成目录仍显示“待主库对齐”。本表不维护第二份作者/年份库；入库时应从对应来源取得完整题录并固定版本。

| 现稿key | 核准来源 | 建议章节 | 已读范围 | 入库/使用注意 |
|---|---|---|---|---|
| `bardhan2026depthworld` | [DepthWorld: 3D World Model for Robot Manipulation](https://arxiv.org/abs/2610.08780) | 3.2/4.2/8 | 完整摘要 | 多视角RGB/depth；几何监督改善预测，不自动证明接触规律。 |
| `bruce2024genie` | [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) | 2.2 | 完整摘要 | 补2402.15391；Stage1背景。 |
| `do2026d3dgen` | [D3D-GEN: Robot-Aware Domain-Grounded Interactive 3D World Generation for Social Robotics](https://arxiv.org/abs/2608.11876) | 3.1/8 | 完整摘要 | 领域知识与场景生成，前置仿真环境构建。 |
| `gao2026lingbotworld` | [Infinite Worlds with Versatile Interactions](https://arxiv.org/abs/2607.07534) | 2.2/4.3/6.3 | 完整摘要 | LingBot-World2.0/Infinity；注意具体版本与硬件，非全部结构公开。 |
| `huang2025selfforcing` | [Self Forcing](https://arxiv.org/abs/2506.08009) | 5.2 | 完整摘要 | 补2506.08009；训练/流式基础组件，非完整Code WM。 |
| `huang2026prio` | [PRIO: Pre-trained Representation for Interactive Objects in 4D Worlds](https://arxiv.org/abs/2611.25500) | 3.2/4.2 | 完整摘要 | 学习配置空间＋物理力学执行，不是逐步神经网络代替一切物理。 |
| `hunyuan2025world` | [HunyuanWorld 1.0: Generating Immersive, Explorable, and Interactive 3D Worlds from Words or Pixels](https://arxiv.org/abs/2507.21809) | 3.2 | 完整摘要 | 当前把1.0和2.0合在一个title、year2026却指向2025的1.0，必须拆分。 |
| `kang2026swam` | [SWAM: State-aware World Action Model for Multi-Agent 3D Environments](https://arxiv.org/abs/2611.30042) | 3.3/4.2/8 | 完整摘要 | 独立于生成帧的3D角色状态更新，Godot FPS设置。 |
| `ku2026worldediting` | [World Editing: Intervening on Executable Worlds at Increasing Depth](https://arxiv.org/abs/2610.02331) | 6.2/7 B1 | 定向正文 | 优先入库；保持性225checks/30tasks，不是所有任务的穷尽保证。 |
| `li2026pawlicy` | [World Models as Native Latent Action Models](https://arxiv.org/abs/2611.30898) | 4.3/8 | 完整摘要 | Native LAM/PAWlicy是动作表示与VLA预训练，不能称生成视频的Code WM系统。 |
| `li2026wmmllm` | [WM^MLLM: Turning MLLMs into World Models](https://arxiv.org/abs/2611.24193) | 4.3/6.1/6.2/7 | 完整摘要 | 全景revision和局部写入；正式标题带WM^MLLM前缀。 |
| `lin2026memorenderer` | [MemoRenderer: Code-Driven Generative World Rendering with Geometry-Aligned Memory](https://arxiv.org/abs/2611.37359) | 5.1/7 B3 | 定向正文 | 优先入库；CodeMemBench17/12为memory合格子集。 |
| `lu2026neuralsrender` | [NeuralSRender: G-Buffer Guided Video Diffusion for Sim-to-Real Rendering](https://arxiv.org/abs/2610.29200) | 5.1/5.2/8 | 完整摘要 | G-buffer引导sim-to-real；两阶段适配与驾驶感知下游。 |
| `meng2026marionette` | [Marionette: Predicting World States, Rendering Geometry, Painting Appearance](https://arxiv.org/abs/2608.14530) | 3.2/4.2/5.1 | 完整摘要 | 显式骨架状态＋无参数graphics桥＋外观模型，规则可修正长期行为。 |
| `odyssey2026odyssey2` | [Introducing Odyssey-2: A General-Purpose World Model](https://odyssey.systems/introducing-odyssey-2) | 2.2/6.3 | 官方发布页 | Odyssey-2为2025-10-27；若指2026版本，应改引2 Max并明确版本，不能混用。 |
| `worldlabs2025marble` | [Marble: A Multimodal World Model](https://worldlabs.ai/blog/marble-world-model) | 3.2 | 官方发布页 | 正式发布2025-11-12；引用产品页功能，不推断未公开的动力学内部。 |
| `xiao2025worldmem` | [WorldMem](https://arxiv.org/abs/2504.12369) | 3.3/5.1 | 完整摘要 | 补2504.12369；frames＋poses/timestamps记忆，不是世界规则引擎。 |
| `xiong2026actworld` | [ActWorld: From Explorable to Interactive World Model via Action-Aware Memory](https://arxiv.org/abs/2606.17730) | 3.3/6.1 | 完整摘要 | 动作相关历史与事件/身份token记忆；不等于显式程序执行。 |
| `xu2026worldroambench` | [WorldRoamBench: An Open-World Benchmark for Long-Horizon Stability of Interactive World Models](https://arxiv.org/abs/2606.31672) | 7 B3 | 完整摘要 | 10–60秒连续交互，控制动作/轨迹混杂。 |
| `ying2026wbench` | [WBench: A Comprehensive Multi-turn Benchmark for Interactive Video World Model Evaluation](https://arxiv.org/abs/2605.25874) | 7 | 完整摘要 | 289cases/1058turns/22submetrics；注意case与turn分母。 |
| `zhang2025framepack` | [Frame Context Packing and Drift Prevention in Next-Frame-Prediction Video Diffusion Models](https://arxiv.org/abs/2504.12626) | 5.2 | 完整摘要 | 补2504.12626；固定历史context预算与漂移控制。 |
| `zhang2026aeon` | [AEON: Unifying Video and 3D World Models](https://arxiv.org/abs/2610.28631) | 3.2/4.2 | 完整摘要 | 可渲染4DGS表示；另核查动作控制与物理执行，不从4D字样直接推断。 |

## 现稿引用之外的候选

优先级按与本文主线的关系，不按新近程度；摘要证据不足以认定已满足整套目标架构。

| 候选 | 优先级/位置 | 理由与边界 |
|---|---|---|
| [AgiWorld](https://arxiv.org/abs/2611.02341) | 高；3.3/4.3/6.1 | agent规划与空间记忆闭环；读取完整摘要，待查更新门控。 |
| [Apollo World](https://arxiv.org/abs/2611.36445) | 中；4.3/8 | 交通agent状态演化＋多模态观测生成；读取完整摘要，待查闭环实测与后端实现。 |
| [PlaySmith / From Watching to Playing](https://arxiv.org/abs/2611.35702) | 范围对照；2/4 | 八个2D浏览器游戏，从视觉构建Observer/Predictor/controller；不因含Code WM字样升为视觉渲染主体。 |
| [PersistWorld](https://arxiv.org/abs/2611.30573) | 机制对照；3.3 | 持久3D占据状态＋时间演化；驾驶occupancy forecasting，不同于PERSIST视频生成工作。 |
| [World-R0](https://arxiv.org/abs/2611.37003) | 低；3.2背景 | 统一因果表征支持视频/动作/3D生成；缺少可执行规则主线，暂不挤入核心矩阵。 |
| [HY-World 2.0](https://arxiv.org/abs/2604.14268) | 必须拆分；3.2 | 与2507.21809的HunyuanWorld1.0为不同论文；一手检索结果和官方引用已核对，方法只做摘要片段核查。 |
| [Artemis](https://arxiv.org/abs/2610.07031) | 中；3.3/6.1/8 | multi-agent共享3D map、几何条件、progressive memory；完整摘要，待查正文。 |
| [BoschDreams-7V](https://arxiv.org/abs/2611.36334) | 中；5.2/8 | 显式交通仿真＋七相机因果渲染；完整摘要，不跨分辨率/采样步数比较速度。 |

## 去重和不升格

- Mundo的新arXiv2611.37932应补到已有`mundo`记录，不作为新方法加一条。
- WorldProbe、StrideWorld、Paintress、M2R、SimPWM、DemoFoundry已在264条库中，属于章节遗漏，不是库外发现。
- 本表22个稿件引用＋8个额外候选，不等于已经批准新增30条：Hunyuan需要拆分，方法范围与版本仍需按表处理。
- 下一步先对齐题录，再更新repo与TeX引用；本轮没有更改references.bib。

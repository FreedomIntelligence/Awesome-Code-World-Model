# Sec5 · Generative Neural Rendering

[补漏总览](../section-gaps.md)

## 5.1 条件接口与记忆

接口按事件/文本、box/mask、几何通道、运动通道、粗视频、参考图像/特征分组可以保留；另加一列“持久外观存在哪里”。几何条件和外观记忆承担不同责任。

| 方法 | 当前可确认的机制 | 不能顺带推出 |
|---|---|---|
| Paintress | 3D Gaussian外观图，置信门控写入、克隆reader优化 | 神经图负责规则/物理执行 |
| M2R | 对象网格表面特征，rasterization读出 | 新的世界代码归纳方法 |
| MemoRenderer | normal/instance条件，WCM/CCM对应检索，持久KV bank | RGB proxy已全面被3D坐标替代 |
| ContextRenderer | 动态条件注入、历史压缩、跨proxy融合 | 输入不再包含proxy视频 |

[Paintress摘要](https://arxiv.org/abs/2611.28878)、[M2R摘要](https://arxiv.org/abs/2611.32445)、[MemoRenderer方法及附录](https://arxiv.org/html/2611.37359v1)、[ContextRenderer摘要](https://arxiv.org/abs/2611.25838)

## 5.2 训练与流式运行

补Proxy2World的posed RGBD训练路线，NeuralSRender的合成G-buffer→估计真实G-buffer适配，DemoFoundry的real/proxy配对与仿真示范生成。[Proxy2World](https://arxiv.org/abs/2609.35023)、[NeuralSRender](https://arxiv.org/abs/2610.29200)、[DemoFoundry](https://arxiv.org/abs/2611.34671)

FramePack和Self Forcing作为训练/长历史基础组件，不占完整Code WM系统位置。Self Forcing官方页面也说明超训练长度仍会退化，不应写成彻底消除长期漂移。[FramePack](https://arxiv.org/abs/2504.12626)、[Self Forcing项目限制](https://self-forcing.github.io/)

实时性必须同时记录：是否因果、每chunk时长、生成耗时、分辨率、GPU数/型号、初始化延迟、按键到显示延迟。Matrix4的60FPS游戏、83FPS稳态吞吐、112ms按键显示不能混写；Streaming CWM虽然因果流式，但报告的0.71秒chunk需单H200计算5.1秒。[Matrix4 §5/6.4](https://arxiv.org/html/2610.27999v1)、[Streaming CWM README](https://github.com/TingtingLiao/streaming-code-world-model)

## 5.3 保真度与泄漏

至少分三种失效：结构或运动不服从；不该保留的proxy外观泄漏；与状态冲突时视频先验压过后端。WorldDraft、RenderBench、SimPWM分别提供互补证据，不能用一个视觉质量分数代表全部。[WorldDraft](https://arxiv.org/abs/2611.16217)、[RenderBench](https://arxiv.org/abs/2610.08684)、[SimPWM](https://arxiv.org/abs/2611.32786)

**仍需补查：** 渲染器跨引擎、跨几何复杂度和动态拓扑的泛化；memory失配条件；同硬件吞吐对照。目前不宜做跨论文速度排名。

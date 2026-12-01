# 逐节补漏总览

[审计入口](README.md) · [逐篇台账](paper-ledger.md) · [库外候选](candidate-sources.md)

保留现稿的大结构，细分每节的比较内容。**“现稿引用位置”“建议阅读位置”“论文实际贡献”是不同字段。** 下列状态为本轮工作深度，不代表整节已写完。

| 节 | 本轮结果 | 最需要补足 | 详细报告 |
|---|---|---|---|
| Sec2 | 范围与三阶段论证检查 | 程序表示不必确定；显式状态不必原生3D；Stage3组件不等于整机 | [02](sections/02-foundations.md) |
| Sec3 | 所有现有引用摘要检查，WorldWeave/INC/MASS定向核查 | 状态所有者、几何/语义/外观分层、off-screen保留与演化 | [03](sections/03-state.md) |
| Sec4 | 程序/执行/控制范围检查，关键论断核查 | 代码获取路线、引擎残差、学习状态更新和渲染遵循 | [04](sections/04-dynamics.md) |
| Sec5 | 现有引用摘要检查，记忆/数据/流式补漏 | Paintress/M2R/MemoRenderer；paired real target；干预式proxy评测 | [05](sections/05-rendering.md) |
| Sec6 | 写回/编辑/运行时证据检查 | 写回字段与门控，保留性编辑，checkpoint层级与时延 | [06](sections/06-loop.md) |
| Sec7 | 原有基准摘要检查，部分协议/指标定向核查 | B1–B4补充表；计数单位、测试条件、验证盲区 | [07](sections/07-evaluation.md) |
| Sec8 | 只做跨节应用线索补查 | 机器人/驾驶/多人应用的真实闭环结果与硬件条件 | [08–10](sections/08-10-remaining.md) |
| Sec9–10 | 组织建议，未做独立完整检索 | 从证据形成挑战，收束总结 | [08–10](sections/08-10-remaining.md) |

## 18个小节检查表

| 小节 | 当前缺口或修订重点 |
|---|---|
| 2.1 Problem Formulation, Behavioral Probes, and Scope | 用任务与接口说明GUI/规划文献的边界；不要以“只有二维”排除WorldCoder/PoE |
| 2.2 From End-to-End Video Models to Code World Models and Beyond | 三阶段保留，但改为组织叙事；不要把同一组件的存在写成第三阶段全面完成 |
| 2.3 Two-Timescale Engine Formulation | 作为综述提出的共同形式化；分别映射已有系统支持的接口，不能默认每个系统都实现全部算子 |
| 3.1 Symbolic Tables, Bounding Boxes, and Whitebox Proxies | 增加初始化、ID、字段、单位、权威写入者及代码构建前置方法 |
| 3.2 Native 3D, 4D, and Multimodal Spatial Representations | 几何重建/可渲染4D/可控动力学分开；INC移到范围对照；补待入库AEON/PRIO等 |
| 3.3 Commitment Granularity and Off-Screen Persistence | 状态保留、持续演化、外观重访分别比较；补Paintress/M2R/MemoRenderer |
| 4.1 Programmatic and Engine Execution in Code World Models | 程序获取细分；补Code as Worlds、EMPIRIC、ChronoAgentic、Code2Worlds等 |
| 4.2 Learned 3D and 4D Physical Dynamics | DepthWorld几何监督不等于学会接触规律；PRIO为学习配置空间＋物理执行；MASS加范围限定 |
| 4.3 MLLM Controllers and Hierarchical Control | 补控制频率、输出接口、可写字段；AgiWorld、WM^MLLM作为候选 |
| 4.4 Authoritative State Ownership | 后端权威与输出服从分开；SimPWM提供干预证据 |
| 5.1 Conditioning Interfaces and Geometric Memory | 接口与记忆二维比较；坐标映射不自动替代proxy视频 |
| 5.2 Sim-to-Real Training and Real-Time Streaming | 数据配对方式、因果性、训练历史、硬件吞吐与时延分别报告 |
| 5.3 Proxy Leakage and Cross-Proxy Invariance | 补RenderBench真实配对、ProxyBench和SimPWM；分开外观泄漏、结构误差、因果忽略 |
| 6.1 Observation Feedback and Writeback Gating | 区分规则事实、实体几何和外观写回；列“谁提出、谁批准、覆盖哪些字段” |
| 6.2 World Editing and Save-Load Consistency | 补World Editing/Code4Scene/CityCode；比较保留性、版本、checkpoint内容和恢复指标 |
| 6.3 Live Steering and Two-Timescale Execution | streaming≠real time；同步多人、多视角渲染与独立控制不是同一能力 |
| 7.1 Functional Evaluation Hierarchy | 保留B1–B4，补系统内部基准及库内遗漏，不能只按paper主标签摆放 |
| 7.2 Evaluation Pitfalls and Open Gaps | 任务/断言分母，轨迹混杂，自身参考、judge误差和下游关键事件 |


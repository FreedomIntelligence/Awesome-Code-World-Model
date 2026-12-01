# 本轮检索与证据获取记录

[审计入口](README.md)

日期：2026-12-01。该记录说明本轮实际做过的检索与阅读，不宣称是系统综述的穷尽性搜索或完整PRISMA流程。

## 路径与范围

1. 读取唯一主库264条、vNext章节映射和新版TeX/BibTeX。以ID/URL核准身份，不凭论文简称匹配。
2. 分批调用[arXiv API](https://export.arxiv.org/api/query)取得现有251条记录的当前版本题录与摘要；逐字段比较标题、作者、首次公开日期。返回数据完整覆盖251条。
3. 阅读当前章节66条arXiv来源的完整摘要；另4条主章节非arXiv来源通过官方页面/README核查。其余来源按台账记录完整摘要或摘句初筛，未把自动获取摘要当成已读。
4. 对指标分母、3D/GUI范围、off-screen状态、checkpoint等争议定位正文。仅实际读到的段落在台账中标“定向正文”。
5. 从现有保留库筛选章节遗漏，再查稿件22个待入库引用及外部候选。先去重，再判断是否属于视觉Code WM主线。

## 检索主题

早期查询围绕CWM/PWM/StateWM/WorldRuler的原文、Mallea/BoxWorld等新增系统、MemoRenderer/NeuralSRender、World Editing及各自基准。以下为后续保留的逐字查询示例：

| 查询 | 用途 |
|---|---|
| `"Self Forcing" video generation Huang 2025 arxiv` | 缺失Bib ID与流式训练基础 |
| `"WorldMem" "Long-Term Consistent World Simulation"` | 缺失Bib ID与历史记忆 |
| `site:odyssey.systems Odyssey-2 world model` | 产品正式题名、年份和2/2 Max版本 |
| `"CSGNet" "Neural Shape Parser" arxiv` | CVF页面无法读取时的一手替代 |
| `"Infinite Photorealistic Worlds Using Procedural Generation" arxiv` | 同上 |
| `"GPT4Motion" arxiv` | 同上 |
| `"Combining Functional and Automata Synthesis"` | DOI与作者/机构原文 |
| `"Video Models as Generative Renderers" "arxiv"` | 综述项目来源与版本；没有据搜索缺失判定不存在 |
| `"Procedural content generation for games" Hendrikx 2013` | Crossref短题名与作者版副标题 |
| `code world model persistent appearance Gaussian memory mesh November 2026` | Sec3/5的持久外观记忆 |
| `code world model world editing state preservation save load benchmark 2026` | Sec6/7的编辑保持性 |
| `programmatic world model learned physical dynamics hybrid physics engine residual 2026` | Sec4混合执行路线 |
| `generative renderer proxy leakage structure fidelity render to real benchmark 2026` | Sec5/7的渲染服从 |
| `"HY-World 2.0" Hunyuan arxiv` | 核准1.0/2.0是否为独立来源 |
| `"HunyuanWorld 2.0" arxiv` | 同上 |

上述四条宽查询限制arxiv.org。搜索出现的聚合站、社交帖子只用作发现线索；报告事实回到arXiv、作者项目页、官方发布和出版商元数据。

## 获取失败与替代

- CVF HTML及ACM DOI页面存在403/读取失败：CSGNet、GPT4Motion、Infinigen改读同作者arXiv；两条DOI通过出版商注册的Crossref记录核对。
- GenRender项目页在web工具中失败，但直接HTTP成功，实际读取作者栏、引用块和页面内容；因此没有把它误标为失效来源。
- EdenLive和Streaming CWM通过GitHub连接器读取官方README及Citation。
- Gemini辅助worker因401认证失败没有产出；本轮结论均由主agent核查，不将其计为独立复审。

## 复核入口

所有原库条目的证据URL、版本（若来源提供）、已读位置和意见在[paper-audit.json](paper-audit.json)。[provenance.json](provenance.json)记录本轮读取的主库和稿件指纹。这个记录不包含完整搜索结果页，也没有把论文全文复制入库。

检索仍会漏掉新发布、不同命名或没有公开稿件的工作；后续应以每节的机制问题和基准要求继续追踪，而非仅扩大paper数量。

# 全稿文献对齐：main.tex → 统一主库

[新版 repo](../../README.zh-CN.md) · [入库明细](ingestion/2026-12-01/README.md) · [兼容现稿引用键的 BibTeX](../../bibliography/overleaf.bib)

逐一读取 `main.tex` 实际加载的 Sec 1–10，以及其 `references.bib`。**95 个实际引用键全部匹配主库，未匹配 0 个**；对应 95 条来源。书目文件共 115 个键，其中 20 个当前正文未引用，也已匹配。

共享主库现有 **297 条来源**。Repo 中 202 条没有在当前正文引用；这是库与文章的用途差异，不算稿件漏引。

仅修复并导出 repo 数据，没有修改 `main.tex`、章节文件或稿件 `references.bib`。身份匹配使用标识符、规范化题名、主链接及两条经核实的官方项目例外；不按引用键猜论文。

## 必须区分的几项

- `hunyuan2025world` 的 2507.21809 唯一指向 HunyuanWorld 1.0（2025）。现稿标题混写 1.0 / 2.0；HY-World 2.0 已单独收为 2604.14268（2026），需要两篇时应分别引用。
- `worldlabs2025marble` 与 `odyssey2026odyssey2` 原来只给公司主页。已核对具体官方文章，日期分别为 2025-11-12、2025-10-27；保留现有键以兼容正文，键中的年份不代表书目年份。Odyssey-2 Max 是另一版本，未擅自替换。
- Mundo 保留已有 `mundo` ID，补入 2611.37932 和正式题名。2026-10-23 项目公告与 2026-11-27 预印本日期分别记录。
- Genie 4 使用官方发布文章的真实题名、署名与日期，标为项目资料；不当作公开架构论文。
- 统一库的 `year` 指首次来源日期。会议／期刊年份可能不同；年份差异不直接判为错误，未核准的卷期、页码和 venue 不自动搬进统一导出。

## 各章节覆盖

| 输入文件 / 章节 | 实际引用键 | 唯一主库来源 | 未匹配 |
|---|---|---|---|
| `sections/01-introduction.tex` · Introduction | 35 | 35 | 0 |
| `sections/02-foundations.tex` · Foundations and Paradigm Evolution | 49 | 49 | 0 |
| `sections/03-paradigms.tex` · World State Substrates | 40 | 40 | 0 |
| `sections/04-representation-execution.tex` · World Dynamics and Control | 33 | 33 | 0 |
| `sections/05-observation.tex` · Generative Neural Rendering | 40 | 40 | 0 |
| `sections/06-update-learning.tex` · Closing the Loop | 21 | 21 | 0 |
| `sections/07-evaluation.tex` · Evaluation and Benchmarks | 23 | 23 | 0 |
| `sections/08-applications.tex` · Downstream Applications | 22 | 22 | 0 |
| `sections/09-challenges.tex` · Open Challenges and Future Directions | 7 | 7 | 0 |
| `sections/10-conclusion.tex` · Conclusion | 0 | 0 | 0 |

## 题录差异与待确认信息

共 **21 条书目记录**与统一导出有字段差异，其中 21 条被当前正文引用。包括正式题名／作者更新、来源年份差异、补 arXiv ID 和具体主链接；不把全部差异统称为错误。完整前后值见 [机器可读对齐记录](../../data/tex-alignment.json)。

| 现稿键 | 来源 | 差异字段 | 当前正文 |
|---|---|---|---|
| `geng2025motionprompting` | [Motion Prompting](https://arxiv.org/abs/2412.02700) | source_year | 已引用 |
| `shin2026motionstream` | [MotionStream](https://arxiv.org/abs/2511.01266) | source_year | 已引用 |
| `xie2026lavr` | [LaVR](https://arxiv.org/abs/2601.14674) | authors | 已引用 |
| `lv2024gpt4motion` | [GPT4Motion](https://openaccess.thecvf.com/content/CVPR2024W/CVPM/html/Lv_GPT4Motion_Scripting_Physical_Motions_in_Text-to-Video_Generation_via_Blender-Oriented_GPT_CVPRW_2024_paper.html) | primary_url | 已引用 |
| `cwm_2609_32679` | [StateAliasBench](https://arxiv.org/abs/2609.32679) | title、authors | 已引用 |
| `deepmind2026genie4` | [Genie 4](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/) | title、authors | 已引用 |
| `hao2023rap` | [RAP](https://arxiv.org/abs/2305.14992) | missing_eprint、primary_url | 已引用 |
| `wang2024bytesized` | [ByteSized32-State-Prediction](https://arxiv.org/abs/2406.06485) | missing_eprint、primary_url | 已引用 |
| `meta2025cwmllm` | [Meta FAIR CWM](https://arxiv.org/abs/2510.02387) | authors | 已引用 |
| `lu2026streamrenderh3` | [StreamRender-H3](https://nvlabs.github.io/Sana/Sol-Engine/StreamRender-H3/) | primary_url | 已引用 |
| `huang2025selfforcing` | [Self Forcing](https://arxiv.org/abs/2506.08009) | missing_eprint、primary_url | 已引用 |
| `xiao2025worldmem` | [WorldMem](https://arxiv.org/abs/2504.12369) | missing_eprint、primary_url | 已引用 |
| `worldlabs2025marble` | [Marble](https://worldlabs.ai/blog/marble-world-model) | title、source_year、primary_url | 已引用 |
| `hunyuan2025world` | [HunyuanWorld 1.0](https://arxiv.org/abs/2507.21809) | title、authors、source_year | 已引用 |
| `li2026wmmllm` | [WM^MLLM](https://arxiv.org/abs/2611.24193) | title | 已引用 |
| `odyssey2026odyssey2` | [Odyssey-2](https://odyssey.systems/introducing-odyssey-2) | title、authors、source_year、primary_url | 已引用 |
| `peng2026exeworldbench` | [ExeWorldBench](https://arxiv.org/abs/2610.15166) | authors | 已引用 |
| `do2026d3dgen` | [D3D-GEN](https://arxiv.org/abs/2608.11876) | authors | 已引用 |
| `xie20253dscenesurvey` | [3D Scene Generation Survey](https://arxiv.org/abs/2505.05474) | source_year | 已引用 |
| `brooks2024sora` | [Sora](https://openai.com/index/video-generation-models-as-world-simulators/) | primary_url | 已引用 |
| `bruce2024genie` | [Genie](https://arxiv.org/abs/2402.15391) | authors、missing_eprint、primary_url | 已引用 |

## 共用一份文献库的方式

- 唯一维护源：`data/papers.json`；中英文简介与章节用途分别在本库的本地化和组织视图中维护。
- `papers.bib` 使用 repo 的稳定键；`bibliography/overleaf.bib` 从同一主库生成，保留现稿全部已有引用键，并提供其余主库来源。两者都不手工维护题录。
- 采用前可对照本报告检查差异；本轮导出未替换 Overleaf 文件。Hunyuan 1.0/2.0 的正文引用范围仍需逐处决定，身份匹配不等于引用论据已验证。
- 更新后运行 `python3 scripts/align_manuscript.py --main /path/to/overleaf-collab/main.tex`；追加 `--check` 检查生成结果和输入指纹。

## 当前未引用的书目键

`cwm_2405_15383`、`cwm_2503_20124`、`cwm_2504_15785`、`cwm_2505_10819`、`cwm_2510_12088`、`cwm_2510_19788`、`cwm_2601_18620`、`cwm_2602_00929`、`cwm_2602_10480`、`cwm_2605_16725`、`cwm_2605_30880`、`cwm_2607_01531`、`cwm_2607_14169`、`cwm_2607_28287`、`cwm_2609_35047`、`cwm_2609_39140`、`cwm_2610_00834`、`cwm_2610_11794`、`cwm_2610_13172`、`cwm_2610_40503`

此处检查实际加载的本地 TeX 文件，不执行 TeX 宏；当前章节没有额外条件化引用。TeX 发行版提供的 `glyphtounicode` 不属于研究文献输入。所有本地输入指纹保存在对齐记录中。

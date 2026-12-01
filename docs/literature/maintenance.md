# 文献库与正式 README 维护

[中文目录](../../README.zh-CN.md) · [English](../../README.md) · [本次切换记录](promotion.md)

只维护正式的中英文 README。头图、系列工作、一级栏目、四列表格与折叠样式沿用既有版式，文献内容采用已确认的 Sec 2–7 组织。

## 一份主库与章节用途

| 文件 | 用途 |
|---|---|
| `data/papers.json` | 唯一题录主库，目前297条；标题、作者、日期、标识符、英文简介和核查记录 |
| `data/readme.zh-CN.json` | 同一批来源的中文简介 |
| `data/reading-view.json` | 六个part、18个小节、主体／对照用途及B1–B4评测用途；不复制正式题录 |
| `data/classification.json` | 保留粗分类元数据供总表筛选，不控制README组织 |
| `papers.bib` | 采用repo稳定键的全库生成文件 |
| `bibliography/overleaf.bib` | 同一主库导出，保留现稿已有引用键；未替换Overleaf文件 |

当前156条来源进入具体part，141条保留为相关综述和进一步阅读。每条书目只维护一次，可在多个小节展示。四个技术主体为状态、动力学与控制、生成式渲染、闭环。

## 生成与检查

在repo根目录运行：

```bash
python3 scripts/build_catalog.py
python3 scripts/build_catalog.py --check
git diff --check
```

这是唯一正式生成入口，同时维护两种语言的README、文献索引、机制矩阵、repo核查、章节对齐视图、完整题录、主清单、CSV、徽章和repo BibTeX。`scripts/build_readme.py`只是其渲染模块。旧版三分类README生成路径已移除。

## 与TeX共用书目

需要刷新稿件引用快照时运行：

```bash
python3 scripts/sync_manuscript_sections.py --manuscript /path/to/overleaf-collab
python3 scripts/align_manuscript.py --main /path/to/overleaf-collab/main.tex
python3 scripts/build_catalog.py
```

两个同步脚本均支持`--check`，且只读稿件。前者检查Sec 2–7标题与引用位置，后者检查`main.tex`实际加载的全稿，导出兼容键BibTeX及[全稿对齐报告](tex-alignment.md)。引用位置不会自动移动repo条目。CI无需访问本地Overleaf路径。

`data/manuscript-identity-overrides.json`保留Marble与Odyssey-2两条已核实的匹配例外。对应题录变化时会要求重查，不静默沿用旧映射。

## 核查历史与后续工作

[原264条审计](audit/2026-12-01/README.md)、[新增32条入库](ingestion/2026-12-01/README.md)与[远端MeshAxiom增量](promotion.md)分别记录证据深度。历史快照保留当时计数；当前总数以主库和正式README为准。

此前22条题录差异和8条简介修正已合并写回主库，共更新27条已有记录。剩余165条仅做摘要摘句初筛的来源仍需继续阅读。全稿21条题录差异与Hunyuan两版的引用范围见对齐报告；没有修改TeX正文。

网站已由远端提交迁移到统一门户，本repo保留既有重定向工作流，不恢复独立站点。

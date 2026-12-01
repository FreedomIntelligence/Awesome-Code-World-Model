# 正式README切换与远端同步 · 2026-12-01

[中文README](../../README.zh-CN.md) · [English](../../README.md) · [维护说明](maintenance.md)

已同步远端`main`的两个提交：`54cd0b9`迁移独立网站到统一门户，`f8e1c7c`新增MeshAxiom。合并保留这些更新及本地32条新增来源、27条已有记录修订，统一主库现有297条。

正式中英文README采用此前已确认的Sec 2–7组织；不再保留预览文件。组织数据改为`data/reading-view.json`，文档集中在`docs/literature/`，只运行`python3 scripts/build_catalog.py`生成与检查。

## 远端增量证据

<a id="p-2611-36484"></a>

[MeshAxiom: An Agent-Native 3D Foundation Stack for Programmable Worlds](https://arxiv.org/abs/2611.36484v1)的一手题名、13名作者、2026-11-26提交日期与完整摘要已核对。它提供便于agent检查、编辑和复用的低面数网格及构建工具；保留远端记录，纳入进一步阅读，不据此宣称实现完整世界动力学。机器记录见[upstream-sync.json](audit/2026-12-01/upstream-sync.json)。

## 合并边界

- 保留门户新链接、停用独立站点与已有重定向工作流。
- 删除旧的README生成分支，避免重新生成时恢复旧组织。
- 中英文覆盖同一297条来源；共享BibTeX、CSV与目录统一生成。
- TeX正文及其`references.bib`未修改。之前264→296的入库报告仍作为历史快照保存。

# [REFERENCE ONLY] 历史需求文档

**状态**: 参考用，部分内容已被新主线替代  
**日期**: 2026-06-08 批准  
**新主线**: 见 `docs/` 和 `requirements_v2/`

---

## ⚠️ 使用说明

本目录包含 2026-06-08 批准的需求体系，作为**历史参考**保留。

### 文档权威矩阵

根据项目文档权威矩阵（详见根目录 `DOCUMENT_AUTHORITY.md`），本目录为 **Priority 4**（参考用）：

```
Priority 1: docs/00_canon/ + docs/10_spec_core/   ← 新主线（最高权威）
Priority 2: docs/20_plan/                          
Priority 3: requirements_v2/                       
Priority 4: design_requirements/                   ← 本目录（参考用）
Priority 5: research/                              
```

**冲突处理**: 当本目录与新主线冲突时，**以新主线为准**。

---

## 📋 已废弃的部分

以下内容与新主线冲突，已被替代：

### 1. Phase 0 定义（已废弃）
- **旧定义**: 6 个月，验证三大技术假设
- **新定义**: 见 `requirements_v2/00_phase0_master_plan.md`
- **变更**: 9-12 个月，生产级质量基础模块

**废弃文件**:
- `04_development_roadmap/Phase0_基础验证.md` → 已被 `requirements_v2/00_phase0_master_plan.md` 替代

### 2. 性能目标（已废弃）
- **旧定义**: Phase 0 目标 10 万粒子 @ 30FPS
- **新定义**: 见 `requirements_v2/01_performance_baseline_system.md`
- **变更**: M0.1-M0.2 达到 50 万，M0.3-M0.6 优化至 100 万

**废弃文件**:
- `05_technical_architecture/性能策略.md` → 已被 `requirements_v2/01_performance_baseline_system.md` 替代

### 3. LOD 触发机制（已废弃）
- **旧定义**: 简单的 RefinementLevel 枚举 + 玩家关注度判定
- **新定义**: 见 `requirements_v2/03_lod_separation_spec.md`
- **变更**: 分离 Presentation LOD 和 Canonical Refinement

**废弃文件**:
- `03_system_specs/物理层规范.md`（LOD 部分）→ 已被 `requirements_v2/03_lod_separation_spec.md` 替代

### 4. 观测模式（已废弃）
- **旧定义**: 简单三层模型（Canonical/Observable/Inferred）
- **新定义**: 见 `requirements_v2/04_observation_protocol_system.md`
- **变更**: 分模式观测协议（Avatar/Weaver/诊断/叙事）

**废弃文件**:
- `03_system_specs/观测与认知规范.md` → 已被 `requirements_v2/04_observation_protocol_system.md` 替代

### 5. 演化引擎输出协议（已废弃）
- **旧定义**: 演化搜索流程，但未定义输出接口
- **新定义**: 见 `requirements_v2/02_event_landing_protocol.md`
- **变更**: 完整 EventLandingProtocol 规范

**废弃文件**:
- `05_technical_architecture/涌现引导引擎.md`（输出部分）→ 已被 `requirements_v2/02_event_landing_protocol.md` 替代

### 6. 演化引擎性能预算（已废弃）
- **旧定义**: 单次搜索 <5 秒
- **新定义**: 见 `requirements_v2/02_event_landing_protocol.md`（演化预算部分）
- **变更**: 分层 SLA（交互 <5s、在线 <1min、批处理 <1h、离线不限）

**废弃文件**:
- `05_technical_architecture/涌现引导引擎.md`（性能部分）→ 已被新 SLA 定义替代

### 7. 前端技术栈决策时机（已废弃）
- **旧建议**: 短期行动包含技术栈选型
- **新定义**: 见 `requirements_v2/00_phase0_master_plan.md`
- **变更**: M0.1（Week 3-4）前置决策，选择 Rust 原生（Bevy + egui）

**废弃文件**:
- `00_SUMMARY.md`（技术栈部分）→ 已在 Phase 0 主计划中明确

---

## ✅ 保留价值的部分

以下内容仍有参考价值，可以继续使用：

### 1. 设计理念和愿景
- `00_SUMMARY.md` - 70/30 混合架构的详细阐述
- `01_core_philosophy/` - 核心哲学和设计原则
- `02_core_design/` - 世界本体设计、玩家代理系统

**使用方式**: 理解设计初衷和核心理念

### 2. 验收标准和测试场景
- `03_system_specs/` - 大量验收标准和测试场景
- `04_development_roadmap/` - Phase 0 验收标准（数值部分已过时，但方法论仍有效）

**使用方式**: 参考验收方法和测试思路

### 3. 演化引擎流程描述
- `05_technical_architecture/涌现引导引擎.md` - 演化式发现引擎的完整流程
- 突变-测试-筛选的详细描述

**使用方式**: 理解演化引擎的工作原理（接口部分已过时）

### 4. 双相代理系统实施细节
- `02_core_design/玩家代理系统.md` - 双相代理、有限观察与干预的具体规则

**使用方式**: 理解玩家代理系统的实施方案

---

## 🗺️ 迁移映射

完整的迁移映射表见 `docs/20_plan/migration-from-design-requirements.md`。

**快速查找**:
```
design_requirements/<旧文件> → 新主线文档路径
```

示例：
- `Phase0_基础验证.md` → `requirements_v2/00_phase0_master_plan.md`
- `性能策略.md` → `requirements_v2/01_performance_baseline_system.md`
- `物理层规范.md`（LOD 部分）→ `requirements_v2/03_lod_separation_spec.md`

---

## 📖 如何使用本目录

### 推荐使用方式

1. **优先查阅新主线**: 
   - 技术实施 → `docs/10_spec_core/`
   - 实施计划 → `docs/20_plan/`
   - 需求定义 → `requirements_v2/`

2. **参考本目录**:
   - 理解设计演变过程
   - 寻找设计灵感和理念
   - 补充新主线未覆盖的细节

3. **发现冲突时**:
   - 以新主线为准
   - 查阅 `DOCUMENT_AUTHORITY.md` 确认优先级
   - 提交 Issue 标记为 `doc-conflict`

### 不推荐的使用方式

- ❌ 直接基于本目录实施（可能与新主线冲突）
- ❌ 引用已废弃的定义（如 Phase 0 6 个月）
- ❌ 忽略新主线，只看本目录

---

## 🔄 更新历史

- **2026-06-08**: 本需求体系批准
- **2026-06-09**: 标记为 [REFERENCE ONLY]，部分内容被新主线替代

---

## 📞 问题反馈

如发现本目录与新主线的冲突或不一致，请：
1. 查阅 `docs/20_plan/migration-from-design-requirements.md`
2. 查阅 `DOCUMENT_AUTHORITY.md` 的冲突裁决案例
3. 提交 Issue 标记为 `doc-conflict`

---

**维护者**: GodGame 项目组  
**最后更新**: 2026-06-09

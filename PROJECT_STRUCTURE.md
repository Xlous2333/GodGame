# GodGame 项目完整目录结构

**生成时间**: 2026-06-09  
**项目路径**: E:/tmp/GodGame

---

## 📁 根目录

```
E:/tmp/GodGame/
├── README.md                          ✅ 项目主入口（12KB）
├── DOCUMENT_AUTHORITY.md              ✅ 文档权威矩阵（20KB）
├── Cargo.toml                         ⚙️ Rust 项目配置
├── Cargo.lock                         ⚙️ 依赖锁定
├── .gitignore                         ⚙️ Git 忽略规则
│
├── .ccg/                              📊 分析结果与报告
├── design_requirements/               📚 历史需求（标记为参考）
├── docs/                              📖 架构文档与规格
├── requirements_v2/                   📋 新需求体系
├── research/                          🔬 原始构想与早期探索
└── src/                               💻 Rust 源代码
```

---

## 📊 .ccg/ - 分析结果（内部工作目录）

```
.ccg/
├── FINAL_SUMMARY.md                   ✅ 完整总结报告
├── COMPLETION_REPORT.md               ✅ 完成报告（22 个文档清单）
├── CLEANUP_COMPLETE.md                ✅ 清理完成报告
├── cleanup-execution-plan.md          📋 清理执行计划
├── stage1-completion-report.md        📋 阶段 1 报告
├── progress-report.md                 📋 进度报告
└── tasks/                             📁 任务归档
    └── archive/                       
        └── 2026-06/
```

**用途**: 存储需求分析过程中的所有报告和工作产物。

---

## 📚 design_requirements/ - 历史需求（[REFERENCE ONLY]）

```
design_requirements/
├── README.md                          ⚠️ [REFERENCE ONLY] 使用说明
├── 00_SUMMARY.md                      📄 需求总览（2026-06-08）
│
├── 01_vision/                         💭 愿景与哲学
│   ├── 核心体验目标.md
│   └── 设计哲学.md
│
├── 02_core_design/                    🎨 核心设计
│   ├── 世界本体设计.md
│   ├── 玩家代理系统.md
│   └── 涌现引导机制.md
│
├── 03_system_specs/                   ⚙️ 系统规格
│   ├── 物理层规范.md
│   ├── 观测与认知规范.md
│   └── 回放与确定性规范.md
│
├── 04_development_roadmap/            🗓️ 开发路线
│   ├── Phase0_基础验证.md            ⚠️ 已废弃（被 requirements_v2/00 替代）
│   ├── Phase1_MVP.md
│   └── Phase2_完整形态.md
│
├── 05_technical_architecture/         🏗️ 技术架构
│   ├── 架构总览.md
│   ├── 性能策略.md                   ⚠️ 已废弃（被 requirements_v2/01 替代）
│   ├── 涌现引导引擎.md
│   ├── 确定性与回放.md
│   └── 工具链设计.md
│
└── 06_acceptance_criteria/            ✅ 验收标准
    ├── Phase0验收标准.md
    └── 测试场景库.md
```

**状态**: 标记为 `[REFERENCE ONLY]`，7 个部分已废弃，保留用于理解设计演变。

**查阅**: 优先查阅新主线（docs/ + requirements_v2/），本目录仅作参考。

---

## 📖 docs/ - 架构文档与规格（新主线）

```
docs/
├── 00_canon/                          🏛️ 架构宪章（Priority 1）
│   ├── 总体架构与实施宪章_v2.md
│   ├── 产品完整形态蓝图_v0.md
│   ├── 文档分层与治理清单_v0.md
│   └── adr/                           📋 架构决策记录（ADR）
│       ├── ADR-001-phase0-scope.md   （待生成）
│       ├── ADR-002-lod-separation.md （待生成）
│       └── ADR-003-frontend-stack.md （待生成）
│
├── 10_spec_core/                      📐 技术规格（Priority 1）
│   ├── 底层宇宙闭环定义_v0.md        (M00-M01: Prepare)
│   ├── M02运行态记录闭环定义_v0.md
│   ├── M03索引与查询闭环定义_v0.md
│   ├── M04边界输入闭环定义_v0.md
│   ├── M05发源阶段闭环定义_v0.md
│   ├── M06传播阶段闭环定义_v0.md    ✅ 新增（场传播）
│   ├── M07解析阶段闭环定义_v0.md    ✅ 新增（粒子交互）
│   ├── M08组织阶段闭环定义_v0.md    ✅ 新增（聚合体调整，33KB）
│   ├── M09提交阶段闭环定义_v0.md    ✅ 新增（原子性提交，30KB）
│   ├── 基础本体定义_v0.md           （粒子/场/关系/聚合体）
│   ├── 层间接口规范_v0.md           （IF-01 到 IF-09）
│   ├── 存档回放与确定性规范_v0.md
│   ├── 新主线系统字典_v0.md         （统一术语表）
│   ├── 新主线文稿索引_v0.md
│   ├── 第一批基准场景与验收断言_v0.md
│   └── 全局验收矩阵_v0.md
│
├── 11_spec_quality/                   🎯 质量规格（Priority 1）
│   ├── 涌现度量与观测规范_v0.md
│   └── 治理与冻结总纲_mainline_v0.md
│
└── 20_plan/                           📅 实施计划（Priority 2）
    ├── migration-from-design-requirements.md  ✅ 新增（迁移映射表）
    ├── implementation-status.md              ✅ 新增（实现追踪矩阵）
    ├── M00_M01_M02工程起步蓝图_v0.md
    ├── 全自研实施分期路线_v0.md
    ├── 实现蓝图与模块拆解_v0.md
    ├── 技术路线决策文档_v0.md
    └── 新主线模块边界与依赖蓝图_v0.md
```

**权威性**: Priority 1（最高），不可违反。

**闭环完整性**: ✅ M00-M09 全部完成（六阶段闭环）。

---

## 📋 requirements_v2/ - 新需求体系（Priority 3）

```
requirements_v2/
├── 00_phase0_master_plan.md           ✅ Phase 0 主计划（9-12 个月）
│                                         - M0.1-M0.6 详细分解
│                                         - WBS、CPM、资源负载图
│                                         - 风险登记簿、决策点
│
├── 01_performance_baseline_system.md  ✅ 性能基准体系
│                                         - 三档硬件矩阵
│                                         - 粒子配置矩阵
│                                         - 回归测试套件
│
├── 02_event_landing_protocol.md       ✅ EventLanding 协议
│                                         - 候选事件类型
│                                         - 落地流程、冲突检测
│                                         - 回滚机制、审计日志
│
├── 03_lod_separation_spec.md          ✅ LOD 分离规格
│                                         - Presentation vs Canonical
│                                         - RefinementStateMachine
│                                         - 残差账本
│
├── 04_observation_protocol_system.md  ✅ 观测协议体系
│                                         - Avatar/Weaver/诊断/叙事
│                                         - EpistemicEnvelope
│                                         - 权限控制矩阵
│
├── 05_toolchain_requirements.md       ✅ 工具链需求（M0.4-M0.5）
│                                         - 因果日志系统
│                                         - 调试工具、可视化工具
│                                         - 批量测试框架
│
└── 06_metrics_system.md               ✅ 度量体系（5 个指标）
                                          - EmergenceRatio (≥70%)
                                          - GuidanceWeight (≤30%)
                                          - MeaningfulRate (≥70%)
                                          - PlayerInfluenceRate (70%)
                                          - SurpriseRate (≥30%)
```

**用途**: 基于 Canon/Spec 编写的需求文档，服务于理解和沟通。

**状态**: ✅ 全部 7 个核心文档已生成完成。

---

## 🔬 research/ - 原始构想与早期探索（Priority 5）

```
research/
├── original-vision.md                 ✅ 原始对话式构想（112KB，1461 行）
│                                         - 2025-11-13 最原始构想
│                                         - 核心情感体验设计
│                                         - 宇宙森林生态设定
│
├── sensory-emergence-axioms.md        ✅ 感官涌现四公理（9.3KB）
│                                         - 公理一：感知即结果
│                                         - 公理二：感知即诠释
│                                         - 传感器系统设计哲学
│
├── evolutionary-engine-algo.md        ✅ 演化引擎算法细节（1.6KB）
│                                         - 需求生成 → 突变 → 测试
│                                         - 数千候选、99.9% 失败率
│
└── python-prototype/                  ✅ 早期 Python 原型（3 个文件）
    ├── particle.py                       - 3+1 粒子体系类定义
    ├── engine.py                         - 引擎原型
    └── grid.py                           - 网格原型
```

**用途**: 理解项目愿景和核心哲学，寻找设计灵感。

**状态**: ✅ 精华内容已从 Temp/ 迁移完成。

---

## 💻 src/ - Rust 源代码

```
src/
├── lib.rs                             📦 库入口
├── main.rs                            🚀 程序入口
│
├── foundation/                        🏗️ 基础设施
│   ├── mod.rs
│   ├── types.rs                          - 基础类型定义
│   └── constants.rs                      - 常量定义
│
├── law_space/                         ⚖️ 法则空间
│   ├── mod.rs
│   └── laws.rs                           - 宇宙法则定义
│
├── runtime_records/                   📊 运行态记录（M02）
│   ├── mod.rs
│   ├── snapshot.rs                       - 快照管理
│   └── delta.rs                          - 增量记录
│
├── indexing_and_queries/              🔍 索引与查询（M03）
│   ├── mod.rs
│   ├── spatial_index.rs                  - 空间索引
│   └── query_engine.rs                   - 查询引擎
│
├── boundary_ingress/                  🚪 边界输入（M04）
│   ├── mod.rs
│   └── boundary_handler.rs               - 边界输入处理
│
└── emit_stage/                        ⚡ 发源阶段（M05）
    ├── mod.rs
    └── emitter.rs                        - 发射器

待实现（Phase 0）:
├── propagate_stage/                   🌊 传播阶段（M06）- M0.2
├── resolve_stage/                     🔗 解析阶段（M07）- M0.2
├── organize_stage/                    📦 组织阶段（M08）- M0.3
└── commit_stage/                      ✅ 提交阶段（M09）- M0.3
```

**实现状态**: 
- ✅ M00-M05 已实现（33 个 Rust 文件）
- ⏳ M06-M09 待实现（Phase 0）

**测试覆盖率**: 核心模拟 >60%（目标 >80%）

---

## 📊 目录统计

| 目录 | 文件数 | 大小 | 状态 |
|------|--------|------|------|
| 根目录 | 2 个 .md | 32KB | ✅ 完成 |
| .ccg/ | 6 个报告 | ~50KB | ✅ 完成 |
| design_requirements/ | ~30 个 .md | ~2MB | ⚠️ 参考用 |
| docs/00_canon/ | 3 个 + adr/ | ~50KB | ✅ 完成 |
| docs/10_spec_core/ | ~15 个 spec | ~300KB | ✅ 完成 |
| docs/11_spec_quality/ | 2 个 | ~30KB | ✅ 完成 |
| docs/20_plan/ | 7 个 | ~80KB | ✅ 完成 |
| requirements_v2/ | 7 个 | ~80KB | ✅ 完成 |
| research/ | 4 个 | ~125KB | ✅ 完成 |
| src/ | 33 个 .rs | ~200KB | ⏳ 40% 完成 |

**总计**: 
- **文档**: ~70 个 markdown 文件
- **代码**: 33 个 Rust 文件
- **大小**: 约 50 MB（清理后）
- **完整度**: 文档 95%，代码 40%

---

## 🎯 文档权威优先级

```
Priority 1 (最高权威):
├── docs/00_canon/                     🏛️ 架构宪章
├── docs/10_spec_core/                 📐 技术规格
└── docs/11_spec_quality/              🎯 质量规格
    ↓
Priority 2:
└── docs/20_plan/                      📅 实施计划
    ↓
Priority 3:
└── requirements_v2/                   📋 需求文档
    ↓
Priority 4 (参考):
└── design_requirements/               📚 历史需求
    ↓
Priority 5 (愿景参考):
└── research/                          🔬 原始构想
```

**冲突处理**: 优先级高的为准。详见 `DOCUMENT_AUTHORITY.md`。

---

## 📝 关键文件快速索引

### 新人必读（前 3 个）
1. `README.md` - 项目概览
2. `DOCUMENT_AUTHORITY.md` - 文档权威矩阵
3. `research/original-vision.md` - 原始愿景

### 开发人员
4. `docs/00_canon/` - 架构原则
5. `docs/10_spec_core/` - 技术规格（M00-M09）
6. `docs/20_plan/implementation-status.md` - 实现进度

### 产品/需求人员
7. `requirements_v2/` - 需求文档
8. `docs/20_plan/` - 实施计划

### 项目总结
9. `.ccg/FINAL_SUMMARY.md` - 完整总结
10. `.ccg/COMPLETION_REPORT.md` - 完成报告

---

**生成时间**: 2026-06-09  
**维护者**: GodGame 项目组  
**最后更新**: 清理完成后

# GodGame 文档权威矩阵

**版本**: v1.0  
**生效日期**: 2026-06-09  
**状态**: 正式生效

---

## 📋 文档层级定义

本项目采用 **5 层文档权威体系**，当文档之间出现冲突时，优先级高的文档为准。

```
Priority 1: docs/00_canon/ + docs/10_spec_core/   ← 架构宪章 + 技术规格（不可违反）
            ↓
Priority 2: docs/20_plan/                          ← 实施计划（基于 canon/spec）
            ↓
Priority 3: requirements_v2/                       ← 需求文档（参考 spec）
            ↓
Priority 4: design_requirements/                   ← 历史参考（冲突部分已废弃）
            ↓
Priority 5: research/                              ← 原始构想（愿景参考）
```

---

## 🏛️ Priority 1: Canon + Spec（不可违反）

### docs/00_canon/ - 架构宪章

**定位**: 项目的"宪法"，定义不可违反的架构原则和设计哲学。

**包含**:
- `总体架构与实施宪章_v2.md` - 架构治理框架
- `产品完整形态蓝图_v0.md` - 产品愿景
- `文档分层与治理清单_v0.md` - 文档治理
- `adr/` - 架构决策记录（ADR）

**权威性**: 最高。任何代码、设计、文档都不得违反 Canon 层定义的原则。

**变更控制**: 需要架构委员会审批（技术负责人 + 2个资深开发）。

### docs/10_spec_core/ - 技术规格

**定位**: 可执行的技术规格，是实施的直接依据。

**包含**:
- **闭环定义系列** (M00-M09):
  - `底层宇宙闭环定义_v0.md` (M00-M01: Prepare)
  - `M02运行态记录闭环定义_v0.md`
  - `M03索引与查询闭环定义_v0.md`
  - `M04边界输入闭环定义_v0.md`
  - `M05发源阶段闭环定义_v0.md`
  - `M06传播阶段闭环定义_v0.md` ← 新增
  - `M07解析阶段闭环定义_v0.md` ← 新增
  - `M08组织阶段闭环定义_v0.md` ← 新增
  - `M09提交阶段闭环定义_v0.md` ← 新增
- **基础定义**:
  - `基础本体定义_v0.md` - 粒子/场/关系/聚合体
  - `层间接口规范_v0.md` - 层间调用协议
  - `存档回放与确定性规范_v0.md` - 回放系统
- **验收系列**:
  - `第一批基准场景与验收断言_v0.md`
  - `全局验收矩阵_v0.md`
- **系统字典**:
  - `新主线系统字典_v0.md` - 统一术语表

**权威性**: 与 Canon 同级。Spec 是 Canon 原则的具体实现规范。

**变更控制**: 需要技术评审（至少 2 个 approve）。

### docs/11_spec_quality/ - 质量规格

**定位**: 质量保证的可执行规格。

**包含**:
- `涌现度量与观测规范_v0.md` - 度量体系
- `治理与冻结总纲_mainline_v0.md` - 文档治理

**权威性**: 与 Spec 同级。

---

## 📐 Priority 2: Plan（实施计划）

### docs/20_plan/ - 实施计划

**定位**: 基于 Canon/Spec 制定的实施计划和追踪文档。

**包含**:
- `migration-from-design-requirements.md` - 迁移映射表
- `implementation-status.md` - 实现进度追踪
- Phase 0/1/2 详细计划（待生成）

**权威性**: 高。Plan 必须符合 Canon/Spec，但可以根据实施情况调整。

**变更控制**: 项目经理审批，重大变更需要架构委员会评审。

---

## 📄 Priority 3: Requirements（需求文档）

### requirements_v2/ - 新需求体系

**定位**: 基于 Canon/Spec 编写的需求文档，服务于理解和沟通。

**包含**:
- `00_phase0_master_plan.md` - Phase 0 主计划
- `01_performance_baseline_system.md` - 性能基准体系
- `02_event_landing_protocol.md` - EventLanding 协议需求
- `03_lod_separation_spec.md` - LOD 分离需求
- `04_observation_protocol_system.md` - 观测协议需求
- `05_toolchain_requirements.md` - 工具链需求
- `06_metrics_system.md` - 度量体系需求

**权威性**: 中等。Requirements 不能与 Canon/Spec 冲突，主要用于阐述"为什么"和"如何验收"。

**变更控制**: 需求评审，团队共识。

---

## 📚 Priority 4: Design Requirements（历史参考）

### design_requirements/ - 2026-06-08 批准的需求体系

**定位**: 历史参考文档，保留用于理解设计演变过程。

**状态**: **[REFERENCE ONLY]** - 部分内容与新主线冲突，已被 Priority 1-3 替代。

**使用方式**:
- ✅ 可以参考其中的设计理念、验收标准
- ⚠️ 与 docs/ 新主线冲突时，以新主线为准
- ⚠️ 已标记 `[DEPRECATED]` 的部分不再使用

**已废弃的部分**（与新主线冲突）:
1. Phase 0 时长和范围定义 → 已被 `requirements_v2/00_phase0_master_plan.md` 替代
2. 性能目标定义 → 已被 `requirements_v2/01_performance_baseline_system.md` 替代
3. LOD 触发机制 → 已被 `requirements_v2/03_lod_separation_spec.md` 替代
4. 观测模式定义 → 已被 `requirements_v2/04_observation_protocol_system.md` 替代
5. 演化引擎输出协议 → 已被 `requirements_v2/02_event_landing_protocol.md` 替代
6. 前端技术栈决策时机 → 已在 `requirements_v2/00_phase0_master_plan.md` 中前置
7. 演化引擎性能预算 → 已被分层 SLA 替代

**保留价值**:
- 70/30 混合架构的详细阐述
- 演化引擎完整流程描述
- 双相代理系统实施细节
- 大量验收标准和测试场景

---

## 🔬 Priority 5: Research（原始构想）

### research/ - 原始构想和早期探索

**定位**: 原始愿景、设计灵感、早期原型的归档。

**包含**（待迁移）:
- `original-vision.md` - 原始对话式构想（1461行）
- `sensory-emergence-axioms.md` - 感官涌现四公理
- `evolutionary-engine-algo.md` - 演化引擎算法细节
- `python-prototype/` - 早期 Python 原型

**权威性**: 最低。仅用于理解设计初衷和愿景。

**使用方式**:
- ✅ 理解项目愿景和核心哲学
- ✅ 寻找设计灵感
- ⚠️ 不作为实施依据

---

## ⚖️ 冲突裁决流程

### 1. 识别冲突

当发现文档之间定义不一致时：

```
发现冲突 → 确认涉及的文档层级 → 应用优先级规则
```

**规则**: 优先级高的文档为准。

### 2. 提交冲突解决请求

如果冲突无法通过优先级直接解决（例如同层级内部冲突），提交冲突解决请求：

**文件位置**: `docs/00_canon/conflict-resolutions/CR-YYYY-MM-DD-<topic>.md`

**模板**:
```markdown
# 冲突解决请求 CR-2026-06-09-example

## 冲突描述
- 文档A（路径）：定义 X 为 ...
- 文档B（路径）：定义 X 为 ...
- 冲突类型：定义不一致 / 互相矛盾 / 优先级不明

## 影响分析
- 影响范围：哪些模块/功能受影响
- 紧急程度：Critical / High / Medium / Low

## 解决建议
- 选项1：... (优缺点)
- 选项2：... (优缺点)
- 推荐：选项X，理由：...

## 利益相关方
- 提交人：
- 审查人：
- 决策人：
```

### 3. 架构委员会评审

**组成**: 技术负责人 + 2个资深开发

**评审流程**:
1. 接收冲突解决请求（7 个工作日内响应）
2. 召开评审会议（线上/线下）
3. 投票决策（多数通过）
4. 记录裁决（包含理由和后果分析）

**裁决输出**: 在 CR 文档中添加 `## 裁决结果` 章节。

### 4. 执行裁决

裁决生效后：
1. 更新失效的文档，标记 `[DEPRECATED by CR-XXXX]`
2. 在相关文档中添加引用链接
3. 通知团队（邮件/会议）
4. 更新实施计划（如有影响）

---

## 📝 已解决的冲突案例

### CR-2026-06-09-001: Phase 0 粒子数目标冲突

**冲突**:
- `Phase0_基础验证.md`: M0.1 目标 10万粒子，M0.2 目标 50万粒子
- `性能策略.md`: Phase 0 目标 10万粒子
- `adjusted-decisions.md`: Phase 0 目标 50万（M0.1-M0.3）→ 100万（M0.3-M0.6）

**裁决**: 采用 `adjusted-decisions.md` 的完整基础构建方案
- M0.1-M0.2: 达到 50万粒子 @ 30FPS（多线程）
- M0.3-M0.6: 优化至 100万粒子 @ 30FPS（三档硬件基准）

**依据**: 文档权威矩阵，adjusted-decisions 基于"打磨最坚实基础"原则制定。

**行动**: 更新 `Phase0_基础验证.md` 和 `性能策略.md`，标记为 `[DEPRECATED]`。

### CR-2026-06-09-002: Phase 0 时长与范围冲突

**冲突**:
- `Phase0_基础验证.md`: 6个月，验证三大技术假设
- `adjusted-decisions.md`: 9-12个月，生产级质量基础模块

**裁决**: 采用 9-12个月完整基础构建方案，包含 M0.4-M0.5 工具链和 M0.6 体验原型。

**依据**: "不惜成本打磨最好基础"的项目原则。

**行动**: 更新 Phase 0 主计划为 `requirements_v2/00_phase0_master_plan.md`。

### CR-2026-06-09-003: LOD 触发机制冲突

**冲突**:
- `物理层规范.md`: 简单的 RefinementLevel 枚举 + 玩家关注度判定
- `基础本体定义_v0.md`: RefinementStateMachine 四状态机制
- `adjusted-decisions.md`: 完整多级触发条件 + 残差账本

**裁决**: 采用增强实现（多级触发条件、锁定窗口、残差账本），并分离 Presentation LOD 和 Canonical Refinement。

**依据**: 确定性回放要求（Canon 层原则）。

**行动**: 生成 `requirements_v2/03_lod_separation_spec.md`，更新 `物理层规范.md`。

### CR-2026-06-09-004: 观测特权模式冲突

**冲突**:
- `观测与认知规范.md`: 简单三层模型（Canonical/Observable/Inferred）
- `adjusted-decisions.md`: 分模式观测协议（Avatar/Weaver/诊断/叙事）

**裁决**: 采用分模式观测协议，包含四种模式的完整定义和隔离机制。

**依据**: 提供更灵活的观测能力，同时保持 EpistemicEnvelope 原则。

**行动**: 生成 `requirements_v2/04_observation_protocol_system.md`。

### CR-2026-06-09-005: 演化引擎输出协议冲突

**冲突**:
- `涌现引导引擎.md`: 描述了演化搜索流程，但未定义输出接口
- `层间接口规范_v0.md`: 提到 BlueprintSearchTask/BuildPlan，但未详细定义
- `adjusted-decisions.md`: 要求完整 EventLandingProtocol

**裁决**: 新增完整 EventLandingProtocol 规范，包括候选事件验证、冲突检测、回滚机制、审计日志。

**依据**: 解决"演化引擎边界违反"Critical Issue。

**行动**: 生成 `requirements_v2/02_event_landing_protocol.md`，补充到 `docs/10_spec_core/`。

### CR-2026-06-09-006: 演化引擎性能预算冲突

**冲突**:
- `涌现引导引擎.md`: 单次搜索 <5秒
- `adjusted-decisions.md`: 分层 SLA（交互<5s、在线<1min、批处理<1h、离线不限）

**裁决**: 采用分层 SLA，并建立虚拟测试床校准体系。

**依据**: 平衡即时体验和深度搜索质量。

**行动**: 更新 `涌现引导引擎.md`，补充四级 SLA 和质量目标矩阵。

### CR-2026-06-09-007: 前端技术栈决策时机冲突

**冲突**:
- `00_SUMMARY.md`: 短期行动包含技术栈选型
- 原快速原型思维: 推迟前端决策到 Phase 1

**裁决**: Phase 0 前置决策，选择 Rust 原生（Bevy + egui），M0.1 就定义前后端接口。

**依据**: "不推迟关键决策"原则，技术栈影响整个架构。

**行动**: 在 `requirements_v2/00_phase0_master_plan.md` 中明确技术栈和接口设计时间表。

---

## 📐 ADR 流程（架构决策记录）

### 何时需要撰写 ADR

当做出以下类型的决策时，必须撰写 ADR：

1. **架构级决策**: 影响系统整体结构（如分层、模块划分）
2. **技术栈选择**: 语言、框架、库的选择
3. **重大权衡**: 在两个有冲突的原则间选择（如性能 vs 确定性）
4. **协议定义**: 跨模块、跨层的接口协议
5. **废弃方案**: 废弃已有的架构或实现

### ADR 模板

**文件位置**: `docs/00_canon/adr/ADR-XXX-<title>.md`

**编号规则**: ADR-001, ADR-002, ... (顺序递增)

**模板**:
```markdown
# ADR-XXX: <决策标题>

**状态**: 提议 / 已批准 / 已废弃  
**日期**: YYYY-MM-DD  
**决策人**: <姓名>  
**相关方**: <利益相关方列表>

## Context（背景）

为什么需要做这个决策？当前面临什么问题或挑战？

## Decision（决策）

我们决定采用什么方案？（简明扼要）

## Consequences（后果）

### 积极影响
- 优点1
- 优点2

### 消极影响
- 缺点1（缓解措施：...）
- 缺点2（缓解措施：...）

### 风险
- 风险1（应对计划：...）

## Alternatives Considered（备选方案）

### 方案A
- 描述
- 优缺点
- 为何未选择

### 方案B
- 描述
- 优缺点
- 为何未选择

## References（参考）

- 相关文档链接
- 讨论记录链接
```

### ADR 审查流程

1. **提交 ADR**: 创建 PR，包含 ADR 文档
2. **技术评审**: 至少 2 个资深开发 approve
3. **架构委员会批准**: 技术负责人最终批准
4. **合并**: 合并到 main 分支，ADR 生效
5. **通知**: 发送邮件通知团队

### 已有的 ADR（待补充）

- **ADR-001**: Phase 0 从验证原型到完整基础的转变
- **ADR-002**: LOD 分离架构决策（Presentation vs Canonical）
- **ADR-003**: 前端技术栈前置决策（Rust 原生 Bevy + egui）

---

## ✅ 规格完整性检查

### 自动审计工具（待实现）

**目标**: 自动检查文档体系的完整性和一致性。

**检查项**:
1. **Canon 引用完整性**: Spec 中引用的 Canon 概念是否都有定义
2. **Spec 引用完整性**: Requirements 中引用的 Spec 是否存在
3. **交叉引用验证**: 文档间的链接是否有效
4. **术语一致性**: 是否所有术语都使用系统字典的定义
5. **测试覆盖率**: 每个 Spec 定义的接口是否有测试

**实施计划**: Phase 0 M0.4-M0.5 期间实现。

### 手工检查清单

在每个里程碑结束时，运行以下检查：

- [ ] 所有 Canon 概念在 Spec 中有对应定义
- [ ] 所有 Spec 接口有测试覆盖
- [ ] 所有术语在系统字典中定义
- [ ] 文档间无冲突（运行冲突扫描）
- [ ] ADR 记录完整（所有架构决策都有 ADR）
- [ ] 变更日志更新（CHANGELOG.md）

---

## 📊 文档权威矩阵维护

### 更新频率

- **Canon 层**: 每个 Phase 最多更新 1 次（需要架构委员会批准）
- **Spec 层**: 每个里程碑可以更新（需要技术评审）
- **Plan 层**: 每个迭代更新（项目经理批准）
- **Requirements 层**: 根据需要更新（团队共识）
- **Research 层**: 只增加不修改（归档性质）

### 变更通知

任何 Priority 1-2 的文档变更，必须通知全团队：
1. 发送邮件（标题：[文档变更] Priority X - <文档名>）
2. 会议宣布（每周例会）
3. 更新 CHANGELOG.md

### 定期审查

**频率**: 每个月末

**内容**:
1. 检查文档权威矩阵是否被遵守
2. 检查是否有新的冲突产生
3. 检查 ADR 记录是否完整
4. 检查文档完整性（运行自动审计）

---

## 📖 团队使用指南

### 开发人员

**阅读顺序**:
1. `README.md` - 项目概览
2. `DOCUMENT_AUTHORITY.md` (本文档) - 理解文档体系
3. `docs/00_canon/` - 理解架构原则
4. `docs/10_spec_core/` - 技术实施规格
5. `docs/20_plan/implementation-status.md` - 了解实现状态

**日常使用**:
- ✅ 实施时以 Spec 为准
- ✅ 遇到冲突时查阅本文档
- ✅ 架构决策时撰写 ADR
- ⚠️ 不要直接参考 design_requirements（可能过时）

### 产品/需求人员

**阅读顺序**:
1. `research/original-vision.md` - 理解愿景
2. `requirements_v2/` - 需求文档
3. `docs/20_plan/` - 实施计划

**日常使用**:
- ✅ 编写需求时参考 requirements_v2 模板
- ✅ 需求必须与 Canon/Spec 一致
- ✅ 提出新需求时先检查是否与现有文档冲突

### 新成员

**Onboarding 清单**:
- [ ] 阅读 `README.md`
- [ ] 阅读 `DOCUMENT_AUTHORITY.md`
- [ ] 浏览 `docs/00_canon/` 了解架构原则
- [ ] 阅读 `research/original-vision.md` 理解愿景
- [ ] 阅读 `docs/20_plan/implementation-status.md` 了解进度
- [ ] 参加文档体系培训会议

---

## 📝 附录

### 附录 A: 文档层级速查表

| 层级 | 目录 | 权威性 | 变更频率 | 审批要求 |
|------|------|--------|----------|----------|
| P1 | docs/00_canon/ | 最高 | 每Phase 1次 | 架构委员会 |
| P1 | docs/10_spec_core/ | 最高 | 每里程碑 | 技术评审 |
| P2 | docs/20_plan/ | 高 | 每迭代 | 项目经理 |
| P3 | requirements_v2/ | 中 | 按需 | 团队共识 |
| P4 | design_requirements/ | 低（参考）| 不再更新 | N/A |
| P5 | research/ | 最低 | 只增不改 | N/A |

### 附录 B: 常见问题

**Q: 如果 Spec 和 Requirements 冲突怎么办？**  
A: Spec 优先（Priority 1 > Priority 3）。更新 Requirements 使其与 Spec 一致。

**Q: design_requirements 还能用吗？**  
A: 可以参考，但与新主线冲突时以新主线为准。建议优先查阅 requirements_v2。

**Q: 如何知道一个文档是否过时？**  
A: 查看文档开头是否有 `[DEPRECATED]` 标记，或查阅 `docs/20_plan/migration-from-design-requirements.md`。

**Q: 我可以直接修改 Canon 吗？**  
A: 不可以。必须先撰写 ADR，经过架构委员会批准后才能修改。

**Q: 实施时发现 Spec 有问题怎么办？**  
A: 提交 Issue，标记为 `spec-issue`，技术负责人评审后决定是否修改 Spec。

---

**本文档由 GodGame 项目组维护**  
**最后更新**: 2026-06-09  
**联系人**: 技术负责人

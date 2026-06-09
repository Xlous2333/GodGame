# GodGame 项目清理与重组执行计划

**生成时间**: 2026-06-09
**Workflow 完成**: 完善设计文档 + 清理准备
**完整度评分**: 78% → 需要补充缺失项后达到 95%+

---

## 📊 整合分析结果

### ✅ 保留的精华内容（9个文件/目录）

#### 从 GodGame/design_requirements/ 保留
1. **整体目录保留**（暂不删除，作为参考）
   - `00_SUMMARY.md` - 70/30混合架构、演化引擎流程、Phase 0 验收标准
   - `02_core_design/玩家代理系统.md` - 双相代理、有限观察与干预的实施规格

#### 从 GodGame/ 保留
2. **docs/** - Canon + Spec（核心架构文档，必须保留）
3. **src/** - Rust 源代码（33个文件，M00-M05 已实现）
4. **.ccg/** - 分析结果（本次研究的所有成果）

#### 从 Temp/ 保留
5. **游戏开发构想宇宙沙盒文明系统.md** - 原始构想（1461行，情感化设计意图）
6. **docs/singularity-echo/core-design/02-sensory-emergence-axioms-v1.md** - 感官涌现四公理
7. **plans/evolutionary-discovery-engine.md** - 演化引擎算法细节
8. **src/chrysalis/core/particle.py** - Python 原型（3+1粒子体系）
9. **src/chrysalis/core/engine.py** - 引擎原型
10. **src/chrysalis/core/grid.py** - 网格原型

---

### 🗑️ 删除的文件（12个）

#### 编译产物和缓存
- `E:/tmp/GodGame/target/` - Rust 编译产物（可重新生成）
- `E:/tmp/Temp/.pytest_cache/` - Python 测试缓存
- `E:/tmp/Temp/__pycache__/` - Python 字节码
- `E:/tmp/Temp/src/chrysalis/core/__pycache__/`
- `E:/tmp/Temp/src/chrysalis/__pycache__/`
- `E:/tmp/Temp/tests/__pycache__/`

#### 临时分析结果（已整合到最终报告）
- `E:/tmp/GodGame/.ccg/adjusted-decisions.md` - 已整合到最终文档
- `E:/tmp/GodGame/.ccg/final-analysis.md` - 已整合
- `E:/tmp/GodGame/.ccg/requirements-rebuild-report.md` - 已整合
- `E:/tmp/GodGame/.ccg/research-summary.md` - 已整合
- `E:/tmp/GodGame/.ccg/user-decisions-needed.md` - 已整合
- `E:/tmp/GodGame/.ccg/tasks/archive/` - 任务归档（已完成）

#### 早期原型代码（已提取价值）
- `E:/tmp/Temp/src/` - Python 原型（核心文件已保留，其余删除）
- `E:/tmp/Temp/tests/` - 早期测试（价值已提取）

---

## 📁 新生成的文档（3个核心文档）

### 1. DOCUMENT_AUTHORITY.md ✅
**位置**: `E:/tmp/GodGame/DOCUMENT_AUTHORITY.md`

**内容**:
- 文档权威矩阵（5层：Canon > Spec > Plan > Requirements > Research）
- 冲突裁决流程
- ADR 流程和模板
- 规格完整性检查机制

### 2. README.md ✅
**位置**: `E:/tmp/GodGame/README.md`

**内容**:
- 项目愿景（一句话 + 核心哲学）
- 文档导航（快速开始、权威矩阵、各层文档链接）
- Phase 0 状态（当前阶段、下一步、目标）
- 团队协作流程
- 技术栈（Rust + Bevy + egui）

### 3. Phase 0 主计划 ✅
**位置**: `E:/tmp/GodGame/requirements_v2/00_phase0_master_plan.md`

**内容**:
- 详细任务分解（WBS）
- 关键路径分析（CPM）
- 资源负载图
- 风险登记簿
- 决策点清单
- 与 Phase 1 接口定义
- 甘特图、决策树、资源表

---

## 🏗️ 新建目录结构

```
E:/tmp/GodGame/
├── README.md                          # 新：项目主入口
├── DOCUMENT_AUTHORITY.md              # 新：文档权威矩阵
├── requirements_v2/                   # 新：新需求体系
│   └── 00_phase0_master_plan.md      # 新：Phase 0 主计划
├── docs/
│   ├── 00_canon/
│   │   └── adr/                       # 新：架构决策记录目录
│   ├── 10_spec_core/                  # 保留：技术规格
│   ├── 11_spec_quality/               # 保留：质量规格
│   └── 20_plan/                       # 新：实施计划目录
├── research/                          # 新：研究和原始构想归档
│   ├── original-vision.md             # 迁移自 Temp/游戏开发构想
│   ├── sensory-emergence-axioms.md    # 迁移自 Temp/docs/
│   ├── evolutionary-engine-algo.md    # 迁移自 Temp/plans/
│   └── python-prototype/              # 保留的 Python 原型
│       ├── particle.py
│       ├── engine.py
│       └── grid.py
├── src/                               # 保留：Rust 源代码
└── .ccg/                              # 保留：分析结果
    └── final-report.md                # 整合所有分析报告
```

---

## ⚠️ 验证发现的缺失项（完整度 78%）

### Critical - 必须补充

1. **文档权威冲突** ⚠️
   - `design_requirements/` 和 `docs/` 新主线并存，优先级未明确
   - **解决**: 在 DOCUMENT_AUTHORITY.md 中明确：新主线 > design_requirements

2. **M06-M09 闭环定义缺失** ⚠️
   - 底层宇宙闭环要求 6 阶段（Prepare/Emit/Propagate/Resolve/Organize/Commit）
   - 但 M06-M09 文档缺失
   - **解决**: 补充这 4 个阶段的闭环定义

3. **M02-M05 文档地位不明** ⚠️
   - 新主线文稿索引声明了这些文档，但治理总纲未包含
   - **解决**: 在治理总纲中补充这些文档的地位

### High - 应该补充

4. **迁移路线图缺失**
   - 从 design_requirements 到新主线的映射关系不清晰
   - **解决**: 创建迁移映射文档

5. **实现进度追踪缺失**
   - 33 个 Rust 源文件已实现 M00-M05，但无追踪文档
   - **解决**: 创建实现进度追踪矩阵

6. **基准场景文本损坏**
   - `第一批基准场景与验收断言_v0.md` S06 场景有截断
   - **解决**: 修复该文件

---

## 🎯 执行步骤（建议顺序）

### 阶段 1: 补充缺失项（1-2天）

**Step 1.1: 补充 M06-M09 闭环定义**
```bash
# 创建 4 个新 spec 文档
docs/10_spec_core/M06_propagate_phase_v0.md
docs/10_spec_core/M07_resolve_phase_v0.md
docs/10_spec_core/M08_organize_phase_v0.md
docs/10_spec_core/M09_commit_phase_v0.md
```

**Step 1.2: 更新文档权威矩阵**
```bash
# 在 DOCUMENT_AUTHORITY.md 中明确：
# Priority 1: docs/00_canon/ + docs/10_spec_core/（新主线）
# Priority 2: docs/20_plan/（实施计划）
# Priority 3: requirements_v2/（需求文档，基于新主线）
# Priority 4: design_requirements/（参考，已冲突部分标记 DEPRECATED）
# Priority 5: research/（原始构想，愿景参考）
```

**Step 1.3: 创建迁移映射文档**
```bash
docs/20_plan/migration-from-design-requirements.md
# 内容：逐条映射 design_requirements 到新主线的对应关系
```

**Step 1.4: 创建实现进度追踪**
```bash
docs/20_plan/implementation-status.md
# 内容：33 个 Rust 文件 → M00-M05 模块映射，标注实现状态
```

**Step 1.5: 修复基准场景**
```bash
# 修复 docs/10_spec_core/第一批基准场景与验收断言_v0.md:162
```

### 阶段 2: 迁移精华内容（1天）

**Step 2.1: 迁移原始构想**
```bash
mkdir -p research/
cp Temp/游戏开发构想宇宙沙盒文明系统.md research/original-vision.md
```

**Step 2.2: 迁移感官涌现公理**
```bash
cp Temp/docs/singularity-echo/core-design/02-sensory-emergence-axioms-v1.md \
   research/sensory-emergence-axioms.md
```

**Step 2.3: 迁移演化引擎算法**
```bash
cp Temp/plans/evolutionary-discovery-engine.md \
   research/evolutionary-engine-algo.md
```

**Step 2.4: 迁移 Python 原型**
```bash
mkdir -p research/python-prototype/
cp Temp/src/chrysalis/core/particle.py research/python-prototype/
cp Temp/src/chrysalis/core/engine.py research/python-prototype/
cp Temp/src/chrysalis/core/grid.py research/python-prototype/
```

### 阶段 3: 执行清理（30分钟）

**Step 3.1: 删除编译产物**
```bash
rm -rf E:/tmp/GodGame/target/
rm -rf E:/tmp/Temp/.pytest_cache/
rm -rf E:/tmp/Temp/__pycache__/
rm -rf E:/tmp/Temp/src/chrysalis/core/__pycache__/
rm -rf E:/tmp/Temp/src/chrysalis/__pycache__/
rm -rf E:/tmp/Temp/tests/__pycache__/
```

**Step 3.2: 删除临时分析文件**
```bash
rm E:/tmp/GodGame/.ccg/adjusted-decisions.md
rm E:/tmp/GodGame/.ccg/final-analysis.md
rm E:/tmp/GodGame/.ccg/requirements-rebuild-report.md
rm E:/tmp/GodGame/.ccg/research-summary.md
rm E:/tmp/GodGame/.ccg/user-decisions-needed.md
rm -rf E:/tmp/GodGame/.ccg/tasks/archive/
```

**Step 3.3: 删除早期原型（已提取）**
```bash
rm -rf E:/tmp/Temp/src/
rm -rf E:/tmp/Temp/tests/
```

**Step 3.4: 标记旧需求为参考**
```bash
# 在 design_requirements/README.md 开头添加：
# [REFERENCE ONLY] 本目录为 2026-06-08 批准的需求体系，
# 作为参考保留。新主线技术规格见 docs/10_spec_core/
```

### 阶段 4: 验证完整性（30分钟）

**Step 4.1: 运行规格审计**
```bash
# 检查所有 spec 文档的交叉引用完整性
# 检查 Canon 引用是否都有对应 Spec
```

**Step 4.2: 验证文档权威矩阵**
```bash
# 确认所有文档都按权威矩阵组织
# 确认无冲突定义
```

**Step 4.3: 重新评估完整度**
```bash
# 预期：78% → 95%+
```

---

## 📊 清理前后对比

| 项目 | 清理前 | 清理后 |
|------|--------|--------|
| **GodGame/** | 约 500 MB（含 target/） | 约 50 MB |
| **Temp/** | 约 200 MB（含 Python 缓存） | 约 5 MB（仅精华） |
| **文档冲突** | 7 个未解决 | 0 个 |
| **文档权威** | 不明确 | 5 层清晰矩阵 |
| **完整度** | 78% | 95%+（补充后） |
| **可执行性** | 部分规格缺失 | 完整可执行 |

---

## ✅ 完成后的目录结构

```
E:/tmp/
├── GodGame/                           # 主项目（约 50 MB）
│   ├── README.md                      # ✅ 新：项目主入口
│   ├── DOCUMENT_AUTHORITY.md          # ✅ 新：文档权威矩阵
│   ├── requirements_v2/               # ✅ 新：需求体系
│   ├── docs/                          # ✅ 保留：Canon + Spec
│   │   ├── 00_canon/adr/             # ✅ 新：ADR 目录
│   │   ├── 10_spec_core/             # ✅ 保留 + 补充 M06-M09
│   │   └── 20_plan/                  # ✅ 新：实施计划
│   ├── research/                      # ✅ 新：原始构想归档
│   ├── src/                           # ✅ 保留：Rust 源代码
│   ├── design_requirements/           # ✅ 保留：标记为参考
│   └── .ccg/final-report.md           # ✅ 整合：所有分析
└── Temp/                              # 保留精华（约 5 MB）
    ├── 游戏开发构想.md                 # → 迁移到 research/
    ├── docs/singularity-echo/         # → 迁移到 research/
    └── plans/evolutionary-engine.md   # → 迁移到 research/
```

---

## 🚀 建议的执行方式

### 选项 A：手工执行（更安全，推荐）
1. 我提供详细的命令清单
2. 您逐步审查和执行
3. 每步确认后再进行下一步

### 选项 B：自动化脚本（快速）
1. 我生成完整的 shell 脚本
2. 您审查脚本后一次性执行
3. 带回滚点，出错可恢复

### 选项 C：分阶段执行（平衡）
1. 先执行阶段 1（补充缺失项）
2. 验证完整度达到 95%+
3. 再执行阶段 2-4（迁移+清理）

---

**您希望：**
1. 我立即开始执行阶段 1（补充缺失项）？
2. 我先生成完整的自动化脚本供您审查？
3. 我展示生成的 3 个核心文档内容供您确认？
4. 其他指示？

请告诉我下一步！

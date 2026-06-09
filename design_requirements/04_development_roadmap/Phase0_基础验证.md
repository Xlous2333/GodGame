# Phase 0 详细计划：基础验证期

**版本**: v1.0  
**状态**: [已批准]  
**最后更新**: 2026-06-08  
**时长**: 6个月  
**预算**: 75-100万人民币

---

## 1. 阶段目标

### 1.1 核心目标

**验证三大技术假设**:
1. 统一粒子系统能否达到性能要求？
2. 演化式发现引擎能否产生有意义结果？
3. 确定性回放能否在复杂系统中实现？

**非目标**:
- ❌ 不做游戏玩法
- ❌ 不做UI/UX
- ❌ 不追求内容丰富度
- ❌ 不做完整渲染

---

## 2. 三个里程碑

### M0.1 粒子系统基础（Month 1-2）

**交付物**:
```rust
// 核心数据结构
struct Particle { id, position, velocity, mass, energy }
struct Field { grid, values }
struct Relation { type, participants, strength }

// 基础能力
fn spawn_particles(count: usize) -> Vec<Particle>
fn advance_particles(dt: f32)
fn advance_fields(dt: f32)
fn detect_collisions()
```

**验收标准**:
- ✓ 10万粒子 @ 30 FPS（单线程）
- ✓ 基本碰撞检测工作
- ✓ 场传播工作（简单扩散）

### M0.2 多尺度与回放（Month 3-4）

**交付物**:
```rust
// 聚合体系统
struct Aggregate { coarse_repr, fine_particles }
fn refine_aggregate()
fn coarsen_aggregate()

// 回放系统
struct ReplaySystem { snapshots, deltas }
fn record_tick()
fn replay_to_tick(target: WorldTick)
```

**验收标准**:
- ✓ 50万粒子 @ 30 FPS（多线程）
- ✓ 聚合体精化/粗化不破坏守恒
- ✓ 回放100% bit-level一致

### M0.3 演化引擎验证（Month 5-6）

**交付物**:
```python
# 独立的演化引擎原型
class EvolutionEngine:
    def search(need, constraints) -> Solution
    
# 集成测试
def test_discover_simple_tech()
```

**验收标准**:
- ✓ 能在10万次迭代内发现3种预设模式
- ✓ 产生方案70%有意义
- ✓ 搜索时间 < 1小时

---

## 3. 团队与资源

**团队组成**（3-5人）:
- 1名技术总监
- 1-2名引擎工程师
- 1名AI工程师
- 0-1名工具工程师

**技术栈**:
- 语言：Rust（核心）+ Python（演化引擎）
- 工具：Cargo, Git, 性能分析工具

**预算分配**:
- 人力：60-80万
- 硬件：5-10万
- 储备：10万

---

## 4. 风险与应对

**风险1: 性能不达标**
- 应对：降低粒子精度或采用更激进的LOD

**风险2: 演化引擎质量差**
- 应对：增加引导权重到50%

**风险3: 时间超期**
- 应对：砍掉次要功能，专注核心验证

---

## 5. 决策点

**继续Phase 1条件**:
- ✅ 所有验收标准通过
- ✅ 团队信心 > 8/10
- ✅ 无致命技术问题

**调整方向条件**:
- ⚠️ 部分指标略低但有改进方向

**终止条件**:
- ❌ 核心技术根本不可行
- ❌ 性能差距 > 10倍

---

**下一步**: `Phase1_核心原型.md`

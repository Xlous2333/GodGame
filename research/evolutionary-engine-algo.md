# 演化式发现引擎 (Evolutionary Discovery Engine) 技术细节

## 1. 核心逻辑: 盲目试错与自然选择
*   **愿景**: 文明不理解物理，但能通过亿万次突变“撞到”物理规律的红利。
*   **作用对象**: `Noema Prime` 的 `pattern`（信息哈希/蓝图）。

## 2. 发现流程 (The Discovery Pipeline)

### 2.1 需求生成 (Selection Pressure)
*   引擎根据文明状态（如资源缺口、环境灾难）生成 `RequirementTag`。
*   例如: `[Need: Space_Travel] [Constraint: High_Gravity]`。

### 2.2 模式突变 (Genetic Mutation)
*   **交叉 (Crossover)**: 随机拼接两个已知蓝图的代码段。
*   **变异 (Mutation)**: 随机修改蓝图参数（如能量效率、结构频率）。
*   **每周期生成数千个候选模式。**

### 2.3 极速低保真模拟 (Fast Sandbox Testing)
*   **测试环境**: 开辟一个微型、简化的物理沙盒（仅包含 Layer 0/1 的核心逻辑）。
*   **评估指标**: 候选模式在沙盒中是否实现了 `RequirementTag` 的部分效果？
*   **筛选**: 99.9% 失败（爆炸或无响应），保留 0.1% 有微弱效果的“幸存者”。

### 2.4 迭代优化 (Iterative Refinement)
*   将幸存者作为父本，重复突变过程。
*   当效果强度 > 阈值时，正式“发现”新蓝图。

## 3. 科技爆炸涌现
*   单一蓝图的成功（如发现了利用时空泡曲率的方法）会迅速通过 Layer 3 的模因网络传播，导致文明实力的指数级跃迁。

---
**追溯**: 游戏开发构想宇宙沙盒文明系统.md

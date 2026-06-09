# 数据Schema与迁移规范 v0

状态：
1. 本文件属于 `Spec`，用于细化当前主干设计，不得反向改写上位 `Canon`。
2. 如需进入实施，必须再由对应 `Plan/Ops` 文档承接并补齐验证与回滚要求。


## 1. 目标
统一运行时数据结构、序列化格式、版本迁移策略，保证长周期迭代中的兼容与可回放。

## 2. Schema 分层
1. `RuntimeSchema`：内存结构（高性能，不直接外部暴露）。
2. `SnapshotSchema`：完整快照结构（持久化）。
3. `DeltaSchema`：增量事件结构（回放与审计）。
4. `ConfigSchema`：规则、参数、场景配置。
5. `ObservationSchema`：观测封套、解释证据与摘要输出。

共享结构对齐要求：
1. 所有跨系统共享结构的字段定义统一以《系统字典_v1》为准。
2. `Schema` 文档负责版本、兼容和迁移，不重新发明 `Particle`、`StructuralRelation`、`Aggregate`、`CrossPartitionAnchorOwner`、`TransformationReservationLedger`、`EpistemicEnvelope`、`InstructionPacket`、`InfoPacket`、`CausalLogEntry`、`SeedInfo`、`BuildMeta`、`ReplayBundle` 的字段版本。
3. canonical 真相、派生投影、观测封套必须分层建模，不得在同一 schema 中混写为一个“万能状态对象”。
4. 若某附属证据包需要扩展字段，必须放入附属 schema，并通过引用共享结构而非覆写共享结构主定义。

## 3. 版本规则
1. `schema_version` 使用 `major.minor.patch`。
2. `minor/patch` 允许向后兼容增量字段。
3. `major` 变更必须提供迁移器与回退策略。

## 4. 字段演进规则
1. 新增字段：必须提供默认值与迁移映射。
2. 删除字段：先标记 `deprecated`，至少保留一个大版本。
3. 重命名字段：禁止直接替换，必须双写过渡。
4. 枚举扩展：不得改动旧值语义。
5. 新增跨文档共享字段前，必须先在《系统字典_v1》登记，再进入主 schema。

## 5. 序列化策略
1. `Snapshot`：二进制格式（压缩、快速加载）。
2. `DeltaLog`：结构化文本或二进制流（可审计）。
3. `CausalLog`：可读格式（JSONL）优先。
4. `DiagnosticPackage`：JSON（UTF-8），包含 `schema_version`，字段顺序稳定。
5. `EvidenceSummary` / `ReviewTemplate`：JSON（UTF-8），包含 `schema_version` 与追溯元信息。
6. `EvidenceIndex` / `PolicyHistory` / `AuditArchive`：UTF-8 TSV，首行版本头+列定义。
7. `ReportSummary` / `ScenarioReport` / `SnapshotIndex`：UTF-8 TSV，首行含报表版本。
8. 专项后端或专项诊断流水线的细分结构，应落入对应附录或实现文档，不应挤占核心 Schema 主文。

## 6. 必备元信息
每个持久化包必须包含：
1. `schema_version`
2. `engine_version`
3. `ruleset_version`
4. `seed_world` / `seed_session`
5. `checksum`

说明：
1. `seed_world` / `seed_session` 的字段归属以 `SeedInfo` 为准。
2. `engine_version`、`ruleset_version`、`schema_version`、`checksum` 的字段归属以 `BuildMeta` 为准。

## 7. 迁移器规范
1. 迁移器命名：`Migrator_vA_to_vB`。
2. 迁移过程必须可审计，输出字段变更报告。
3. 迁移失败时禁止部分提交，必须原子回滚。

## 8. 兼容矩阵
1. 新引擎读旧数据：必须有明确支持窗口。
2. 旧引擎读新数据：默认不保证，需显式声明。
3. 回放兼容：关键版本需保留旧版回放路径。

## 9. 校验流程
1. 结构校验：字段、类型、范围。
2. 语义校验：关键约束（如 `due_tick >= emitted_tick`）。
3. 完整性校验：哈希与签名。
4. 分层校验：`CanonicalTruth`、派生投影与 `EpistemicEnvelope` 不得越层混存。
5. 所有权校验：`CrossPartitionAnchorOwner` 与落点 writer 分配必须唯一。

## 10. 工具要求
1. `SchemaDiff`：对比两个版本差异。
2. `SchemaLint`：检测破坏性变更。
3. `MigrationTest`：迁移前后状态哈希与关键指标对比。

## 11. 验收标准
1. 迁移成功率 100%（在支持窗口内）。
2. 迁移后回放链路可运行且一致性达标。
3. 无未登记字段写入。

## 12. 前置风险提示
1. 无 Schema 治理会导致存档不可用和回放断裂。
2. 无迁移测试会在版本升级时破坏长期实验数据。
3. 无兼容矩阵会使工具链和运行时语义分裂。


# 科研记录交换 0.1.1 候选修订

本稿完整描述首发候选 `ans-p1/0.1.1`，并说明对冻结 0.1 记录的兼容读取。“必须”表示候选互操作条件。关系和科学判断所需的学科语义由实际方法解释。

## 0. 信封与原字节

每个精确版本的标识以 `ni:///sha-256;` 和 43 位无填充 base64url 表示。摘要输入必须是实际取到的字节，不能先转换换行、转码、规范化 Unicode 或重排 JSON。目录、地点、可读名称、版本标签和语义关系都可独立变化。链接、摘要和来源声明不授予访问、执行或发布权限。由接收者授权的本地目录、镜像或其他解析器都可取件，不需要全局注册。

信封必须是无 BOM 的 UTF-8 JSON 对象，包含 `profile`、`kind`、对象 `body`，可加数组 `requires` 与对象 `extensions`。未知顶层字段不属于本候选。`requires` 的元素为 `{id, kind}`；`kind` 只接受 `record`、`bytes` 两种引用角色。任何不可缺的前提必须登记，包括正文列为硬引用的版本。扩展以自主管理的命名空间标识为键，每项为 `{critical, data}`，其中 `critical` 是布尔值。影响正确解释或使用域的扩展必须标记为关键。

| kind | body 必须提供的字段 |
| --- | --- |
| `asset` | `title scope content mediaType source` |
| `method` | `title scope skill capabilities input output` |
| `review` | `target scope dimension outcome reporter session method examined evidence independence runtime` |
| `challenge` | `target scope reason evidence` |
| `relation` | `subject object predicate scope evidence` |
| `view` | `policy snapshot states mode`；重演模式还须有 `replay` |

`title`、`mediaType`、`input`、`output`、`reason` 为非空文字；`capabilities` 是非空文字的数组，数组可空。`scope` 为非空文字或由方法解释的结构化对象。媒体载荷可以是原始论文、数据、证明或程序等，是否解释和执行由实际能力、科学条件及宿主权限决定。`relation.predicate` 可为 `related`、`equivalent`、`corrects`、`supplements`、`supersedes`，后四种必须引用证据。挑战没有见证可以保留为待调查反对意见。

## 1. 绑定可重演的视图

新 `view` 在原有 `policy`、`snapshot`、`states` 上增加 `mode`。

- `declared` 传达发布者在所列快照上的状态声明，省略 `replay`。历史 0.1 视图按声明读取，所记状态和 NI 原样保留。即使历史视图已经固定政策记录，也须另有证据才能声称已重演。
- `replayable` 必须另有 `replay: {config, initial, challenges, evaluator}`。四项分别绑定实际配置、初始采用集合、实际应用的挑战集合或序列、评估语义或实现。可绑定足以独立重实现的精确语义规范及其所需输入，也可绑定精确程序及影响结果的环境和解释能力。名字或不完整的描述不足以建立可重演性。顺序、时间、环境或其他影响结果的输入也须通过固定对象及不可变引用绑定。
- `policy` 独立硬绑定。使用已有的 `requires`，政策和快照条目为 `record`，`replay` 四项为 `bytes`。政策可另列入 `snapshot`，列入本身不增加状态目标。只用于解释或政策输入的材料不必重复列入快照，仍须绑定和按角色核验。
- `snapshot` 必须列明全部声明的状态目标及评估器实际参与状态计算的记录版本，包括配置或其他固定输入所引用的必要记录，以及计算所需的记录前提。每条 `states` 用精确 `target`、非空状态及非空 `reason`，同一目标只列一次。接收者按绑定的评估语义比较所声明的目标，报告匹配、不匹配或 `cannot-replay` 及理由。必要状态记录未列、引用内容缺失或语义不受支持时，保留原声明并报告不可重演。重演不得从同名旁置文件、当前分支、默认采纳状态或隐含系统配置补值。
- 私有配置无法交换时，可另行生成 `declared` 视图并说明不可独立重演。若已有 `replayable` 记录但接收者缺少获准输入或解释能力，应保留原声明并报告具体缺项。内容摘要不授予访问权限。对任何一方的重演结果的验证也不转移其采用决定。

## 2. 消费分层

| 层 | 应报告的事实 |
| --- | --- |
| 原字节 | 所取字节是否匹配 NI；缺失、受限和摘要冲突的事实 |
| 结构 | profile、kind、字段、类型和必需引用角色是否符合 |
| 必要依赖 | 按声明角色核对后，是否存在未取得、损坏或其他阻断的硬前提 |
| 专业解释 | 本次能力及版本是否能解释所需正文、载荷及关键扩展 |
| 科学适用性 | 精确目标、条件与证据范围相交后，方法能覆盖哪些问题；无法判断时明记 |
| 实际验证 | 何人或何会话以何方法、资源和版本做了什么，实际证据覆盖哪一维 |
| 局部采用 | 哪一方依据哪版政策采用何对象、何范围；未采用、待审及机械阻断分别记录 |

`review.outcome` 可为 `accept`、`reject`、`partial`、`insufficient`、`out-of-scope`。前三种必须列可复查证据。即使自报 `accept`，方法范围外的判断也只能作为历史陈述留存，不能作为适用该范围的已验证裁定；缺少适用性或实际使用证据时应如实标为未建立。科学正确性、物理或工作适用性、原始来源与原创性可分别报告；一次消费的格式成功、同模型认可或复算成功不能自动证明其他维度。局部政策可把未采用状态表达为候选或等待，还须允许读者看见独立的机械阻断原因。

`dimension`、`session` 是非空文字。`reporter`、`runtime`、`independence` 各自允许非空文字或非空 JSON 对象，0.1 兼容读取也接受两种形式。应保留自报、未知及有证明的区别。不要求互认本地学科维度名、会话标识或对象中的键。消费方不能仅因能解析这些字段就把自报身份看成已验证。

可交换尚未完成或范围受限的审查。声称实际查验精确目标时，`examined` 应包含该目标 NI，或提交等效、明确且可核查的目标使用证据。是否证实执行和结论仍须根据证据判断。另一版本、范围标签和运行时自报不能填补该证据。无法建立实际查验时保留声明及理由，结构成功仍可报告。

## 3. 字段与角色

| 正文引用 | `requires[].kind` 及解释 |
| --- | --- |
| `asset.content` | `bytes`，由 `mediaType` 和适用扩展解释 |
| `method.skill` | `bytes`，指实际 Skill 字节；需要附带脚本、资源、依赖时通过精确清单或硬依赖绑定 |
| `review.target`、`method`、`examined[]` | `record`，须与实际目标、方法及看过的记录版本一致。`method` 指方法记录 |
| `review.evidence[]`、`challenge.evidence[]`、`relation.evidence[]` | 每个引用在 `requires` 唯一声明为 `record` 或 `bytes`。作为 `record` 时递归验证，作为 `bytes` 时由学科方法按适当格式解释 |
| `review.methodUse` | 可选，须是 `evidence[]` 已列的 `record`。也可在其他证据中绑定实际使用；出现此字段本身不构成已验证 |
| `challenge.target`、`relation.subject`、`relation.object` | `record`，始终指向所声称的精确版本 |
| `view.policy`、`snapshot[]`、`states[].target` | `record`。状态目标必须已经在快照中 |

同一 NI 在同一信封的 `requires` 中只出现一次，一个条目可以满足多个相容的正文位置。其他硬前提也应列入 `requires`。软发现线索可以保留在元数据中。被识别为 JSON 的载荷仍保有声明的 `bytes` 角色，不因可解析而视为通过记录校验。

`requires` 声明消费时的校验角色。目录 `kind` 只是发现提示，冲突应能被诊断，不能据目录替换或降低校验。应继续用原声明角色核验获准取到的对象。同一 NI 在不同信封可按不同角色使用，同一信封可通过显式包装记录连接两层。权限由宿主决定。验证结果不得在不同角色或解释能力版本间误复用。

`examined`、`evidence`、`snapshot` 是各自无重复的精确引用数组。候选之外的本地研究继承表达可以用 `asset` 绑定收据载荷、以 `supplements` 关联精确端点并通过 `requires` 标示前提。载荷内项目名、是否另有明确 content/Skill 引用及其布局由使用者解释，无需新增全球继承 kind。

新记录的来源用 `source.locator`（非空字符串）与 `source.access`（`available`、`limited`、`restricted`、`unknown`）。`asset` 必须有 `source`，其他 kind 添加此字段时遵守相同形状。兼容读取仅在 0.1 接受 `source.location` 作为只读别名；两个字段同时出现须完全一致，冲突暂停使用并报告 `ambiguous-locator`。对已有证据记录不降格为裸字节。兼容读取失败时保留原件与精确阻断原因。若写出新版本，另存新 NI、原 NI 和转换理由，任何替换须作为新的绑定明确提出。

## 4. 解析、取件与解释

- NI 数据部分严格使用 43 个无填充 base64url 字符表示 SHA-256 的 32 字节。用解码并重编码检查未使用尾位为零。摘要绑定原字节。JSON 数字在解码前按 `-?(0|[1-9][0-9]*)` 识别，再检查绝对值不超过 9007199254740991；接收 `-0`，它与 `0` 仍是不同的原字节。禁止小数、指数、BOM、未配对 surrogate 及任意嵌套层的重复解码键（含转义后同名）。这些词法规则不约束不透明载荷。[RFC 6920](https://www.rfc-editor.org/rfc/rfc6920) · [RFC 4648 §3.5](https://www.rfc-editor.org/rfc/rfc4648#section-3.5) · [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259)
- 区分 `unsupported-profile` 与支持的 profile 下的 `unsupported-kind`。具名关键扩展须用所支持的语义版本解释已核验字节。已知处理机制但必要输入未取得时，保留取件层的 `unresolved`、`integrity-error` 或权限原因，并记解释 `input-unavailable` 或未执行。处理能力缺失可单独报告 `unsupported-critical`，即使同时缺件。字节已齐却不支持其值或不能解释实际载荷时，也报告 `unsupported-critical`。并存的独立阻断均保留。以上阻断均不能通过硬依赖。未知非关键扩展保留原样；任务确需其中内容时报告能力不足。
- 坏镜像后继续尝试获准的位置，保留各次稳定机器原因，区分目录未列、`not-found`、`permission-denied`、`integrity-error`、`unavailable` 或其他明确原因。成功后只提供已核验字节。无好副本时，可保留 `integrity-error` 或 `unresolved` 作为汇总，但拒绝访问不能作为全局不存在的依据。失败不得输出正文、凭证或敏感绝对路径。在预算内保留独立硬前提的多项已知阻断和失败角色，不要求全局排序。在获得权限后，字节成功缓存仅针对已验证的原字节；记录结构和解释校验须重新按当前版本执行，或分别按校验角色、profile 和能力版本缓存。
- 参与入口应默认按目录自动核对 NI，在摘要成功前只返回发现指针和失败原因，校验失败不显示所取正文。按预览的原始载荷开展实际工作前，还须完成相应的角色、依赖及适用判断。已验证字节可由下一步的消费者解释。包目录、命令形式及提交方式由宿主决定，不需要人工填写摘要才能预览。

## 5. 局部范围、纠错与方法

具有继承意义的关系只在端点及支持证据共同覆盖的范围内适用。不能证成范围包含时留下待审状态；`related` 供发现。等价、推广性使用或纠错由审查者说明可迁移的条件和论证；等价保留两个原标识。追加纠错后硬前提仍绑定旧 NI。库可标注受影响的下游并重新核查，新的依赖绑定须写出新版本。

新 `partial` 裁定记录 `coverage: {covered, uncovered}`，两项用明确范围的非空文字或非空可解释对象，仅报告实际已知的覆盖和未覆盖范围。原 0.1 部分裁定保留其范围陈述和既有未覆盖项。缺少明示范围时报告覆盖不明；不得从标签或自然语言自动推断覆盖已穷尽。域外见证和没有查验证据的反对意见可交换，其信息不能代替域内反例。

方法目录给出方法和 Skill 的精确引用、可取得位置、适用信息及所需资源。可选 `method.resources` 给出能力或资源描述；必需文件或代码版本须另绑定精确引用。发现、资源就绪、实际使用分别记录。实际使用证据至少关联精确方法、Skill、目标、覆盖、环境和操作或输出，允许由独立审查或具备能力的宿主验证。宿主决定是否能访问或运行任何文件。[Agent Skills 规范](https://agentskills.io/specification)

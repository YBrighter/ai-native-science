# probation/1｜合成视图重演语义

本文件的原字节可作为 `view.replay.evaluator` 的载荷。实现可以独立编写。使用本规则的政策载荷为 JSON `{"strategy":"probation/1"}`，配置载荷为 JSON 对象 `{"onMissingAdoption":"waiting"}` 或同形状的 `candidate`。初始采用与已应用挑战载荷分别是无重复、精确 NI 的 JSON 数组。按信封所声明角色校验全部输入字节。

状态目标必须是在 `snapshot` 内列明的资产记录。初始采用对象、被应用挑战及其目标、参与计算的资产硬 `record` 前提递归进入快照；缺少成员或输入无法核验时，报告 `cannot-replay`。资产的硬 `record` 前提均参与本规则，沿依赖检查状态。政策只作为独立绑定的解释输入；把政策另列到快照不会扩大声明投影。整数范围采用 `{"domain":"integer","min":"…","max":"…"}` 的十进制字符串闭区间。

对每个声明目标依次应用以下规则，命中即停止。

1. 已应用挑战指向该目标，精确见证是 ASCII 数字零及换行 `0\n`，且目标整数域含零，返回 `challenged` 与 `in-domain-witness`。
2. 任一硬记录前提的状态不是 `adopted`，返回 `blocked` 与 `hard-prerequisite`。
3. 目标位于初始采用集合，返回 `adopted` 与 `initial`。
4. 否则使用配置中的状态并给出理由 `no-initial-adoption`。

按声明的 `states` 顺序比较每项 `target`、`state`、`reason`，报告匹配或不匹配。旁置文件和当前主分支不参与计算。状态只属于这个合成的局部政策。本规则不调用外来程序。

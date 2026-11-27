
# 科研交接与外部审查发现

[English](COLLABORATION.md) · [运行跨库示例](examples/cross-library/README.md) · [候选范围和许可](COLLABORATION-LICENSE.md)

> 请阅读本页和所给科研库的当前入口，先核验我有权交给你的指定版本，再继续工作。请分开记录实际查过、实际使用和尚未取得的材料。

这是[科研协作约定](RESEARCH-COLLABORATION-0.1.zh-CN.md)及[发现规则](DISCOVERY.md)的可选上层布局。科研信封仍按 [0.1.1 交换规范](profile-0.1.1-rc.md)及原始 NI 读取。独立科研库可以选用等价布局和实现。

## 精确交接

实时仓库和分支供导航。历史版本用完整 commit、目录相对路径和目录原字节 SHA-256。附件发送者另存 `ans-handoff/0.1` 请求，逐项给出局部 ID、任务用途、实际附件长度及 SHA-256、指定 commit/tree、所需目录，以及确有指定时的目标 NI 和 `record` 或 `bytes` 角色。权限及缺件说明只记录现状，宿主决定实际授权。

本地 Git bundle 可用 `handoff.py describe` 从真实字节生成请求，再由接收者用 `intake --bundle ID=PATH` 核验。新回执按运输、快照、目录、目标逐层记录应到和实到，并注明 `match`、`mismatch`、`unavailable` 或 `not-checked`。文件名不代表身份。换附件必须重验；若经授权换用另一输入，另记实际版本、范围及偏差。指定版本未取得时暂停依赖它的工作。补正追加新回执并保留第一次失败，科学使用另由工作收据记录。[实跑命令](examples/cross-library/README.md)

ZIP、非 Git 对象或实时 Git 交接可人工按相同原则处理。先固定可用的原字节、清单、提交及目录摘要，再逐项核对；没有单独附件时可省运输摘要。当前辅助程序仅实现本地 Git bundle。核验不会执行外库脚本，也不会访问任何网络地址。对本机授权路径使用只读副本。

## 工作来源

用现有 `asset` 绑定一个 `ans-work-receipt/0.1` JSON 载荷，媒体类型为 `application/vnd.ans.work-receipt+json`。先保存产物，再写收据。一次工作可覆盖多项，不必改写旧对象或让它们反向依赖收据。

- `covers` 按精确 record NI 写明产生、转录或复核及实际范围。将覆盖对象作为收据本身的 record 依赖。
- `actor` 记录实际署名或别名、来源依据和模型。可得时留下提供者、部署、配置、会话与环境。未知信息用 JSON null，身份自报和宿主核验分别标明。
- `relationship` 说明作者回应、独立推导、同方法重跑及共享输入、控制者、工具等共因。
- `inputs` 区分用过、检查过、线索、缺件与未查。只把确实必要的输入列成硬依赖。
- `method` 绑定实际方法 record 和 Skill bytes。用 `runs` 写实际动作、成功、失败或未运行，以及可得的时间、退出码、脚本和输出精确版本。
- `rights_and_limits` 写清许可、共享边界和覆盖缺口。保留分歧收据，不提交私人聊天、凭证或未授权配置。

完整字段及空值约定见[英文互操作说明](COLLABORATION.md#link-the-work-to-the-records-it-actually-covered)。旧记录无需补填，审查信封原有裁定、方法和运行字段继续有效。

## 独立库、连接与采用

独立库最低入口是根 README、`discovery.json`、一个或多个实际 catalog、可取原字节、HANDOFF 及权利说明。README 给出当前领域及入口，用 Git 标签或历史路径连接旧 HANDOFF。独立建立仓库即可，无需 fork 参考库。保留现有 `sources.json` 的仓库快照和实际 HTTPS+commit 两种描述。授权镜像按原字节校验并记真实来源，镜像落盘位置和原地址分别保存。取得网络资料后可显式传给 `ans.py --source`。

B 在自己的库登记绑定精确目标的 review、challenge、方法、证据及关系。获准后向 A 发送目标 NI、审查/证据 NI 和固定目录定位。通知、接收、列入目录、取得、查验、局部采用各自记录。A 可以保留外部定位并维持自己的判断。第三方拿到 B 的授权固定定位后也可直接读取。

对私下附件，可在根目录旁放 `collaboration.json`，让 `peers` 指向相对 handoff 路径和局部 ID，接收者显式将 ID 映射到真实附件。运行 `review_lookup.py EXACT_NI --catalog PATH --attachment ID=PATH`，只查已获准的目录和一步明确连接。Issue/PR 文本仅作为待接收线索。输出保留精确方向、证据角色、来源和缺件。没有匹配时结论仅限实际查过的目录。旧审查仍指向旧 NI。原生 `declared` 视图保留发布者、政策和状态，查询不重演政策，也不自动采用裁定。[字段及运行边界](COLLABORATION.md#maintain-an-independent-catalog)

[合成跨库示例](examples/cross-library/README.md)可从干净目录运行。它验证本地机械协作流程。真实科研质量、公开远端自动发现、跨用户权限及异构模型独立性仍需各自的证据。

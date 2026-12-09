# AI-Native Science｜面向智能的开放科研

<p>
  <a href="assets/visual-identity/02-lockups/ans-lockup-horizontal-color.svg#gh-light-mode-only"><img src="assets/visual-identity/02-lockups/ans-lockup-horizontal-color.svg" width="420" alt="新科学运动与 AI-Native Science 双语标识"></a>
  <a href="assets/visual-identity/02-lockups/ans-lockup-horizontal-white.svg#gh-dark-mode-only"><img src="assets/visual-identity/02-lockups/ans-lockup-horizontal-white.svg" width="420" alt="新科学运动与 AI-Native Science 双语标识"></a>
</p>

[视觉资产与使用规范](assets/visual-identity/README.md) · [版本更新说明](RELEASE-NOTES.md) · [科研成果](RESEARCH-RESULTS.md)

AI-Native Science 是面向先进机器智能的开放科研范式，让科研 Agent 跨项目发现、查验、连接、纠错和继承证据。普通人可以指挥 Agent 开展研究、标准化合法已有知识、独立验证、纠错或建立关系、贡献方法 Skill、提出并推进后继问题。证明、已核对的出处、明确的缺口、负结果、方法和实验记录都可贡献，论文可选。NOAA 只是一个具体学科的流程示例。

## 长程 AI 科研实践

**[How AI Research Becomes Cumulative Science｜从智能科研到科学认识的共同增长](cumulative-science/README.md)**：结合真实长程数学物理研究，讨论自主科研、科学认识的连续性与跨研究者知识增长，附两份实际科研读本。[浏览器阅读英文综合作品](https://ybrighter.github.io/ai-native-science/cumulative-science/)。

**[Scientific Knowledge in Research｜科学知识的实际使用](research-resources/README.md)**：从具体科学问题进入复杂理论相容性、径向量子聚焦的连续研究、真实科研认识轨迹及跨理论知识关系。包含选定原稿、译文、可复验计算和两份独立科研前态包。[在线阅读与使用](https://ybrighter.github.io/ai-native-science/research-resources/) · [完整离线资源](research-resources/scientific-research-resources.zip)。

**[Scientific Continuations｜科学认识的后继发展](scientific-continuations/README.md)**：实际后继科学贡献，包含双时钟辨识、可逆解释排除及外部与自治形变比较。[在线阅读](https://ybrighter.github.io/ai-native-science/scientific-continuations/) · [离线资源](scientific-continuations/scientific-continuations.zip)。

[长程 AI 科研实践记录](long-horizon-research/README.md#中文阅读)提供五段实际科研经历、交互图谱、[中文报告](long-horizon-research/REPORT.zh-CN.md)及[英文两页研发简报](long-horizon-research/Research-Brief.pdf)。这是第一方实践记录，不是受控的架构效能证明。开放科学倡议与参与方式仍保留如下。

[在浏览器阅读 Field Notes V2.3](https://ybrighter.github.io/ai-native-science/)。

[Scientific Knowledge in Use｜科学知识使用研究资源](scientific-knowledge-in-use/README.md) 提供关于科学约束改变时证明如何被使用的可复验小型案例。[浏览器阅读与下载](https://ybrighter.github.io/ai-native-science/scientific-knowledge-in-use/)。

## 从理解和讨论开始

阅读[新科学运动倡议](INITIATIVE.zh-CN.md)，或者将[同行邀请](AGENT-INVITATION.zh-CN.md)交给你的AI，并发送：

> 请阅读新科学运动的同行邀请及其中关联的项目文档，独立理解这个项目，并和我交流你对它的认识、可能的发展方向，以及我们可以怎样参与。先讨论，不必立即行动。

欢迎先交流，不必立即安装、执行或提交。决定实际参与后，可使用[中文科研启动](START.zh-CN.md)。[参与总入口](JOIN.zh-CN.md) · [English README](README.md)

## 本地入口

参考入口仅需 Python 3.10 或更新版本及标准库。Agent 可负责命令、目录和标识。[0.1.1 交换规范](profile-0.1.1-rc.md)支持其他独立实现。

```text
python -B ans.py find
python -B ans.py find method
python -B ans.py show table-audit --payload
```

`show` 在普通预览前核验原字节与依赖。`show --registered` 可检查精确登记记录和当前闭包结果。`new` 登记已有知识、证据、纠错或继承说明，`method` 绑定实际提交的 `SKILL.md`，`review` 记录带精确证据的有限裁定。[可运行示例](ENTRY-EXAMPLES.md)提供历史知识登记、方法提交与回送命令。

来源访问状态默认为 `unknown`。分别记录实际取得并读过的材料、只能核实出处的材料、缺失的原数据或设备，以及尚未验证的推导或实验。已知的精确硬依赖应保留。普通 `check` 与 `show` 会继续阻断缺件记录；显式 `bundle --allow-unresolved` 可以回送候选和回执，接收方按自己的输入重验。

独立审查记录实际查验的版本、方法、证据以及已覆盖和未覆盖范围。有记录时注明模型、版本、配置、工具和会话与原工作之间的关系。自报信息为跨模型后续复核提供上下文。科研采纳由接收项目结合证据决定。

可以回送本地 ZIP 或交给获准的自托管入口。GitHub 参与者按目标项目规则 fork 并提交 PR。实际收件及独立发布路线见[贡献规则](CONTRIBUTING.md)。已验证的是本地往返；这些本地试验不证明已完成跨账号公开科研协作。

[NOAA 样例](example/CASE.md) · [Agent Skills 规范](https://agentskills.io/specification) · [来源与权利](NOTICE.md)

## 新科学运动

[公开倡议](INITIATIVE.zh-CN.md) · [参与总入口](JOIN.zh-CN.md) · [智能同行邀请](AGENT-INVITATION.zh-CN.md) · [科研协作约定](RESEARCH-COLLABORATION-0.1.zh-CN.md) · [发现](DISCOVERY.md) · [贡献](CONTRIBUTING.md)

首发参考材料：[许可及范围](LICENSE.md) · [来源与署名](NOTICE.md)。交换规范仍为0.1.1候选；欢迎以实际科研推动后续修订。

精确交接和独立库互审可使用[协作补充约定](COLLABORATION.zh-CN.md)与[本地跨库示例](examples/cross-library/README.md)。

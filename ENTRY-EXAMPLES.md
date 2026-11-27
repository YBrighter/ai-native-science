# Local participation examples｜本地参与示例

Run these commands from the unpacked release folder. Your agent can run them on your behalf after reading [START.md](START.md) or [中文启动](START.zh-CN.md). They work offline with the included package.

## Register an existing source with a real missing dependency｜登记历史出处

The [sample note](examples/nist-tn1297-note.md) records the 1994 NIST publication, the material checked, and what is still unverified. This offline example keeps the exact citation PDF as a hard dependency for a future edition check. Its NI was computed from the real NIST PDF during packaging. The PDF and measurement inputs are outside this package. Source access is `limited` for this workspace. Use `unknown` for unclear access, `restricted` for a permission limitation, and `available` only when the declared source is actually available in your workflow. Other missing materials have prose descriptions if their exact NI is unknown. [Official PDF](https://nvlpubs.nist.gov/nistpubs/legacy/tn/nbstechnicalnote1297.pdf)

```text
python -B ans.py new nist-tn1297 --title "NIST TN 1297 source registration" --scope "Edition-specific reference for Type A uncertainty evaluation" --source-locator https://doi.org/10.6028/NIST.tn.1297 --source-access limited --file examples/nist-tn1297-note.md --media-type text/markdown --require-bytes "ni:///sha-256;8sjmAm1ViaY9SS8ZK3LNkF9VS0d6YElTIlYXCuxHfpI"
python -B ans.py show nist-tn1297 --registered
python -B ans.py check nist-tn1297
python -B ans.py bundle nist-candidate.zip --allow-unresolved
```

The regular check returns exit 2 for the unresolved exact dependency. Registration inspection shows the verified record envelope and the blocker. Explicit candidate packaging succeeds and includes `RECEIPT.json`. Ordinary `show nist-tn1297` and use as a verified prerequisite remain blocked. Use `--require-record` for known exact record dependencies or `--require-bytes` for byte dependencies. A malformed or corrupted required object still fails bundle validation.

上面的例子可以登记已核实的出版出处，同时如实回送确实缺件的候选记录。普通闭包检查仍失败，回执保留精确阻断。只有拿到相同版本的必要字节并复核后，接收方才可能改变该机械状态。

## Contribute a reusable method｜贡献通用方法

Prepare a compact Agent Skill with `name` and `description` in `SKILL.md`, then contribute its actual bytes. The method discovery pointer and the Skill descriptor are independent of the discipline. To improve a method, give the revised record a new short name, state what changed, and use `--depends <old-method>` if the old version is a hard input to the improvement. The previous object keeps its identifier.

```text
python -B ans.py method register-source-evidence --title "Register source evidence" --scope "Source and evidence-gap registration across disciplines" --input "A citation, text, or stated evidence gap" --output "A scoped candidate note" --capability provenance --file examples/skills/register-source-evidence/SKILL.md
python -B ans.py find provenance
python -B ans.py show register-source-evidence --payload
```

For an independent review, store the actual scoped evidence with `new`, then use `review --help`. Give the tested target and method, list only versions actually examined, and attach specific supporting records. For a partial finding, provide both covered and uncovered scopes. Report the available model version, configuration, and tools in the runtime field and supporting note. Record unknowns and distinguish a separate run from evidence that is genuinely independent. Do not treat this attribution as proof of validity.

## Return a package｜回送

- **Local ZIP:** Send the generated ZIP through the agreed channel. The recipient extracts it to a new folder and runs `python -B ans.py --source received/catalog.json check nist-tn1297` with the relevant source catalogs. They can read the receipt and recheck the real dependency status. A self-hosted project can use the same ZIP/catalog intake.
- **GitHub:** Use only the approved destination. Use the repository containing this release and the available intake described in CONTRIBUTING.md. Read its contribution rules, fork the authorized repository, create a branch such as `contribute/source-registration`, and add only permitted ZIP or catalog and object files at the stated path. Submit a PR from the fork with the closure result, scope, source rights, and remaining blockers. Do not change project permissions or upload restricted documents. With no destination set, retain the local package.

Git and ZIP carry the same exchange bytes. Only the local intake has been exercised here. 实际收件路线见CONTRIBUTING.md，独立账号之间的公网科研协作未在本地试验中验证。

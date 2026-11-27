
# Local cross-library exercise / 本地跨库练习

This generated fixture is an engineering exercise. A initially records a deliberately false divisibility statement. B checks four residues, adds a witness, a method and its actual script and run evidence, and records a bounded review, a challenge and a relation. A keeps the original NI, adds a separate revision, and links B while keeping its own adoption decision. C's reader checks the visible catalogs using the exact target NI. All roles are simulated by a local generator for this exercise. [License scope](../../COLLABORATION-LICENSE.md)

本例用故意为假的整除命题演示跨库审查、反例、版本修订与局部采用。生成器开两个真实的独立 Git 根，第三方在干净检出里查询。操作仅涉及合成夹具。先从目录根运行。需要 Python 3.10+ 和支持 `git init --initial-branch` 的 Git。命令适用于 PowerShell 和常见 POSIX shell。

```text
python -B examples/cross-library/build_demo.py demo
python -B handoff.py intake demo/A1.handoff.json --bundle revision-a1=demo/B0.bundle --output demo/first-intake.json
python -B handoff.py intake demo/A1.handoff.json --bundle revision-a1=demo/A1.bundle --output demo/corrected-intake.json
git clone -b A0 demo/A0.bundle demo/C-before
git clone -b A1 demo/A1.bundle demo/C-after
python -B review_lookup.py 'ni:///sha-256;O9x59bBftkKmvWMBx1VHED68FJQFVd52eOr_LH5v3R4' --catalog demo/C-before/catalog.json
python -B review_lookup.py 'ni:///sha-256;O9x59bBftkKmvWMBx1VHED68FJQFVd52eOr_LH5v3R4' --catalog demo/C-after/catalog.json --attachment review-b0=demo/B0.bundle
```

Run these commands individually. The first intake intentionally exits 2 with the transport mismatch. The corrected one exits 0 and leaves both receipts. `demo/trial.json` has the exact commits and NIs produced by this run. C-before has no connecting pointer. C-after lists and verifies B's authorized bundle, old target, review, challenge, relation and declared views. Removing the attachment argument produces an explicit connection gap. As an alternative, a third party can authorize B directly using its extracted or clean Git catalog plus the exact A0 catalog as a dependency source.

The A1 README points to current discovery and the connected external catalog as well as the preserved A0 handoff and tag. The review describes bounded coverage, the witness is separately addressable, and A's view explicitly records local non-adoption of B's review. Both publishers' declared views remain queryable. The example supplies no authority for actual scientific adoption, no real independently dispatched model, and no remote service. [English guide](../../COLLABORATION.md) · [中文约定](../../COLLABORATION.zh-CN.md)

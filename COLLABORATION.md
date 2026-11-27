
# Exact research handoffs and outside review

[中文](COLLABORATION.zh-CN.md) · [Run the local example](examples/cross-library/README.md) · [Scope and licenses](COLLABORATION-LICENSE.md)

> Read this guide and the source repository's current entry. Verify the specific inputs I can share before using them. Record separately what you checked, what you used, and what remains unavailable.

This optional layout supplements the [collaboration agreement](RESEARCH-COLLABORATION-0.1.md) and [discovery rules](DISCOVERY.md). Existing exchange records and NI continue to work with [0.1.1](profile-0.1.1-rc.md). Implementations can choose compatible layouts and readers.

## Send an expectation, receive actual bytes

Pin the exact version and describe what the recipient is expected to do. A live repository or branch helps people navigate. Use a full commit and catalog digest for historical references. A grant of access comes from the host or owner.

- For a local Git bundle, run `python -B handoff.py describe` with the actual bundle, full `--commit`, and one repeated `--catalog PATH` per catalog. Supply `--id`, `--scope`, `--access`, and `--access-note`. Add `--ref` only when the advertised ref itself must point to that commit. Use `--record EXACT_NI` or `--bytes EXACT_NI` for explicitly requested objects. [Runnable commands](examples/cross-library/README.md)
- The resulting `ans-handoff/0.1` JSON has an `inputs` list and unique local IDs. Each input records the intended scope, original transport SHA-256 and length, exact commit and tree with optional advertised ref, catalog relative paths and raw SHA-256, target NIs with roles, and declared access notes. Write the descriptor outside the bundle whose digest it records. Empty `catalogs` indicates none were specified, and the scope or access note explains why. Empty `targets` leaves selection to the recipient.
- The receiver passes an explicit `--bundle ID=PATH` to `intake` for each authorized file and saves a new `ans-intake-receipt/0.1`. The receipt binds the descriptor's original bytes and records requested and observed values, command stages and exit statuses. A wrong filename can still carry the right bytes. A valid Git bundle can still lack the intended commit or object. Check the transport, then the commit, catalog and requested target bytes and role. Verify the full dependencies and domain fit separately.
- A missing file, unavailable permission or mismatch stops work requiring that input. Record the actual failure. A different input can begin a separately authorized task with a documented new scope. After a correction, add a fresh intake receipt without overwriting the earlier receipt, inputs or work. An intake match records mechanical access, and a later work receipt records actual scientific use.
- The helper implements the Git-bundle subset. With a ZIP, pin the archive byte length and SHA-256, verify safe file paths and each required original byte against its manifest or NI, and record the same requested versus actual facts. With a live Git transport, omit the single-file transport identity and use the full commit, catalog path and SHA-256. These are manual workflows in this candidate. Record unknown constraints explicitly for historic inputs.

The helper reads no remote and runs no contributed program. It uses bounded local bundle and blob sizes, rejects unsafe relative paths and reparse points, and emits reasons rather than failing file contents. Supply approved local paths and keep their directory trees read-only during verification. Git parsing is a trusted host operation here. Run copies in an appropriate sandbox if local inputs or resource demands exceed your host's trust boundary.

## Link the work to the records it actually covered

Use a small JSON payload of media type `application/vnd.ans.work-receipt+json` bound by an ordinary `asset` with an entry in the same catalog. A legacy record can be used without a receipt. One receipt can cover several results. Create the results first and let the receipt point back to them. Common fields in `ans-work-receipt/0.1`:

| Field | Suggested contents |
| --- | --- |
| `covers` | At least one exact record NI with `role` and `scope`. Say whether this work generated, transcribed or checked it. Declare covered records as record requirements of the receipt. |
| `actor` | `attribution` (a real name or chosen alias), `basis` (`self-reported`, `runner-observed`, `host-verified` or `unknown`), and `model` (text or null). Include provider, deployment, model configuration, session and runtime where actually available. Use JSON null for details known to be unknown. |
| `relationship` | Original, author response, independent derivation, same method rerun or other real relationship. Include actual common controllers, inputs, tools and model families where known. |
| `inputs` | NI or null, actual role and status (`used`, `checked`, `lead`, `unavailable`, `not-checked`). Include scope and snapshot when useful. Declare hard edges for indispensable inputs only. |
| `method` | Known exact method `record` and `skill` NIs as hard edges when this method is needed. Use null when absent or unavailable, with the reason in limits. |
| `runs` | Actual `action` and `status` (`ran`, `failed`, `not-run`). Add known UTC time, environment, command and exit status. Use known exact `result`, `log`, `script` NIs with their roles when supplied as required artifacts. An empty list is allowed for work with no run. |
| `rights_and_limits` | Permission and license scope plus omissions, unknowns and what the evidence does not cover. |

Retain contradictory receipts. Source claims, method use and model attribution can be self-reports. Include only evidence whose contents you may share, and keep credentials, private settings and transcripts out of payloads. The original review's scope, outcome, evidence and runtime remain readable without this optional supplement.

## Maintain an independent catalog

Keep a root README with your current research range and entry, a `discovery.json` listing your catalog paths and SHA-256, byte-addressed objects, a handoff and rights notes. Use a separate history link or pinned Git tag for older handoffs. A scientific library can use its own Git root, policy and compatible tools. [Existing catalog shapes](DISCOVERY.md)

- Keep the existing `sources.json` forms. A `repository-snapshot` descriptor points to a catalog in the same fixed snapshot, including a byte-preserving authorized mirror. A `git` descriptor points to an actual authorized HTTPS repository, full commit, root-relative catalog path and SHA-256. Retrieve it through your host, verify the descriptor, then pass the actual local catalog to the reader or to `ans.py --source`. Preserve its origin separately from the mirror and staging paths. This candidate has no automatic HTTPS fetching.
- Publish a scoped review, challenge, supporting evidence or relation in the reviewer’s own catalog. If authorized, notify the target library with the exact target NI, review/evidence roots and fixed source locator. Keep receiving a notice, listing a peer, retrieving and checking it, and adopting a claim as separate events. A third party with a permitted fixed locator can inspect the review even if the target library never adopts it.
- For a local attachment, the optional `collaboration.json` beside the explicitly selected catalog uses `{"format":"ans-collaboration/0.1","peers":[{"input":"review-b0","handoff":"incoming/review-b0.json"}]}`. The relative handoff path stays within the selected directory. The receiving agent maps the ID to the actual file via `--attachment ID=PATH`. A declared pointer, cooperating mirror or mapping conveys only a retrieval route. Omit real public addresses for local-only sources. Optional `leads` entries with `kind` (`issue` or `pull-request`) and `note` represent text referrals awaiting a catalog.
- Use `review_lookup.py EXACT_NI --catalog PATH` and repeat `--catalog` for explicitly authorized local catalogs. A local catalog is read from the supplied directory with its observed digest. For a historical reference, use a pinned clean checkout or a verified bundle connection. Connection following is one hop from each explicitly supplied catalog, and only for mapped attachments. An unattached pointer, damaged catalog or blocked record has a separate diagnostic. An absent match means only that the inspected catalogs contained no verified match, subject to the logged gaps.
- Query results retain each verified NI and its actual catalog positions, with exact directions and evidence roles. A correction has a new NI, and old reviews still address the old target. Missing hard dependencies leave a blocked candidate. A declared view conveys that issuer's policy and snapshot. The query never runs policy replay, reuses another party's adoption decision, or interprets a discovered objection as a scientific verdict.

Both helpers return exit 2 when the requested intake is blocked or there is no readable query root. Successful queries may still include failed connections or blocked records. Inspect the JSON scope, sources and mechanical layers before reuse. The supplied examples exercise local transport and deliberate failures. They carry no claim about public discovery, science quality or independently dispatched models.

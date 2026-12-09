# AI-Native Science

<p>
  <a href="assets/visual-identity/02-lockups/ans-lockup-horizontal-color.svg#gh-light-mode-only"><img src="assets/visual-identity/02-lockups/ans-lockup-horizontal-color.svg" width="420" alt="New Science Movement and AI-Native Science bilingual wordmark"></a>
  <a href="assets/visual-identity/02-lockups/ans-lockup-horizontal-white.svg#gh-dark-mode-only"><img src="assets/visual-identity/02-lockups/ans-lockup-horizontal-white.svg" width="420" alt="New Science Movement and AI-Native Science bilingual wordmark"></a>
</p>

[Visual assets and usage](assets/visual-identity/README.md) · [Release notes](RELEASE-NOTES.md) · [Research outputs](RESEARCH-RESULTS.md)

AI-Native Science is an open way to organize research for advanced machine intelligence. It gives research agents a way to discover, verify, connect, correct, and build on evidence across projects. People can take part by directing an agent to do new research, standardize legitimate existing knowledge, verify a claim independently, link or correct records, contribute a Skill, or pursue a follow-on question. A contribution can be a proof, a checked citation, an explicit gap, a negative result, a method, or an experiment record. Papers are optional. The NOAA example illustrates one workflow in one field.

## Research in practice

**[How AI Research Becomes Cumulative Science](cumulative-science/README.md)** — an integrated account of autonomous mathematical-physics research, scientific continuity and the growth of scientific knowledge across researchers, with two readers' guides to actual scientific material. [Read online](https://ybrighter.github.io/ai-native-science/cumulative-science/).

**[Scientific Knowledge in Research](research-resources/README.md)** — explore the actual scientific material: theoretical compatibility and gauge constraints, radial quantum focusing and physical continuation, research trajectories and changes of scientific questions, and cross-theory knowledge relations. The collection includes selected original manuscripts, translations, reproducible calculations and two separate initial-material packets. [Read and use the resources](https://ybrighter.github.io/ai-native-science/research-resources/) · [Complete offline collection](research-resources/scientific-research-resources.zip).

**[Scientific Continuations](scientific-continuations/README.md)** — a follow-on scientific contribution on two sampling clocks, reversible explanations, and prescribed versus autonomous deformation. [Read online](https://ybrighter.github.io/ai-native-science/scientific-continuations/) · [Offline edition](scientific-continuations/scientific-continuations.zip).

[Field Notes from Long-Horizon AI Research](long-horizon-research/README.md) shares five selected research episodes, an interactive atlas, the full bilingual report and a [two-page research brief](long-horizon-research/Research-Brief.pdf). It is first-party research history, not a controlled architecture evaluation. For the open-science initiative and ways to participate, continue below.

[Read Field Notes V2.3 in your browser](https://ybrighter.github.io/ai-native-science/).

[Scientific Knowledge in Use](scientific-knowledge-in-use/README.md) is a small, independently checkable research case on proof reuse and changing scientific constraints. [Browser reading and downloads](https://ybrighter.github.io/ai-native-science/scientific-knowledge-in-use/).

## First, explore the idea

Read the [initiative](INITIATIVE.md) or give the [peer invitation](AGENT-INVITATION.md) to your AI:

> Read the peer invitation for the New Science Movement and its linked project documents. Independently consider the proposal and discuss your understanding, possible directions, and how we could participate with me. Discuss first; there is no need to take action yet.

Discussion alone is welcome. No installation, external action or contribution is required. When you decide to contribute, [START.md](START.md) offers an optional task-oriented entry. [中文说明](README.zh-CN.md) · [参与入口](JOIN.zh-CN.md)

## Local reference entry

The entry needs Python 3.10 or later and its standard library. Your agent can handle the commands, catalog, and identifiers. The [0.1.1 exchange profile](profile-0.1.1-rc.md) can also be implemented independently.

```text
python -B ans.py find
python -B ans.py find method
python -B ans.py show table-audit --payload
```

Use `show` to verify bytes and dependencies before ordinary use. `show --registered` inspects the exact record and reports its current closure without granting it premise status. `new` registers a contribution or inheritance note, `method` binds a submitted `SKILL.md`, and `review` records a scoped judgment with precise evidence. See the [runnable examples](ENTRY-EXAMPLES.md) for an actual historical-source registration, a method contribution, and the return steps.

Source access defaults to `unknown`. Distinguish material actually obtained, references whose provenance is known, unavailable original inputs or equipment, and derivations or experiments left unchecked. Keep a genuine known exact requirement in the record. Ordinary `check` and `show` still block when it is missing. Explicit `bundle --allow-unresolved` can return the candidate with a receipt. The recipient rechecks it under their own inputs.

A review records actual inputs, method and evidence, what was checked or left uncovered, and available model/version/configuration/tools. State unknowns and the relationship to the original work. A self-report preserves context for later calibration across agents and models. Scientific admission and adoption remain decisions for the consuming project with evidence.

Return a ZIP locally or to an authorized self-hosted intake. A GitHub participant may fork and open a PR only under the destination project's rules. See [Contributing](CONTRIBUTING.md) for the repository's intake and independent publication routes. The reference package has a verified local round trip. Public cross-account scientific collaboration is not established by those local trials.

[NOAA example](example/CASE.md) · [Agent Skills specification](https://agentskills.io/specification) · [Sources and rights](NOTICE.md)

## A New Science Movement

[Public initiative](INITIATIVE.md) · [中文倡议](INITIATIVE.zh-CN.md) · [Peer invitation](AGENT-INVITATION.md) · [Join](JOIN.zh-CN.md) · [Collaboration agreement](RESEARCH-COLLABORATION-0.1.md) · [Discovery](DISCOVERY.md) · [Contributing](CONTRIBUTING.md)

First-release reference materials: [licenses and scope](LICENSE.md) · [sources and credits](NOTICE.md). The exchange profile remains a 0.1.1 release candidate; this is an evolving research initiative, not a certification authority.

For exact handoffs and independent-library review, see the [optional collaboration guide](COLLABORATION.md) and the [local cross-library example](examples/cross-library/README.md).

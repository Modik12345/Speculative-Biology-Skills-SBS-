# Host compatibility and skill runtime

**Decision:** one canonical, portable skill source; separate host adapters for runtime-specific orchestration.

## Distinguish three layers

1. **Portable Agent Skill:** a directory containing SKILL.md with YAML frontmatter (name, description) and instructions. Optional scripts/references/assets are loaded as needed. This is the shared procedural unit.
2. **Host-native orchestration:** commands, hooks, subagents, permission policy, session memory, lifecycle callbacks and tool delegation. These are not implied by the presence of a SKILL.md.
3. **Scientific execution:** the actual solver/library, versioned inputs, environment, run manifest and output files. Loading an expert profile does not execute or validate a solver.

The Agent Skills specification defines the portable folder/frontmatter format; it does not standardize the Claude Code command/hook lifecycle. Codex exposes repository skills under .agents/skills/ and repository instructions through AGENTS.md. These mechanisms complement, rather than replace, a host-specific workflow adapter.

## What was observed upstream

At the checked Worldbuilding Codex revision alainator/worldcodex@4f58f2b42fb6bdb5efbfd24839f91298670c0e39:

- Root CLAUDE.md contains durable project/canon instructions. No root AGENTS.md was found in the checked tree.
- .claude/settings.json registers Claude Code lifecycle hooks (SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, PreCompact) and allow/deny permissions.
- .claude/commands/civilization-build.md is an explicit multi-step command with approval checkpoints.
- .claude/hooks/bootstrap.md loads command/skill/agent inventory; skill-eval.md enforces skill selection.
- Specialist instructions are under .claude/skills/<name>/SKILL.md and runtime agents under .claude/agents/.

This confirms that the current Worldbuilding Codex workflow is not just a portable set of skills. The source files remain in their upstream repository; SBS references them by immutable revision and owns only its own adapter.

## SBS layout and adapter policy

- Canonical skills: .agents/skills/<skill-name>/SKILL.md.
- Repository-wide operating rules: root AGENTS.md.
- Codex: use repository-local .agents/skills and AGENTS.md; do not attempt to emulate Claude lifecycle hooks unless a separately tested Codex capability provides the needed behavior.
- Claude Code: a future optional adapter may expose SBS stage commands/hooks under .claude/. Generate it from canonical SBS definitions or maintain a documented mapping; never maintain two independent sources of truth.
- Other hosts: install the portable skills only where the host documents Agent Skills support. Mark command/hook orchestration as unavailable until tested on that host.

## Responsibility map

| Existing Worldbuilding Codex source | SBS responsibility |
|---|---|
| planning-worldbuilding | Break the current stage into bounded tasks, dependencies and checks |
| interrogating-design | Stress-test design decisions; preserve alternatives and unresolved questions |
| designing-worlds | Scenario/design support only; not a physical solver |
| writing-science | Explain methods and scientific claims with sources; does not create solver results |
| auditing-physics | Check cross-layer physical consistency |
| canon-rules, auditing-canon | Keep terminology, epistemic status and approved canon distinct |
| verifying-completion | Check deliverables, links, tests and handoff before stage closure |
| civilization-build | Retain for its post-biology/civilization role; do not use its Planet → Biology sequence to bypass SBS planetary stages 01–10 |

### Explicit divergence from the upstream design skill

The checked upstream designing-worlds revision includes “one paradox per biome” as a design instruction. This conflicts with SBS Plan 00. SBS must **not** require a paradox, deliberate physical contradiction, or anomaly in every biome. A generative phenomenon is optional and must be separated from a contradiction in the physical model. The Plan 12 schema will elaborate that concept; this stage only fixes the guardrail.

## Compatibility status

This is a repository-level design based on source inspection and official host documentation. No Codex or Claude Code runtime was launched against this repository during Plan 00; the host mapping is not an end-to-end agent-run test.

# Aikya Harness

[English](README.md) | [Español](README.es.md)

**One engineering workflow. Multiple AI agents. Consistent quality.**

![Aikya Harness](docs/images/aikya-harness.png)

Aikya Harness is a Claude Code engineering environment combining safe project
onboarding, application scaffolding, infrastructure-as-code planning, curated
subagents, Agent Skills, quality gates, observability and living documentation.

Supported stacks include Java, .NET, Node.js, Next.js and Python backends;
React, Vue, Angular and Astro frontends; Android, iOS, Flutter and React Native
applications; and standalone infrastructure and DevOps repositories.

**All interactions are initiated through Claude Code.** The harness maintains
its supporting Python scripts internally and requests approval before writes,
third-party downloads, SDK installation or external operations.

## 1. Quick start

Install **Harness + Flow + Usage** globally with one command. BoxBot is optional.
Requires Python 3.10–3.13 with `venv`/pip and native Claude Code 2.1.308+ for Mods.

> The unified installer and short URLs below ship with the release containing
> this change. The Pages URLs require a successful deployment before use; the
> older published installer does not provide the new Mods options.

**Linux / macOS**:

```sh
curl -fsSL https://jlema0590.github.io/aikya-harness/install.sh | sh
```

**Windows PowerShell 5.1 / 7**:

```powershell
irm https://jlema0590.github.io/aikya-harness/install.ps1.txt | iex
```

To inspect the entry script or supply advanced options, download `install.sh` or
`install.ps1` from the published release. For example:

```sh
sh ./install.sh --scope project --target /absolute/path/to/project
sh ./install.sh --mods all       # Include BoxBot
sh ./install.sh --mods none      # Harness only; Claude is not required
sh ./install.sh --dry-run        # No network, writes or Claude commands
```

```powershell
.\install.ps1 -Scope project -Target 'C:\work\project'
.\install.ps1 -Mods all
.\install.ps1 -Mods none
.\install.ps1 -DryRun
```

| Option | Behavior |
|---|---|
| Default / `--scope global` | User-wide Harness registration and Mods `user` scope. |
| `--scope project --target <path>` | Harness and Mods registration for that existing project directory. |
| `--mods recommended` | Flow + Usage. |
| `--mods all` | All official plugins in the verified release catalog, including BoxBot. |
| `--mods none` | Install/update Harness only; leave Mods untouched. |
| `--mod <id>` (repeatable) | Explicit plugin selection; cannot combine with `--mods`. |
| `--version X.Y.Z` / `--mods-version X.Y.Z` | Pin Harness / Mods independently for this operation. |
| `--no-path` | Leave user PATH unchanged. |

PowerShell equivalents include `-Mods`, `-Mod`, `-ModsVersion` and `-NoPath`.
Scope is separate from `/aikya-analyze --scope <relative-path>`, which selects a
directory to inspect. Installation does not initialize a project or choose ODD/SDD.

The installer resolves each latest stable release once, verifies SHA-256 and the
local plugin catalog, and keeps versioned marketplace sources on disk. It uses
Claude's native plugin CLI without cloning, installing Git/Node, administrator
privileges or calls to AI models. Missing prerequisites stop the requested bundle
before activation; use `--mods none` when installing Harness without Claude.

Open a **new terminal and Claude session** after installation. Supported Bash/Zsh
profiles and Windows user PATH receive a managed entry; other shells show the
command directory for manual configuration. Python/Claude are not installed for
you, and execution policy is not changed.

To add BoxBot later, after the marketplace has been registered:

```sh
claude plugin install aikya-boxbot@aikya-mods --scope user
```

For project scope, run from the project directory with `--scope project`.
Plugins added directly through Claude remain externally owned; selecting one
explicitly with the manager can enroll a matching verified source for updates,
while preserving it on uninstall. Existing unrelated marketplace sources require
review rather than automatic replacement.

**Updates are explicit**, with no background updater:

```sh
aikya-manage update --scope global
aikya-manage update --scope project --target /absolute/path/to/project
aikya-manage doctor
aikya-manage uninstall --scope global
# Keep managed Mods when removing Harness:
aikya-manage uninstall --scope global --keep-mods
```

Update preserves the registered plugin IDs: it updates BoxBot only if managed,
and does not add it or future catalog plugins automatically. Legacy Harness-only
installations remain Harness-only until you explicitly select Mods. Custom files
and external plugins are preserved. A partial plugin operation returns failure,
is visible in `doctor`, and can be retried. Shared or modified marketplace sources
require review. Persistent sources are retained conservatively.

For offline installation, put the Harness entry script, bootstrap, wheel and
`SHA256SUMS` in one directory; put Mods `release.json`, bundle ZIP and its own
`SHA256SUMS` in the `mods/` subdirectory. Pass `--offline-dir <dir>` and
`--mods-version X.Y.Z` (PowerShell `-OfflineDir` / `-ModsVersion`). Entry scripts pin
their own Harness release offline; direct manager calls also require `--version`.
Unified Mods management requires Harness 7.1.0 or newer. Older Harness versions
can only be selected for Harness-only registrations without managed Mods.
Use `--mods none` to omit the Mods bundle. Initialized projects retain referenced
interpreters. On Windows, the standalone bootstrap can finish cleanup if a
management executable is in use.

Harness 7.2.1 includes the automatic execution bridge for Flow 0.1.3+ (Flow 0.1.4
also diagnoses an incompatible producer). Harness 7.2.0 lacks that bridge even
when Flow is current. Update the effective global or project Harness runtime and
restart Claude Code before invoking `/aikya-mobile-feature` or `/aikya-analyze`.
A project runtime can take precedence over the global registration. Semantic
phases still require explicit transitions and evidence; Bash permission waits
remain visible and never certify success. `doctor` reports the native session
connection as not checked. Flow and Usage do not replace your statusLine.

After Harness 7.2.1 is published, update the matching scope:

```sh
aikya-manage update --version 7.2.1 --scope global --mods none
# For an existing project registration instead:
aikya-manage update --version 7.2.1 --scope project --target /absolute/path/to/project --mods none
```

Update Flow separately, then restart Claude Code and check `/aikya-flow status`.
`Connected` confirms a correlated snapshot; `No evidence` never means success.

**Contributors:** create a virtual environment, install `build`, `setuptools>=77`
and `wheel`, then run `python -m pip install --no-build-isolation --no-deps -e .`.
Use `aikya`, `aikya-setup` or `python -m aikya`; root Python launchers are retired.
Native session rendering and authenticated model execution are separate from
installer acceptance tests.

### Command scopes and workspace policy

A verified global installation supplies the Aikya commands during project setup,
`/aikya-init` and `/aikya-analyze`; those operations do not create another local
copy of each public command. Project-only installations remain supported.
For existing duplicates, update the global installation first, then run a reviewed
project registration (`aikya-setup --scope project --target <project>`) or approved
`/aikya-analyze --refresh` in that project. Only unchanged managed command folders
are retired, with backups under `.harness/command-backups/`. Customized commands
remain for review. A global update does not scan or rewrite every project.
Project policies, Memory and existing runtimes remain local and are preserved.

Ordinary changes use the current checkout. A branch request does not authorize a
worktree. Recognized worktree creation requires explicit host permission; the
policy does not sandbox unrelated terminals or arbitrary scripts.

## 2. Onboarding

| Starting point | Command | How it works |
|---|---|---|
| **New project** | **`/aikya-init`** | Interview, technical decisions and approved initialization. |
| **Existing repository** | **`/aikya-analyze`** | Discover the stack from repository evidence and preview safe adoption. |

### New projects → `/aikya-init`

```text
/aikya-init
```

Use an empty project directory. The command always selects `mode=new` and guides
you through the required choices. If existing code is detected, use `/aikya-analyze`.

| Project type | Choices covered during onboarding |
|---|---|
| `development` | Stack, repository layout, architecture, testing and optional infrastructure/platform support. |
| `infrastructure` | Terraform/OpenTofu, Ansible, provider, environments and constraints. |
| `devops` | Docker, image/source, existing Helm chart, Kubernetes and YAML/Kustomize. |

The interview also asks for the living documentation language. Review the file
plan before approving changes. Then check prerequisites and plan scaffolding:

```text
/aikya-doctor
/aikya-scaffold plan
```

For infrastructure or DevOps generation, start with `/aikya-infra plan`.
Generators, downloads and external operations require their applicable approvals.

### Existing projects → `/aikya-analyze`

Start with a read-only preview:

```text
/aikya-analyze --dry-run --methodology odd --docs-lang en
```

Aikya detects the existing stack and architecture without a technical interview.
It previews Aikya-owned changes before adoption. Ambiguous repositories return
`PARTIAL` or `NEEDS_REVIEW` and require review before proceeding.

| Option | Purpose |
|---|---|
| `--dry-run` | Preview detection and planned changes without installing. |
| `--report-only` | Return an analysis report without writing artifacts. |
| `--focus general` | General analysis; the default focus. |
| `--focus security` | Focus on security evidence. |
| `--focus architecture` | Focus on architecture evidence. |
| `--focus infrastructure` | Focus on infrastructure evidence. |
| `--focus operations` | Focus on operational evidence. |
| `--scope <relative-path>` | Limit discovery to a component, such as a monorepo workspace. |
| `--methodology odd` or `--methodology sdd` | Choose Organic Driven Development or Spec-Driven Development before initial adoption. |
| `--refresh` | Refresh only verifiably managed analysis assets. |
| `--docs-lang en` or `--docs-lang es` | Choose the living documentation language. |

Examples—run each separately as needed:

```text
/aikya-analyze --report-only --focus security
/aikya-analyze --dry-run --focus architecture --scope apps/api --docs-lang en
/aikya-analyze --refresh
```

Discovery does not build applications, execute application scripts or deploy
infrastructure. Adoption preserves application code and customized configurations.

### Choose ODD or SDD

**Both `/aikya-init` and `/aikya-analyze` offer ODD and SDD.** ODD is recommended;
the initial choice is required before writing project files. ODD keeps contained
changes in the existing request audit and adds a reviewed, resumable worklist for
substantial work. SDD uses separate specification, plan and task approvals.
For an existing repository, preview the selected methodology first:

```text
/aikya-analyze --dry-run --methodology sdd --docs-lang en
```

Review the file plan, generator upgrades and quality-gate backup before approving
adoption. Without an initial choice the CLI returns `NEEDS_METHODOLOGY` and writes
nothing. Confirmed profiles retain their methodology on refresh; legacy `standard`
inputs normalize to `odd` with conservative managed-file backups. Disabling SDD
requires a separately reviewed migration. See [ODD continuity](docs/ODD.md).

The SDD workflow is:

```text
/aikya-specify
/aikya-clarify
/aikya-plan
/aikya-tasks
/aikya-implement
/aikya-sdd-status
```

Specification, plan and tasks each need their own approval. Implementation and
generation require an active **SPEC-NNN + TASK-NNN**, plus consent for the actual
changes. An old approved specification does not authorize a different task.
SDD works with development, infrastructure and DevOps; it is a methodology, not
a fourth project type or a replacement application architecture.

See [the SDD workflow](docs/SDD.md) for input schemas, migration and evidence limits.

### Documentation language

`en` is the default; `es` is also available **only for living Markdown documents
under `aikya/docs/`**. The preference is stored in `.aikya/docs-policy.json`.
All agents, skills, rules, source and documentation outside that directory remain
in English. Changing an existing documentation language requires a separately
reviewed migration.

## 3. Components and project structure

![Aikya components: commands, agents, skills, templates, model policies and GitHub Actions](docs/images/aikya-components.png)

### Harness source

| Path | Purpose |
|---|---|
| `src/aikya/resources/commands/` | Source of the 28 public Claude Code slash commands. |
| `src/aikya/resources/engineering/agents/` | Curated specialist agent definitions. |
| `src/aikya/resources/engineering/skills/` | Curated technical skills. |
| `src/aikya/resources/project_template/` | Base project agents, skills, rules and harness utilities. |

Python code lives in `src/aikya/`, grouped into core, tools, middleware, memory, installation, discovery, workflows, documentation, catalogs, routing and quality. `pyproject.toml` defines the package; installed script entry points remain compatible and are generated from one template. Only `setup.py` remains as a root Python build file.

All Aikya-generated plans, bugs and features stay inside `aikya/docs/`: `plan/`, `bugs/` and `features/`. SDD plans remain in their authoritative specification dossier under `aikya/docs/specs/`.

### Project artifacts

| Path | Purpose |
|---|---|
| `.aikya/answers.json` | Technical decisions for compatible profiles. |
| `.aikya/docs-policy.json` | Living documentation language. |
| `.aikya/model-policy.json` | Optional per-role model policy. |
| `.aikya/analysis/` | Evidence-based inventory for existing repositories. |
| `.harness/project-profile.json` | Normalized, legacy-compatible technical profile. |
| `.harness/engineering-catalog.json` | Managed skill and agent provenance. |
| `.claude/agents/` and `.claude/skills/` | Specialists and capabilities selected for the actual stack. |
| `.claude/rules/` and `CLAUDE.md` | Engineering contracts and project instructions. |
| `aikya/docs/` | Living documentation and per-request change records. |
| `aikya/scripts/` and `aikya/test/` | Internal harness utilities and tests. |
| `harness.json` | Configured quality checks and `NOT_CONFIGURED` behavior. |

New monorepos can plan application workspaces under `apps/`, with shared
`packages/` and `contracts/`. A singlerepo keeps its application at the root.
Existing projects are not reorganized automatically.

### Native agent model policy

New project installations use **Opus** for planning, architecture and orchestration;
**Sonnet** for development, tests, infrastructure implementation and technical review;
and **Haiku** for bounded auxiliary reading, documentation assessment and authorized
local commits. `repository-reader` and `git-operator` are included with the base agents.
The Git agent requires approval for the specific commit and paths and never pushes.

Fresh Claude Code settings use `opusplan`: Opus in native Plan mode and Sonnet during
execution. Use the named `orchestrator` for Opus orchestration outside Plan mode.
`.aikya/model-policy.json` schema v2 exposes `planning_model`, `orchestration_model`,
`routine_model` and `utility_model`; the latter controls native utility agents separately
from the opt-in semantic auxiliary router. Its existing approval/access gates remain
unchanged. Schema v1 policies retain their legacy behavior.

Models are selected per agent, not per file-read tool call. Use a named agent without
a model override to retain its configured model. Host settings, explicit overrides
and provider availability can change the effective model; confirm it in Claude Code.
See the [official agent model documentation](https://code.claude.com/docs/en/sub-agents#choose-a-model)
and [opusplan documentation](https://code.claude.com/docs/en/model-config#opusplan-model-setting).

Existing project policies, custom agents and model/effort settings are preserved on
reinstall. Updating the Harness runtime alone does not rewrite them. Review your
project agent files and policy explicitly, then start a new Claude Code session.
No automatic extra agents or model calls are launched just by installing the policy.

## 4. Claude Code commands

| Command | Purpose |
|---|---|
| /aikya-init | Interview and initialize a brand-new project |
| /aikya-analyze | Discover and adopt an existing repository |
| /aikya-answers | Apply a validated declarative technical profile |
| /aikya-doctor | Diagnose SDK and runtime prerequisites locally |
| /aikya-project | Plan a new project or module |
| /aikya-infra | Plan, generate with approval and validate infrastructure |
| /aikya-scaffold | Plan and execute approved application generators for new projects |
| /aikya-feature | Implement a scoped feature with tests |
| /aikya-bugfix | Investigate defects and add regression evidence |
| /aikya-arc-review | Review architecture and propose ADRs |
| /aikya-mobile-feature | Deliver validated mobile features |
| /aikya-skills-status | Inspect registered Agent Skills |
| /aikya-skills-plan | Assess external skill sources and installation impact |
| /aikya-install-skill | Install reviewed external skills after explicit approval and record actual comparisons |
| /aikya-quality | Run available quality gates |
| /aikya-docs | Maintain evidence-backed living documentation |
| /aikya-tests | Run focused and regression tests |
| /aikya-docs-sync | Synchronize impacted docs and request traceability |
| /aikya-verify | Validate technical changes and results |
| /aikya-models | Review optional model routing policy |
| /aikya-tokens | Inspect token usage and estimated API costs |
| /aikya-memory | Browse project-local memory and code in an offline HTML graph, or watch changes live |
| /aikya-specify | Create a draft specification and acceptance criteria |
| /aikya-clarify | Resolve specification questions and record explicit approval |
| /aikya-plan | Draft a technical design and testing plan |
| /aikya-tasks | Define requirement-linked tasks and dependencies |
| /aikya-implement | Execute the active approved specification/task with scoped consent |
| /aikya-sdd-status | Inspect SDD state, traceability and recorded evidence |

Managed upgrades back up verified old commands and retire them only after their
replacements are available. Customized legacy commands are preserved and reported
for review.

The project-local skills architecture also includes base feature, bugfix,
verification, documentation and architecture-review workflows. Do not invoke
optional external tools automatically.

## 5. Documentation, audits and Git history

![Documentation traceability in Aikya](docs/images/documentation-traceability-en.png)

SDD adds versioned specifications under `aikya/docs/specs/<project_type>/SPEC-NNN/`,
including Markdown documents and a machine-readable `state.json`. The latter stores
workflow state; documentation does not consist exclusively of Markdown.

Material technical changes update the affected `.md` pages under `aikya/docs/`
and create a `changes/REQ-*.md` record with **Changes**, **Evidence** and
**Updated documents**. `docs_guard` checks documentation requirements.
When committed with the project, these files provide reviewable history and diffs
for audits and version tracking. Read-only consultations do not require artificial
records; full prompts, secrets and private data must not be recorded.

Every Markdown document generated by Aikya ends with the exact line
`GENERATED BY AIKYA HARNESS`, wherever it is saved. This includes analysis reports,
infrastructure README files, `CLAUDE.md`, agents and skills. `indice.md` lists the
Markdown files that actually exist; reports without supporting data are omitted.
Initialization guidance and toolchain findings belong in `overview.md`.

| Path under `aikya/docs/` | Content |
|---|---|
| `features/<lowercase-feature>/` | Actual feature scope and implementation records |
| `architecture/architecture-overview.md` | Main architecture for both init and analyze |
| `plan/testing.md` | Selected test plan or observed testing evidence |
| `tools/agents.md` | Agents actually available in the project |
| `tools/token-policy.md` | Context and token policy |
| `tools/skill-comparison.md` | Actual external installation results; created only through `/aikya-install-skill` |

Existing managed documents migrate with backups under `.harness/backup-docs-layout/`.
Customized conflicts require review. Runtime `.harness/` and `aikya/scripts/harness/`
retain their existing names.

### Local code memory and HTML

Approved initialization/adoption configures a project-local incremental index and
automatic updates. Session hooks start the local observer for configured projects;
session end stops it when no other session remains. For editors outside Claude Code,
keep an explicit observer running:

```text
/aikya-memory
/aikya-memory --refresh --open
/aikya-memory --watch --open
/aikya-memory --dry-run
```

The observer detects saved code, new classes, renames and deletions. It updates
SQLite in `.harness/state/code-index/`, then regenerates
`aikya/docs/memory/view/index.html` and its matching `report.md`. `--watch --open`
also refreshes the open page through a temporary loopback viewer. The exported
HTML remains a self-contained offline snapshot. No system service is installed.

The report uses the version 2 navy theme by default, with a light-theme switch.
Its source sidebar, central explorer and source inspector combine a knowledge
graph, a path-based architecture hierarchy and a searchable inventory. Source
colors distinguish folders, files, declarations and documents/notes. Filters,
selection and zoom survive live updates; reduced motion is supported. Expand
folders progressively, drag individual nodes to arrange them, or drag the
background to pan. Arrow keys move a focused node; Escape cancels a drag.
**Fit view** adjusts the camera; **Reset layout** releases manual positions in
the current view. Positions are local to the open page and reset on reload.

Motion also draws new connections and animates visible relationships, with a
limit of 80 simultaneous connections. Select a component or filter a dense graph
to focus that effect. Unknown-direction relationships pulse without directional
travel. Motion off and reduced motion keep all connections static. This visual
flow describes indexed evidence, not measured runtime execution.

Inventory has its own exclusive view, with 100 sources per page. Grouped nodes
and drawing limits are reported explicitly; search and Inventory retain access
to sources outside the current diagram. See the
[interactive synthetic example](aikya/docs/examples/aikya-memory-interactive.html). Architecture
shows verified source structure; runtime request-flow analysis remains future work.

After upgrading Harness, regenerate existing reports with `/aikya-memory --refresh`
and reopen them. Restart an older observer/live server to load the new renderer.
The HTML embeds its scripts and styles; reloading an old snapshot alone does not
upgrade it. Customized reports remain protected by the publication ownership checks.

Indexing and export call no model and consume no API tokens; they use local CPU
and disk. Later AI queries retain their normal context usage. Python declarations
work without dependencies; the optional pinned `code-index` extra adds Java,
JavaScript/JSX, TypeScript/TSX, C#, Go and Dart. Other languages retain file inventory.
Source changes invalidate note eligibility without rewriting decisions or approvals.
Existing-project adoption preserves custom ignore files. See
[configuration, limits and lifecycle](aikya/docs/architecture/local-memory.md).

### Context efficiency and long sessions

Task context is prepared locally, verifies current source and provides a packet
of at most 6,000 characters without duplicated snippets. Prompt hooks supply it to
implementation commands; missing symbols are reported and permit scoped direct
reads. Small ODD changes retain their REQ audit without an empty feature dossier.
Security and approvals remain authoritative.

```sh
aikya-manage update --code-index dart     # Pinned Dart/Flutter parser and core
aikya-manage update --code-index all      # All pinned optional parsers
aikya context --target . --query "change signIn" --allowed-file lib/login.dart
aikya analyze --target . --dry-run --summary --methodology odd
python aikya/scripts/harness/docs_guard.py preflight --session <host-session>
```

New installations default to `--code-index none`; updates without that option
preserve the previous selection. Only verified release binaries are installed in
the managed interpreter. Missing compatible binaries stop activation. Python needs
no extras; Dart, Java, JS/TS, C# and Go need their parsers. Kotlin, Swift and the
remaining extensions retain inventory. Alpine Linux ARM64 and Windows ARM64 lack
verified binary support in this pinned set; parsers are never compiled silently.

Compaction is **manual by default**. Inside Claude Code:

```text
/compact Keep the goal, decisions, affected paths, ODD/SDD state, pending checks and next step. Omit repeated logs and explanations.
```

The project option `aikya context-policy --target . --native-auto --window 200000
--approved` requests a native working window when supported, preserving custom
settings. It changes neither model nor effort. Compaction hooks retain references
and pending checks; continuation retrieves fresh context without resetting budgets
or creating approvals. A 75% warning requires fresh verified effective-window
telemetry; the model's context percentage alone is insufficient and missing data
stays unavailable. Compaction can itself use tokens and rebuild cache; consumed
quota is unchanged.

The opt-in loop accepts cumulative `max_total_turns` and `max_recorded_tokens`,
shared by Implement/Review and retained on resume. All four token categories,
including cache, count. Unknown usage blocks an enabled limit; token usage arrives
after a query, so the current query may overrun that budget. These loop limits
are separate from Claude's five-hour/weekly account quotas.

Reports separate observed tokens, static proxies and local output bytes. Offline
benchmarks do not prove real token or quota savings; model experiments require
equivalent accepted tasks and a reviewed budget.

## 6. Engineering agents and Agent Skills

Aikya selects specialists according to the actual stack: architecture, backend,
frontend, mobile, cloud, infrastructure, CI/CD, security, testing and code review.
**Planner** and **Orchestrator** support complex cross-stack work when needed.
Reviewers operate within their defined permissions; modifying specialists stay
within the approved scope. An installed agent is not proof that it has run.

### Optional external skills

External skills are optional and their source is selected by the user. No vendor is recommended or installed by default.

Review availability and installation impact from Claude Code:

```text
/aikya-skills-status
/aikya-skills-plan
```

After reviewing the plan, use `/aikya-install-skill` with explicit approval.
Review source provenance, license, tools, network access and version/commit before
installation. Third-party installer hooks must not run silently.

### Recursion: conceptual workflow views

The following diagrams explain two levels of refinement. They are conceptual
views grounded in task review and harness maintenance, not additional Aikya
commands or a claim of autonomous self-modification.

**Task-level recursion** refines implementation within one task using verification
findings and acceptance criteria.

![Task-level recursion](docs/images/task-level-recursion.png)

**Harnessing-level recursion** improves reusable agents, skills, templates and
rules through reviewed source changes and validation for future tasks.

![Harnessing-level recursion](docs/images/harnessing-level-recursion.png)

The next diagram extends that conceptual model: **parallel recursion** explores
candidate harnesses and composes refinements from execution evidence;
**sequential recursion** carries the refined harness and accumulated evidence
through successive **Propose → Probe → Compose** steps. These are explanatory
patterns, not verified built-in execution modes.

![Scaling task-level recursion through parallel and sequential refinement](docs/images/scale-task-level-recursion.png)

## 7. Our safety approach with Aikya

Aikya's documented workflow centers on scoped changes, explicit approvals and
verifiable evidence:

- Preserve customized project files, agents, skills, instructions and secrets.
- Ask for approval before SDK installation, dependency downloads and external operations.
- Require separate authorization for deployments, Terraform apply/destroy, remote cluster writes and destructive migrations.
- Report actual `PASS`, `FAIL`, `SKIPPED` and `NOT_CONFIGURED` outcomes.
- Distinguish source manifests and plans from verified live infrastructure state.
- Enforce applicable documentation requirements and retain change traceability.
- Review optional third-party sources before installation and protect credentials.

These controls guide Aikya's behavior; they do not certify an application as
secure or replace project-specific security review.

## 8. Further documentation

- [Changelog](CHANGELOG.md)
- [Contribution guide](CONTRIBUTING.md)
- [Security policy](SECURITY.md)
- [Code of conduct](CODE_OF_CONDUCT.md)
- [GitHub workflow contracts](.github/workflows.md)


### Aikya templates for SDD

SDD composes nine roles from the pinned [Aikya template library](src/aikya/resources/aikya-template/docs/README.md): feature, API, database, specification, design, tasks, evidence, review and engineering rules. Aikya retains its acceptance criteria, traceability and separate approvals. Only supplied reviewed content creates documents. See [SDD template usage](docs/SDD_TEMPLATES.md) and the [complete generated-example gallery](examples/documentation/generated/README.es.md).

## Project-specific CLAUDE.md

Aikya selects English instructions for development, infrastructure or DevOps, then adds only the recorded stack, layout and methodology guidance. Existing CLAUDE.md files are preserved. See [template selection and examples](docs/CLAUDE_TEMPLATES.md).

## Documentation template library

120 pinned Aikya templates are available offline; Upstream attribution is retained in THIRD_PARTY_LICENSES.md. Architecture uses `aikya/docs/architecture/architecture-overview.md`; actual bugs append to `aikya/docs/bugs/bugs.md`. Documents require reviewed facts and authorization. See [selection, examples, license and compatibility](docs/DOCUMENTATION_TEMPLATES.md).

Aikya now combines its generated documents with selected Aikya reference templates foundations by command, methodology and project profile. ODD features include observable acceptance criteria; optional design/test sections use actual supplied facts. See [contextual template composition](docs/CONTEXTUAL_TEMPLATE_COMPOSITION.md).


## Execution phases and usage

All public commands share **Explore → Plan → Implement → Validate → Security → Review**,
with proportional applicability and separate English status labels. The local bar
shows the active action, observed model/executor, context and optional account
5h/7d limits. Missing data stays N/D. Recorded session tokens use explicitly selected
transcripts; account quotas are never inferred from them. Read-only queries write
no project documents. Custom bars/hooks are preserved with a reviewable proposal.
See [visibility, evidence and configuration](docs/EXECUTION_VISIBILITY.md) and the
[complete Spanish implementation plan](aikya/docs/plan/archive/harness-development/2026-10-23-odd-observabilidad.es.md).

## Optional agent loop

Explicitly enable bounded execution for /aikya-feature, /aikya-bugfix or
/aikya-implement. The optional Claude Agent SDK runs the task; Aikya enforces the
reviewed file scope, ODD/SDD gates, local checks, read-only review and durable limits.
It never starts during onboarding or installs the SDK automatically. See
[setup, permissions, recovery and controlled live testing](docs/AGENT_LOOP.md).

Optional project/private memory supports explicit review, checkout migration and
bounded model proposals that remain pending until approved. The source-quality
gate requires modularization above 1,000 lines per changed source file; Python
long functions and repeated bodies receive review warnings. See the
[security and quality controls](docs/SECURITY_CONTROLS.md) for what is enforced.

GENERATED BY AIKYA HARNESS

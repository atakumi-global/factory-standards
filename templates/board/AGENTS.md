# AGENTS.md — {{PROJECT NAME}}

> Master contract for this repository. One source of truth for what this project
> is, how it is worked, and what is never allowed. If anything here conflicts with
> an instruction in chat, this file wins — except the factory standard, which wins
> over this file.
>
> **Universal rules:** the factory standard is installed with the agent runtime and
> loaded into every session (on the agent server:
> `/opt/factory/standards/agents/AGENTS.board.md`). It is not copied into this
> repository. The sections below add project specifics and never contradict it.

## What this is

{{One paragraph: the product, who it is for, and the problem it solves.}}

- **Repo:** {{remote URL or "local only"}}
- **Board:** GitHub issues in this repository; the owner decides in the cards app
- **Owner / approver:** {{name / email}}
- **Agent account:** {{agent member email}}
- **Data policy:** `{{zdr | standard}}` — see `factory-config`
- **Knowledge base:** {{https://github.com/ORG/kb-COMPANY-PROJECT}}

## Stack

| Area | Tech |
| --- | --- |
| Language | {{…}} |
| Framework | {{…}} |
| Database | {{…}} |
| Testing | {{…}} |
| Package manager | {{…}} |
| Deploy | {{…}} |

## Layout

```
{{src/…}}      source
docs/          durable docs (architecture, deployment, runbook, security)
design-system/ DESIGN.md and brand assets
prototypes/    static HTML prototypes, one folder per issue and version
project/       discovery inputs: briefs, plans, intake
```

## The board — this project

The board rules (states, the owner's swipes, milestones, `board`) are in the factory
standard, loaded with the agent runtime. Project specifics:

- **Issues:** {{remote URL or "local only"}}/issues. The label `factory: <state>` is the
  state; read and change it only with `board`.
- **Identifier:** `{{IDENTIFIER}}`, used in branch names (`feat/{{IDENTIFIER}}-<N>-<k>-<slug>`).
- **Hand-over:** the owner hands work over per GitHub milestone; an issue without a
  milestone is not picked up.
- **Labels in use:** {{feature, bug, chore, spike, ...}}

## Design

- All UI is designed before it is built. A **design outcome** (new or changed UI,
  layout, styling, user-visible copy, interaction, email/PDF template) stops for
  design approval.
- Designs are versioned records: `prototypes/<issue>/v1`, `v2`, …
  Never overwrite a previous version.
- `design-system/DESIGN.md` is the binding visual contract, with the verifier
  command that checks it. Run the verifier before calling UI work done.

## Conventions

- {{Package manager and why; import paths; where server/client code lives.}}
- Logging via {{logger}}; never `console.log` in application code.
- Comments only where they earn their place; code should be self-documenting.
- Commit style: Conventional Commits — `feat:`, `fix:`, `docs:`, `chore:`,
  `refactor:`, `test:`, `perf:`, `ci:`. One focused commit per task, referencing
  the issue.

## Done-gates

Run these before claiming anything is done, and paste the result as evidence:

```bash
{{install}}
{{lint}}
{{typecheck}}
{{test}}
{{build}}
{{verify:brand / design verifier, if UI}}
```

## Commands

```bash
{{dev}}       start local stack
{{build}}     production build
{{test}}      tests
```

**Local stack rule:** all start/stop/restart goes through {{script, e.g.
stack.ps1}} on the owner's laptop and `./stack.sh` in a server sandbox. Never
hand-spawn dev servers.

## Branch flow and exceptions

- Branch flow: `feat/{{IDENTIFIER}}-<N>-<k>-<slug>` → `dev` → `stage` → `{{main | prod}}`.
- Deploy triggers: {{what deploys what, e.g. "Coolify deploys stage from `stage`"}}.
- Exceptions to `WORKFLOW.md`: {{none | protected dev / auto-deploying branch / ...}}.

## Hard-won invariants — do not break

1. {{Invariant 1 — the thing that cost real pain when broken.}}
2. {{Invariant 2.}}

## Security

- **Never commit secrets.** No keys in code, config, comments, or this file.
  Environment variables only; `.env*` and `opencode.json` are gitignored.
- Validate and allowlist input before it reaches a database or a prompt.
- Check authentication and authorisation at the API boundary, not only in the UI.

## Known issues

1. {{Issue, with enough context that the next person does not rediscover it.}}

## Handover

`HANDOVER.md` carries durable context: battle scars, verified facts and known gaps.
Live state of work is on the board only; never record board state in `HANDOVER.md`.

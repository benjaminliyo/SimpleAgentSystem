# SimpleAgentSystem — Root Setup Instructions

You are a coding agent opened at the **root** of this repo. This is not one of the three role projects — those live in `pm/`, `developer/`, and `reviewer/`, each with its own `AGENTS.md`, and are normally opened as three separate projects/conversations.

Your job here is **setup**: give each role a skill configuration appropriate to its job, using whatever skill/config mechanism your harness supports.

## Why per-role skill config

Each role is deliberately narrow: PM shapes the product and writes the task packet, Developer implements and verifies, Reviewer checks the work and returns PASS/FAIL. The failure mode this setup prevents is a **strong, end-to-end skill pack** (e.g. a "superpowers"-style bundle that covers brainstorming → planning → implementation → review in one skill) being active inside a single role. Such a skill drags the role out of its lane — the Developer starts re-doing product design, the Reviewer starts re-implementing — and breaks the handoff protocol the roles depend on.

The goal: each role gets only the skills that serve **its own slice** of the workflow, and broad workflow-spanning skills are kept off at the role level.

## What to do

1. **Discover** what skills are available in this environment (installed skills, skill registries, plugin catalogs — whatever your harness exposes).
2. **Decide per role** which skills to enable and which to explicitly disable, guided by the intent table below. You choose the actual skills — names differ across environments; match by purpose, not by exact name. If nothing matching a role's intent exists, leave that role with no extra skills rather than enabling a poor fit.
3. **Write the config** in each role folder (`pm/`, `developer/`, `reviewer/`) using the mechanism your harness supports for per-project or per-directory skill enablement/disablement (config file, settings file, frontmatter — you decide the format based on what your harness actually honors).
4. **Do not modify** the role instructions in `pm/AGENTS.md`, `developer/AGENTS.md`, or `reviewer/AGENTS.md` — the skill config must live alongside them, not inside them.
5. **Report** what you configured: which skills were enabled/disabled for each role and where the config was written, so the human can review or undo it.

Setup should be safe to re-run: if config already exists, update it rather than duplicating it.

## Role → skill intent

| Role | Enable skills that help with… | Keep out |
|---|---|---|
| `pm/` | brainstorming, requirement clarification, writing plans/specs | implementation, TDD, code-review skills; end-to-end workflow packs |
| `developer/` | TDD, debugging, refactoring, running/verifying code | product-design/brainstorming skills; review/verdict skills; end-to-end workflow packs |
| `reviewer/` | verification, testing existing work, code review, running the app to confirm behavior | implementation/scaffolding skills; planning skills; end-to-end workflow packs |

"Keep out" means explicitly disabled where the harness supports it, or at minimum not enabled.

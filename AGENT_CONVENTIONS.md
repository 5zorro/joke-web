# Agent conventions

Working rules for anyone changing this repo, human or coding agent.

- The maintainer (5zorro) does all git pushes. Agents may commit locally.
- No Co-Authored-By or other AI attribution lines in commits or PRs.

## Rules

1. **One home per rule.** The method lives in `skills/joke-web/SKILL.md` (the repo is
   a Claude Code plugin: manifest in `.claude-plugin/plugin.json`, whose `version` is
   raised with every release); the README summarises it and links there. The blinded
   association web is defined only in the skill's Step 2 (moved here from slow-thinking
   on 2026-12-08, so the plugin works on its own); slow-thinking's proxy search points
   to it and never restates it.
   Not submitted to the Claude directory (5zorro's decision, 2026-12-08): its portal
   refused scripts from unverified publishers, and the scripts are the point here, so
   the plugin installs from GitHub only (`.claude-plugin/marketplace.json`).
2. **Paraphrase, don't copy.** The method comes from a published book. Describe it in
   your own words and credit the book; never paste its text or exercises.
3. **No private material.** Nothing about the maintainer's identity, work, or other
   projects.

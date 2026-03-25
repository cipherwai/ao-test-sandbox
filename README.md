# ao-test-sandbox

## Overview

A sandbox repository for testing the Agent Orchestrator (AO) system. It includes a Claude Code hook (`metadata-updater.sh`) that automatically tracks session state by listening for key `Bash` tool calls — updating metadata when a PR is created (`gh pr create`), a branch is checked out (`git checkout -b` / `git switch -c`), or a PR is merged (`gh pr merge`). Session metadata is written to `~/.ao-sessions/` using the `AO_SESSION` environment variable to identify the current session file.

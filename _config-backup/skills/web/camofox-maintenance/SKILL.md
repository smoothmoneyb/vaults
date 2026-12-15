---
name: camofox-maintenance
description: Use when Camofox fails or needs maintenance. Diagnose it.
version: 1.0.0
platforms: [windows]
---

# Brian's local Camofox service

Load only for a service, plugin or tab error, a requested health check, or maintenance. **Not** for searches, routine step 5B, or a single website refusing access. SOUL.md and `blocked-page-recovery` already cover when to try the browser. If a neutral page works, stop troubleshooting the installation. Report a site-specific block separately.

## Check before changing anything

1. Run `hermes camofox status`. Expect the local address `127.0.0.1:9377` and a fresh profile per session. Don't open secrets, import cookies or change identity. If unavailable during recovery, tell Brian; don't repair it silently.
2. In PowerShell inspect `Get-ScheduledTask -TaskName 'Hermes Camofox' -TaskPath '\'`, its `Get-ScheduledTaskInfo`, enabled sign-in trigger, limited Hermes account and action. Check `Get-NetTCPConnection -State Listen -LocalPort 9377` and match the owning process to the local installation under `%LOCALAPPDATA%\Hermes-Camofox`. No listener is different from an idle browser. A task marked Ready can have a surviving Node process. Never start a duplicate or stop unrelated processes.
3. With permission, if the service is absent and the existing task still matches (local only, headless, expected account and executable), start it once with `Start-ScheduledTask -TaskName 'Hermes Camofox' -TaskPath '\'`. Recheck from a separate call after the launcher returns. If it drops, record the task result and timing; inspect available Windows events. Don't infer who interrupted it from an exit code or loop restarts. If a running service needs a restart, first verify exact ownership, command, path, and zero active sessions and tabs. Ask before stopping it; recheck the listener after stopping the task. If a child survives, pause for targeted review.
4. A reachable service alone is not success. Use the Camofox plugin's `browser_navigate` on `https://example.com/` and verify the Example Domain text. Recheck service availability later. Report sign-in startup as observed only after an actual sign-in, before manual launch. Never reboot or sign Brian out to test it.

## Version-specific repair clues

- Known working for this installation: Camofox plugin 1.2.2, `@askjo/camofox-browser` 1.19.0, `playwright-core` 1.62.1. With this engine, 1.66.0 failed to open tabs with `Browser.setDownloadOptions` / `legacyInterceptor`. Check the controller actually resolved by both the server and `camoufox-js`. Do not downgrade blindly or conflate a stopped service with that error.
- Before proposing updates, test a separate scratch copy on another loopback port with a disposable profile, verify package integrity, and preserve a rollback copy. Installing only one dependency into a folder without a root package manifest can prune the app. For a SQLite build failure, check for a compatible bundled binary with an in-memory query before recommending build tools. Get explicit approval for installation, settings or startup changes.

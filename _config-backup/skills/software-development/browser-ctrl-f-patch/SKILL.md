---
name: browser-ctrl-f-patch
description: "Use when Browser Ctrl+F breaks or changes. Fix and reapply."
version: 1.1.0
author: Brian (written with Claude, 2026-12-15)
platforms: [windows]
metadata:
  hermes:
    tags: [ctrl-f, find-in-page, browser-search, hermes-desktop, patch, hermes-update, reapply]
    category: software-development
    related_skills: [hermes-agent, test-driven-development, systematic-debugging]
---

# Browser Ctrl+F patch

Brian's personal change to Hermes Desktop: **Ctrl+F (find in page) inside the embedded
Browser pane**. It is not in official Hermes. It searches the web page with Chromium's
native find (live match count, Enter/Shift+Enter, arrows, Ctrl+G/Ctrl+Shift+G); chat
search stays separate.

## How Brian wants this handled (always)

- Plain English; do the technical work yourself. Tell him exactly when to close Hermes
  and which desktop shortcut to double-click.
- Every change follows one path: dev copy, then tests (including the full-app e2e), then
  Brian tries the test copy, then he closes Hermes and runs the install shortcut. Never
  edit or rebuild the everyday folder by hand.
- Match Hermes's own UI exactly (look, position, text). He notices small differences when
  switching quickly between chat search and Browser search, and wants the result fit for
  a possible pull request.
- Change as little of Hermes's own files as possible: copy upstream styling into our files
  instead of refactoring upstream components, since every upstream file we touch is more to
  carry over after each update. Leave shared-component refactors for PR prep.
- Prove visual claims by measurement in the e2e (`boundingBox`, `getComputedStyle`), not
  by eyeballing screenshots.

## When to use

- Brian says Ctrl+F, find in page or Browser search is missing, broken, looks off, or needs
  reapplying ("reapply Browser find").
- After **any** Hermes update: updates always remove it (see below).
- Brian wants it removed, or wants to offer it to Nous as a pull request.
- Hermes shows up as "Electron" or with an atom icon in the taskbar (see Pitfalls).

## Why every Hermes update removes it

Brian's app is a source install on the stable release channel: the app is built from
`C:\Users\Hermes\AppData\Local\hermes\hermes-agent`, sitting on a release tag. `hermes
update` moves that folder to the new release's exact commit and never merges personal
branches (`hermes_cli/update_cmd.py`, `_prepare_checkout_for_update`: "A release lands
detached at its exact commit"). `updates.parked_branch_strategy: update_in_place` only
works on the main channel, so don't suggest it. Nothing is lost: the branch
`local/browser-ctrl-f` stays in the folder, and this skill keeps the patch.

Source installs never update by themselves: only **Update now** (or `hermes update`)
installs one, so closing or reopening Hermes is safe.

## Where things live

| What | Where |
|---|---|
| Everyday Hermes source | `C:\Users\Hermes\AppData\Local\hermes\hermes-agent`. Installed means it is on branch `local/browser-ctrl-f`: exactly one commit on top of the release. |
| What starts it | Brian's usual Hermes shortcuts (desktop, Start menu, taskbar) all target `...\apps\desktop\release\win-unpacked\Hermes.exe`, which the install rebuilds in place. There is no separate shortcut. |
| Dev copy (all changes and tests happen here) | `C:\Users\Hermes\Projects\hermes-browser-find`. Working branch `feat/browser-find-in-page` (may hold several commits). |
| Install commit | Dev copy branch `install/browser-ctrl-f`: the whole feature squashed into one commit on the release. The patch is made from it. |
| Patch and install/undo scripts | Backup copies (the nightly backup only reaches the skill folder): `assets/browser-find-in-page.patch`, `scripts/Install-Browser-CtrlF.cmd`, `scripts/Remove-Browser-CtrlF.cmd`. Working copies: `C:\Users\Hermes\Projects\hermes-browser-find-data\install\`. |
| Install shortcut | Desktop "Install Browser Ctrl+F into Hermes" -> `Install-Browser-CtrlF.cmd` |
| Test copy (isolated, no AI) | Desktop "Hermes TEST - Browser Ctrl+F" -> `...\hermes-browser-find-data\Launch-Test-Hermes-Browser-Find.cmd` |

**Current patch base: v1.0.3 (`0d1146454c`). Install commit `ee43ba13cb` (squash of dev
`9e1c2f4b13` feature + `0c4301fd59` find-bar polish); the installer recreates it in the
everyday folder under a new id (`194c6bff75`).** Update this line after every port.

Is it installed? `git -C C:/Users/Hermes/AppData/Local/hermes/hermes-agent branch
--show-current` prints `local/browser-ctrl-f`. After a port, copy the working patch and
both scripts into this skill (scripts byte-exact: `.cmd` must keep CRLF); compare hashes.

Files the patch touches (all under `apps/desktop/`): `electron/main.ts`,
`electron/preload.ts`, `electron/preview-find-shortcuts.ts` (new), `src/global.d.ts`,
`src/app/hooks/use-keybinds.ts`, and in `src/app/chat/right-rail/`: `preview-nav.ts`,
`preview-pane.tsx`, `preview-find.ts` (new), `preview-find-bar.tsx` (new). Tests:
`preview-find-in-page.test.tsx`, `electron/preview-find-shortcuts.test.ts`,
`electron/preload-preview-find-shortcuts.test.ts`, `e2e/core/browser-find.spec.ts`.

## Change it, or reapply after an update

Commands and recipes for each step: `references/porting-and-verification.md`.
Tell Brian before starting; he decides when to close Hermes for the install.

1. Check state: is the everyday folder on `local/browser-ctrl-f`, or detached at a new
   tag `vX` after an update?
2. In the dev copy. For a port: fetch tag `vX`, branch from it, cherry-pick the install
   commit, resolve conflicts by keeping upstream's code and re-adding ours. For a change:
   work on `feat/browser-find-in-page`, test first.
3. Run the full verification: unit suite, typecheck, oxlint, oxfmt on our files, build,
   e2e. Clean up after e2e runs (stray processes, `Electron.lnk`).
4. Commit (`--no-verify` after running oxlint by hand).
5. Rebuild the install commit with `git commit-tree` (one commit on the release) and
   regenerate the patch from it with `--base=<release sha>`. The install and remove scripts
   rely on exactly one commit (`HEAD~1` is the release) and the patch's `base-commit:`
   line; `commit-tree` builds that commit without rewriting the dev history.
6. Dry-run the install script on a scratch worktree (fresh install and reinstall cases).
7. Brian tries the test copy, then closes Hermes and double-clicks the install shortcut.
8. Copy the final patch and scripts into this skill, update "Current patch base", and
   update the setup page (`C:\vaults\ai\entities\my-second-brain-architecture.md`) if the
   install state changed.

## Install and remove (what the scripts do)

**Install / reinstall:** refuses if Hermes is open, the source folder has unsaved edits,
or it isn't on the patch's `base-commit:` release (an already-installed copy is reset to
that release first, so rerunning swaps in the current patch). Applies the patch on a fresh
`local/browser-ctrl-f`, stops and restores if any file outside `apps/desktop/` would
change, rebuilds with `hermes desktop --build-only`, reopens Hermes. A failed build puts the
folder back and reopens the old app. `BF_TARGET` and `BF_DRYRUN` exist only for dry runs.

**Remove:** switches the folder back to the release under the branch (keeping the branch),
rebuilds and reopens Hermes. Installing any Hermes update also removes it.

## Behaviour a port must keep (the tests cover each one)

- Native find on the page's own webContents. Counts come only from `found-in-page`
  results whose request id matches the latest search; a stale result is ignored.
- An open search claims keys only while focus is inside its own Browser pane. Escape and
  Ctrl+G typed in chat, or Escape in the address bar, keep their normal meaning.
- Follows the user's rebound or cleared find shortcuts. Keys typed inside the web page
  never reach React, so a main-process `before-input-event` bridge forwards them, scoped
  to the exact page id.
- The find box looks exactly like Hermes's chat search box and sits within a pixel of it
  when the Browser is the rightmost pane; it never moves as the count changes; in a narrow
  pane only the query field shrinks, keeping back/forward/reload visible. How this is
  built and how to debug drift: `references/find-bar-look.md`.
- Closes on top-level navigation; retries a query issued before the page is ready; sends
  the page id to the bridge once the page attaches.
- Known and harmless: if you clicked on a word, the count can start at 2 (Chromium
  searches from the click).

## Pitfalls (Windows)

- **Atom icon / "Electron" in the taskbar for the everyday Hermes:** dev Electron runs
  (e2e and the test copy) add `%APPDATA%\Microsoft\Windows\Start Menu\Programs\Electron.lnk`
  carrying Hermes's Windows identity (AUMID `com.nousresearch.hermes`) and a notification
  handler (HKCU CLSID) pointing at the dev `electron.exe`. Windows then names the everyday
  Hermes "Electron" with the atom icon, even after sign-out, and routes its notification
  clicks to dev Electron (the stray `electron.exe -Embedding` processes). Check with
  PowerShell `Get-StartApps`: the AUMID must show "Hermes". Fix: delete `Electron.lnk` if
  it targets the dev copy (the test launcher does this when the test app closes), then
  Brian quits and reopens Hermes. The leftover CLSID keys are harmless once it's gone.
- The test copy can't get its own identity at launch: `product-identity.cjs` is baked into
  the build (`scripts/bundle-electron-main.mjs`), so `HERMES_BUILD_COMMIT` set by the
  launcher does nothing. While both run, they share one taskbar button.
- Use the pinned Node 26.12.1 and pnpm 12.15.0 (PATH in the reference). The system
  Node 24 fails the engine check.
- Git and Node are native programs and don't translate `/c/...` paths: pass `C:/...`
  paths, or output lands in a stray `C:\c\` folder.
- MSYS path conversion is off in this shell, so Windows switches pass through as typed:
  `cmd.exe /c`, not `//c` (that opens an interactive cmd that runs nothing).
- In the dev copy, the pre-commit hook's `scripts/hook-just` has CRLF line endings and
  fails to parse ("unexpected EOF while looking for matching `)`"). Its only job is
  oxlint on the staged desktop files: run that by hand, then commit `--no-verify`.
- The dev copy lacks file contents for older commits ("unable to read sha1 file"), so
  don't check out old commits there; simulate a different release with an empty commit.
- Start the test copy only with its launcher. It clears inherited `HERMES_*` variables;
  without that, an agent shell's settings leak in and write into the everyday install.
- Batch files must keep CRLF line endings (cmd mis-jumps `goto` labels with LF); the
  patch tool writes LF, so re-convert after editing one.
- An e2e that times out before the Browser opens (app stuck at startup, "Could not load
  chats") is a sandbox boot stall: rerun once before debugging.
- The e2e drives the page with Electron `sendInputEvent`. Real keyboard use is still worth
  a manual check by Brian after a port.

## Upstream pull request (later, Brian's call)

Brian wants to use it for a while first. A PR must target Nous's current main, so it
starts with a port. Recommended then (Brian agreed to revisit it at that point): replace
the copied chat-search styling with one shared find-bar component both boxes use.
Reviewers usually prefer one piece to two copies, Hermes already shares the find helpers
(`formatMatchLabel`, `findBarKeyAction`, `Tip`), and it ends the `data-slot` reuse; the
parity tests verify the refactor. The PR goes out under Brian's GitHub account. If Nous
merges it, the reapply chore ends (its upkeep becomes theirs): tell Brian to retire this
skill and the `local/browser-ctrl-f` branch.

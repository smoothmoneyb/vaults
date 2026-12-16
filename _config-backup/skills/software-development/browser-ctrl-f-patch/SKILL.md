---
name: browser-ctrl-f-patch
description: "Use when Browser Ctrl+F is gone or broken. Reapply or fix."
version: 1.0.0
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
search stays separate. Brian is not a programmer: explain in plain English, and do the
technical work yourself.

## When to use

- Brian says Ctrl+F, find in page or Browser search is missing, broken or needs
  reapplying ("reapply Browser find").
- After **any** Hermes update: updates always remove it (see below).
- Brian wants it removed, or wants to offer it to Nous as a pull request.

## Why every Hermes update removes it

Brian's app is a source install on the stable release channel: the app is built from
`C:\Users\Hermes\AppData\Local\hermes\hermes-agent`, sitting on a release tag. `hermes
update` moves that folder to the new release's exact commit and never merges personal
branches (`hermes_cli/update_cmd.py`, `_prepare_checkout_for_update`: "A release lands
detached at its exact commit"). `updates.parked_branch_strategy: update_in_place` only
works on the main channel, so don't suggest it. Nothing is lost: the branch
`local/browser-ctrl-f` stays in the folder, and this skill keeps the patch.

Source installs never update by themselves: only **Update now** installs one, so closing
or reopening Hermes is safe.

## Where things live

| What | Where |
|---|---|
| Everyday Hermes source | `C:\Users\Hermes\AppData\Local\hermes\hermes-agent`. Installed means it is on branch `local/browser-ctrl-f`: one commit on top of the release. |
| Dev copy (make and test changes here, never in the everyday folder) | `C:\Users\Hermes\Projects\hermes-browser-find`, branch `feat/browser-find-in-page` |
| Patch, backed up nightly with this skill | `assets/browser-find-in-page.patch`. Working copy: `C:\Users\Hermes\Projects\hermes-browser-find-data\install\` |
| Install / undo scripts | `scripts/Install-Browser-CtrlF.cmd`, `scripts/Remove-Browser-CtrlF.cmd`; working copies in the same `install\` folder |
| Test copy (isolated, no AI) | Desktop shortcut "Hermes TEST - Browser Ctrl+F" -> `...\hermes-browser-find-data\Launch-Test-Hermes-Browser-Find.cmd` |

**Current patch base: v1.0.3 (`0d1146454c`), dev commit `9e1c2f4b13`.** Update this
line after every port.

Is it installed? `git -C C:/Users/Hermes/AppData/Local/hermes/hermes-agent branch
--show-current` prints `local/browser-ctrl-f`.

Files the patch touches (all under `apps/desktop/`): `electron/main.ts`,
`electron/preload.ts`, `electron/preview-find-shortcuts.ts` (new), `src/global.d.ts`,
`src/app/hooks/use-keybinds.ts`, and in `src/app/chat/right-rail/`: `preview-nav.ts`,
`preview-pane.tsx`, `preview-find.ts` (new), `preview-find-bar.tsx` (new). Tests:
`preview-find-in-page.test.tsx`, `electron/preview-find-shortcuts.test.ts`,
`electron/preload-preview-find-shortcuts.test.ts`, `e2e/core/browser-find.spec.ts`.

## Install (or reinstall)

Brian closes Hermes completely (also from the system tray, if it is there), then
double-clicks `Install-Browser-CtrlF.cmd`. The script:

1. Refuses if Hermes is open, the source folder has unsaved edits, or the folder isn't on
   the release named on the patch's `base-commit:` line.
2. Applies the patch to a fresh `local/browser-ctrl-f` branch, and stops (restoring
   everything) if any file outside `apps/desktop/` would change.
3. Rebuilds with Hermes's own `hermes desktop --build-only`, then reopens Hermes. If the
   build fails, it puts the source folder back and reopens the old app.

Running it again is safe: it re-applies the current patch.

## Reapply after a Hermes update (porting)

Do all of this in the dev copy. Tell Brian before starting; he decides when to close
Hermes for the install.

1. Confirm the update finished: the everyday folder is detached at the new tag `vX`.
2. Shell setup (bash; native tools need `C:/` paths):
   ```bash
   export PATH='/c/Users/Hermes/AppData/Local/hermes/tools/node-26.12.1-win32-x64:/c/Users/Hermes/AppData/Local/hermes/tools/pnpm-12.15.0-win32-x64:'"$PATH"
   export HERMES_HOME='C:/Users/Hermes/Projects/hermes-browser-find-data' HERMES_RUNTIME_DIR='C:/Users/Hermes/Projects/hermes-browser-find-data/tools'
   export HERMES_E2E_PYTHON='C:/Users/Hermes/Projects/hermes-browser-find-data/installs/00f91e9754ae22ba/environments/a79e00f8ef854942a58abf2d932502e8/venv/Scripts/python.exe'
   cd C:/Users/Hermes/Projects/hermes-browser-find
   ```
3. Fetch the release: `git fetch --depth=1 --no-tags origin tag vX`. A plain fetch fails
   in this checkout with "pack has N unresolved deltas".
4. `git switch -c browser-find-vX vX`, then `git cherry-pick <current dev commit>`.
   Resolve conflicts by keeping upstream's new code and re-adding ours. v1.0.4 already
   changed `main.ts`, `preload.ts` and `preview-pane.tsx`, so expect conflicts there.
5. `pnpm install --frozen-lockfile` if the lockfile changed. If the e2e backend fails to
   start, rebuild the isolated test environment: `python -m pm.cli install
   --test-environment --without chromium --without cua-driver` (run with the env above),
   then update `HERMES_E2E_PYTHON`.
6. Tests, from `apps/desktop` (at v1.0.3: 191 passed; e2e 1 passed):
   ```bash
   pnpm exec vitest run --project ui --project ui-node --project electron --maxWorkers=3 src/app/chat/right-rail/preview-find-in-page.test.tsx src/app/chat/right-rail/preview-pane.test.tsx src/app/chat/right-rail/preview-nav.test.ts src/app/hooks/use-keybinds-find-in-page.test.tsx src/components/find-bar.test.tsx electron/preview-find-shortcuts.test.ts electron/preload-preview-find-shortcuts.test.ts electron/preview-guest-escape.test.ts electron/preview-guest-offscreen.test.ts electron/find-in-page.test.ts
   pnpm run typecheck
   pnpm run build
   pnpm exec playwright test -c e2e/core/playwright.config.ts e2e/core/browser-find.spec.ts --reporter=list
   ```
   Lint the changed files with `pnpm exec oxlint <files>`, and format-check only our new
   files with `pnpm exec oxfmt --check`. `main.ts`, `preview-pane.tsx`,
   `use-keybinds.ts` and `global.d.ts` are not formatter-clean upstream: never reformat
   them whole; keep only our lines tidy.
7. Commit with `git -c user.name="Hermes Agent" -c user.email="hermes@localhost" commit
   --no-verify` after running oxlint by hand (see the pitfall about the hook).
8. Let Brian try it in the test copy (desktop shortcut). Its `config.yaml` carries
   `_config_version`; raise it to the new release's latest (`grep -n _config_version
   hermes_cli/config.py`) if the test copy acts as if its settings are old.
9. Regenerate the patch, using a `C:/` output path:
   `git format-patch -1 HEAD --base=<vX full sha> --stdout >
   C:/Users/Hermes/Projects/hermes-browser-find-data/install/browser-find-in-page.patch`
10. Copy it into this skill's `assets/`, and update "Current patch base" above.
11. Brian closes Hermes and runs `Install-Browser-CtrlF.cmd`.

## Remove

Brian closes Hermes and runs `Remove-Browser-CtrlF.cmd`. It switches the folder back to
the release the branch sits on (keeping the branch), rebuilds and reopens Hermes.
Installing any Hermes update also removes it.

## Behaviour a port must keep (the tests cover each one)

- Native find on the page's own webContents. Counts come only from `found-in-page`
  results whose request id matches the latest search; a stale result is ignored.
- An open search claims keys only while focus is inside its own Browser pane. Escape and
  Ctrl+G typed in chat, or Escape in the address bar, keep their normal meaning.
- Follows the user's rebound or cleared find shortcuts. Keys typed inside the web page
  never reach React, so a main-process `before-input-event` bridge forwards them, scoped
  to the exact page id.
- The find bar docks on the Browser toolbar row (never over page text), with a max
  width that keeps back/forward/reload visible.
- Closes on top-level navigation; retries a query issued before the page is ready; sends
  the page id to the bridge once the page attaches.
- Known and harmless: if you clicked on a word, the count can start at 2 (Chromium
  searches from the click).

## Pitfalls (Windows)

- Use the pinned Node 26.12.1 and pnpm 12.15.0 (PATH above). The system Node 24 fails
  the engine check.
- Git and Node are native programs and don't translate `/c/...` paths. `git
  format-patch -o /c/...` once wrote into a stray `C:\c\` folder.
- In the dev copy, the pre-commit hook's `scripts/hook-just` has CRLF line endings and
  fails to parse ("unexpected EOF while looking for matching `)`"). Its only job is
  oxlint on the staged desktop files: run that by hand, then commit `--no-verify`.
- The dev copy lacks file contents for older commits ("unable to read sha1 file"), so
  don't check out old commits there.
- Start the test copy only with its launcher. The launcher clears inherited `HERMES_*`
  variables; starting it from an agent shell without doing that once wrote cache files
  into the everyday install.
- Batch files must keep CRLF line endings (cmd mis-jumps `goto` labels with LF).
- The e2e test drives the page with Electron `sendInputEvent`. Real keyboard use is still
  worth a manual check by Brian after a port.

## Upstream pull request (later, Brian's call)

Brian wants to use it for a while first. The branch already carries tests. A PR would go
out under Brian's GitHub account. If Nous merges it, the reapply chore ends: tell Brian
to retire this skill and the `local/browser-ctrl-f` branch.

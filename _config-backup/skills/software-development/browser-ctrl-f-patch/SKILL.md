---
name: browser-ctrl-f-patch
description: "Use when Browser Ctrl+F breaks or changes. Fix and reapply."
version: 1.3.0
author: Brian (written with Claude, 2026-12-15)
platforms: [windows]
metadata:
  hermes:
    tags: [ctrl-f, find-in-page, browser-search, hermes-desktop, patch, hermes-update, reapply]
    category: software-development
    related_skills: [hermes-agent, test-driven-development, systematic-debugging]
---

# Browser Ctrl+F patch

Brian's personal change to Hermes Desktop: **Ctrl+F (find in page) inside the preview
pane** (the right-hand panel). It is not in official Hermes. Web pages and HTML files are
searched with Chromium's native find; rendered Markdown with our own document search
(`preview-find-document.ts`). Both use one chat-style box (live match count,
Enter/Shift+Enter, arrows, Ctrl+G/Ctrl+Shift+G); chat search stays separate. Planned next,
one file type at a time: code/plain text (virtualized `SourceView`, needs a text-based
search), then maybe PDFs.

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
- Hermes says "latest version" although Nous has a newer release (see Pitfalls).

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
| Ctrl+F copy (all changes and tests happen here) | `C:\Users\Hermes\Projects\hermes-ctrl-f`: a standalone git repo, one branch per release (`browser-find-v1.0.8`; the original dev history is `feat/browser-find-in-page`), with its own `node_modules` and build. The inline-annotations project tests against this build too: before rebuilding or switching branches, check that no other chat is running its tests, and after a port tell Brian its tests need a rerun. |
| Install commit | Branch `install/browser-ctrl-f`: the whole feature as one commit on the release. The patch is made from it. |
| Patch and install/undo scripts | Backup copies (the nightly backup only reaches the skill folder): `assets/browser-find-in-page.patch` (earlier releases in `assets/previous/`), `scripts/Install-Browser-CtrlF.cmd`, `scripts/Remove-Browser-CtrlF.cmd`. Working copies: `C:\Users\Hermes\Projects\hermes-browser-find-data\install\` (earlier patches in `previous\`). |
| Install shortcut | Desktop "Install Browser Ctrl+F into Hermes" -> `Install-Browser-CtrlF.cmd` |
| Test copy (isolated, no AI) | Desktop "Hermes TEST - Browser Ctrl+F" -> `...\hermes-browser-find-data\Launch-Test-Hermes-Browser-Find.cmd`. Its `REPO` and `PY` lines point at the Ctrl+F copy and its test engine; update both after a port. |

**Current patch: v1.0.8 (`a6a705983d`) with document search, install commit `d7b36bed62`
(branch `install/browser-ctrl-f`; dev history on `browser-find-v1.0.8`, tip `1a1827b4e2`).
Earlier install commits are kept as `install/browser-ctrl-f-v1.0.8-browser` (`133c74ef69`,
Browser only) and `install/browser-ctrl-f-v1.0.3`; their patches are in `previous\`. As of
2026-12-21 the document-search patch is in the install folder and the test copy, waiting for
Brian to try it; his everyday app still runs the Browser-only build until he reruns the
install shortcut.** Update this line after every port and install.

Is it installed? `git -C C:/Users/Hermes/AppData/Local/hermes/hermes-agent branch
--show-current` prints `local/browser-ctrl-f`. After a port, copy the working patch and
both scripts into this skill (scripts byte-exact: `.cmd` must keep CRLF); compare hashes.

Files the patch touches (all under `apps/desktop/`): `electron/main.ts`,
`electron/preload.ts`, `electron/preview-find-shortcuts.ts` (new), `src/global.d.ts`,
`src/app/hooks/use-keybinds.ts`, and in `src/app/chat/right-rail/`: `preview-nav.ts`,
`preview-pane.tsx`, `preview-find.ts` (new), `preview-find-bar.tsx` (new),
`preview-find-document.ts` (new), `preview-find.css` (new). Tests:
`preview-find-in-page.test.tsx`, `preview-find-document.test.tsx`,
`electron/preview-find-shortcuts.test.ts`, `electron/preload-preview-find-shortcuts.test.ts`,
`e2e/core/browser-find.spec.ts`, `e2e/core/document-find.spec.ts`.

## Change it, or reapply after an update

Commands and recipes for each step: `references/porting-and-verification.md`.
Tell Brian before starting; he decides when to close Hermes for the install.

1. Check state: is the everyday folder on `local/browser-ctrl-f`, or detached at a new
   tag `vX` after an update? Which release would Update now install (Brian reads it in
   Settings > About & Updates; `hermes update --plan` needs his approval)? The patch only
   fits that exact release, and Nous ships almost daily.
2. In the Ctrl+F copy. For a port: fetch tag `vX`, branch from it, cherry-pick
   `install/browser-ctrl-f`, resolve conflicts by keeping upstream's code and re-adding ours.
   For a change: work on the release branch, test first.
3. Run the full verification: unit suite, typecheck, oxlint, oxfmt on our files, build,
   e2e (a release that changed backend dependencies needs a new test engine first). Clean up
   after e2e runs (stray processes, `Electron.lnk`).
4. Commit (`--no-verify` after running oxlint by hand). The install and remove scripts need
   exactly one commit on the release (`HEAD~1` is the release); a clean cherry-pick already
   is one, otherwise squash with `git commit-tree` (no history rewrite). Move
   `install/browser-ctrl-f` to it, keeping the old one as `install/browser-ctrl-f-v<old>`.
5. Export the patch with `--base=<release sha>` to a staging folder and dry-run a copy of
   the installer there: after-update, reinstall, and before-update (must refuse) cases. Then
   move it into the install folder (old patch to `previous\`).
6. Point the test launcher at the new copy and engine and smoke-test it; Brian tries it.
7. Brian checks Update now offers `vX`, clicks it, then closes Hermes and double-clicks the
   install shortcut.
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
Run before Update now with a newer release's patch, it refuses and changes nothing (its
message says Hermes was "most likely updated", backwards for that case).

**Remove:** switches the folder back to the release under the branch (keeping the branch),
rebuilds and reopens Hermes. Installing any Hermes update also removes it. Either way the
nightly release-tag download switches itself off (it runs only on `local/browser-ctrl-f`).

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
- HTML files show in the Browser's webview, so they use the same native search (the
  search must not be limited to URL tabs).
- Markdown: matches are painted with the CSS Custom Highlight API (`::highlight()` in
  `preview-find.css`), never by wrapping text, so React's DOM is untouched. Case-insensitive;
  whitespace runs match one space; a match may cross inline formatting but never two blocks
  or two code lines; hidden text is skipped, but `display:contents` wrappers are searched
  (`checkVisibility()` wrongly calls them hidden). Current match orange, others yellow.
- A click on document text leaves keyboard focus on `<body>`, so Ctrl+F, Ctrl+G and Escape
  go to the pane clicked last (`$activeTreeGroup`, the record Ctrl+W uses); with chat
  clicked last, Ctrl+F still opens chat search.
- The Markdown search recounts when the file changes on disk (keeping your place), waits
  through the refresh's loader, and closes when the view switches to Source, Edit or Diff.

## Pitfalls (Windows)

- **Update notices vanish while the patch is installed.** Hermes's default ("forward-only")
  check asks GitHub how the installed commit compares with the latest release. GitHub can't
  see our local commit, so Hermes assumes the checkout may be newer and says "latest version"
  (`hermes_cli/source_releases.py`, `_head_containing`). It can prove otherwise from local
  history once the release tag is local (the everyday clone is full-history, blob-less).
  The nightly backup (`scripts\vault-backup.py`, `fetch_hermes_release_tags`) downloads new
  `v*` tags while the folder is on `local/browser-ctrl-f` and skips itself otherwise, so a
  release shows within a day. To show one now: `git -C
  C:/Users/Hermes/AppData/Local/hermes/hermes-agent fetch --no-tags origin
  refs/tags/vX:refs/tags/vX`, then Brian clicks Check for updates. Don't save the Stable
  channel explicitly instead: Hermes would offer "Roll back to vX" between releases,
  probably with false update alerts. If the patch is retired for good, delete that backup
  step and tell Brian.
- Turns started by a background-process notification block `python -c` and recursive
  deletes: put checks in script files under the scratch folder, which prunes itself.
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
- **Keep e2e sandboxes outside Brian's real Hermes folder.** The harness puts them in
  `os.tmpdir()`, and our `TMP` is Hermes's scratch folder, inside
  `%LOCALAPPDATA%\hermes`. A sandbox there gets "Could not load chats" and "Chat
  unavailable: profile_mismatch", and the harness warns that it can reach the real
  install's profiles. Always set `HERMES_E2E_CORE_ROOT` (see the reference).
- With a working sandbox backend, Browser tabs show "Stay signed in to your sites" at no
  fixed moment, covering the app. `browser-find.spec.ts` answers it with
  `page.addLocatorHandler`; do the same in any new Browser e2e.
- An e2e that still times out before the Browser opens ("Loading the desktop app") is a
  boot stall, likely on a new test engine's first start: rerun once before debugging.
  `HERMES_E2E_CORE_KEEP=1` keeps a failed run's sandbox.
- Commits in the Ctrl+F copy need an identity: `git -c user.name='Hermes Agent' -c
  user.email='hermes@localhost' commit ...` (what every install commit uses). Don't set one
  globally.
- To open a file preview in an e2e, script a reply linking the file
  (`[notes.md](C:/.../notes.md)`) and click the card's "Open preview". An open file's
  button then reads "Hide", so the next "Open preview" is the only one left.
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

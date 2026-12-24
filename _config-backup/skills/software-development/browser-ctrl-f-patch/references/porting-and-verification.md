# Porting and verification recipes

Commands for the steps in SKILL.md. Run in bash (git-bash); native tools need `C:/` paths.

## Shell setup

```bash
export PATH='/c/Users/Hermes/AppData/Local/hermes/tools/node-26.12.1-win32-x64:/c/Users/Hermes/AppData/Local/hermes/tools/pnpm-12.15.0-win32-x64:'"$PATH"
export TMPDIR='C:/Users/Hermes/AppData/Local/hermes/cache/scratch' TEMP="$TMPDIR" TMP="$TMPDIR"
export HERMES_HOME='C:/Users/Hermes/Projects/hermes-browser-find-data' HERMES_RUNTIME_DIR='C:/Users/Hermes/Projects/hermes-browser-find-data/tools'
export HERMES_E2E_PYTHON='C:/Users/Hermes/Projects/hermes-browser-find-data/installs/b3416aacfe8f3180/environments/5abb56484ef14b5b8ccd5417eac7a33d/venv/Scripts/python.exe'  # v1.0.8 engine
# e2e sandboxes must live outside %LOCALAPPDATA%\hermes (TMP above is inside it): see SKILL.md Pitfalls
export HERMES_E2E_CORE_ROOT='C:/Users/Hermes/Projects/hermes-browser-find-data/e2e-sandboxes'
cd C:/Users/Hermes/Projects/hermes-ctrl-f
```

Agent shells carry ~40 `HERMES_*` settings from the chat (session ids, `HERMES_HOME` = the
real install). Run builds, engines and tests in a subshell that drops them first:
`( unset $(env | grep -o '^HERMES[A-Z_]*'); export <the lines above>; ... )`.

A release whose backend dependencies changed (`pyproject.toml`, `uv.lock`) needs a new test
engine before the e2e can start. From the Ctrl+F copy, in that clean subshell, with Hermes's
standalone Python (not the everyday venv), in the background (~20 min on slow downloads):
`'/c/Users/Hermes/AppData/Local/hermes/tools/python-3.14.9+20261021-win32-x64/python.exe' -s -m
pm.cli install --test-environment --without chromium --without cua-driver`. It lands in
`installs\<hash of the folder path>\environments\<id>`, leaving other folders' engines
alone. Then update `HERMES_E2E_PYTHON` above and `PY` in the test launcher.

## Port onto a new release `vX`

```bash
R=C:/Users/Hermes/Projects/hermes-ctrl-f
git -C $R fetch --depth=1 --no-tags origin tag vX   # a plain fetch fails: "pack has N unresolved deltas"
cd C:/Users/Hermes/Projects/hermes-ctrl-f
git switch -c browser-find-vX vX
git cherry-pick install/browser-ctrl-f           # the single install commit
pnpm install --frozen-lockfile                   # every release; ~5 min (new Electron)
```

Busy upstream files (`main.ts`, `preload.ts`, `preview-pane.tsx`) can conflict; v1.0.3 to
v1.0.8 merged cleanly.
Keep upstream's code, re-add ours. Then check the find box still matches chat search
(`find-bar-look.md`): the parity tests fail if Nous restyled it.

## Verify (from `apps/desktop`)

```bash
pnpm exec vitest run --project ui --project ui-node --project electron --maxWorkers=3 src/app/chat/right-rail/preview-find-document.test.tsx src/app/chat/right-rail/preview-find-in-page.test.tsx src/app/chat/right-rail/preview-pane.test.tsx src/app/chat/right-rail/preview-nav.test.ts src/app/hooks/use-keybinds-find-in-page.test.tsx src/components/find-bar.test.tsx electron/preview-find-shortcuts.test.ts electron/preload-preview-find-shortcuts.test.ts electron/preview-guest-escape.test.ts electron/preview-guest-offscreen.test.ts electron/find-in-page.test.ts
pnpm run typecheck
pnpm exec oxlint <changed files>
pnpm exec oxfmt --check <our new/changed files>
pnpm run build                                    # the e2e and the test copy run this build
pnpm exec playwright test -c e2e/core/playwright.config.ts e2e/core/browser-find.spec.ts e2e/core/document-find.spec.ts --reporter=list --workers=1
```

At v1.0.8 with document search: 213 unit tests pass; the two e2e tests take about 2.5
minutes together (Browser only: 198 tests; v1.0.3: 192). Note `.test.ts` files run in a
node project without a DOM; anything needing `document` must be `.test.tsx`. `main.ts`, `preview-pane.tsx`, `use-keybinds.ts` and `global.d.ts` are not
formatter-clean upstream: never reformat them whole. To check we added no new formatting
noise there, format a copy of the upstream version and of ours and compare the counts of
changed lines. Rebuild and rerun the e2e after any formatter pass, so the installed code
is exactly the tested code. A run longer than the 600 s foreground limit becomes a
background process: wait on it with process_manage, don't rerun it.

After e2e runs, stop the stray Electron instances, their cache folder, and the Start menu
`Electron.lnk` that steals the everyday Hermes's taskbar name and icon (SKILL.md, Pitfalls):

```bash
python -I -c '
import psutil
mains=[p for p in psutil.process_iter(["exe","cmdline"]) if any(k in (p.info["exe"] or "").lower() for k in ("hermes-browser-find", "hermes-ctrl-f")) and "-Embedding" in (p.info["cmdline"] or [])]
for m in mains:
    for q in m.children(recursive=True)+[m]:
        try: q.kill()
        except Exception: pass
print("stopped", len(mains))'
rm -rf /c/Users/Hermes/AppData/Roaming/Electron
powershell.exe -NoProfile -Command "\$l = Join-Path \$env:APPDATA 'Microsoft\Windows\Start Menu\Programs\Electron.lnk'; if ((Test-Path \$l) -and ((New-Object -ComObject WScript.Shell).CreateShortcut(\$l).TargetPath -like '*\Projects\hermes-*')) { Remove-Item \$l }"
powershell.exe -NoProfile -Command "Get-StartApps | ? AppID -eq 'com.nousresearch.hermes'"   # must say Hermes
```

psutil is simplest here. If you use `taskkill`, pass single-slash switches (`taskkill /PID n /T /F`):
MSYS path conversion is off in this shell, so `//PID` reaches taskkill literally and fails.

## Commit, then rebuild the install commit and patch

```bash
git -c user.name="Hermes Agent" -c user.email="hermes@localhost" commit --no-verify -F msg.txt
BASE=<full sha of the release, e.g. 0d1146454c1f98757ec420f14ab480c29dc8367e>
SQ=$(git -c user.name="Hermes Agent" -c user.email="hermes@localhost" commit-tree "HEAD^{tree}" -p $BASE -F feature-msg.txt)
git branch -f install/browser-ctrl-f $SQ
[ "$(git rev-parse $SQ^{tree})" = "$(git rev-parse HEAD^{tree})" ] && echo same-tree
GIT_NO_LAZY_FETCH=1 git format-patch -1 $SQ --base=$BASE --stdout > 'C:/Users/Hermes/Projects/hermes-browser-find-data/install/browser-find-in-page.patch'
```

The feature message describes the whole feature (it becomes the commit in Brian's
everyday folder), not the latest fix. For a clean port the cherry-picked commit already is
the install commit: `git branch install/browser-ctrl-f-v<old> install/browser-ctrl-f`, then
`git branch -f install/browser-ctrl-f HEAD`, and write the patch to a staging folder rather
than straight into `install\`.

## Dry-run the install script on a scratch copy

```bash
W='C:/Users/Hermes/AppData/Local/hermes/cache/scratch/bf-wt'
git -c core.autocrlf=false worktree add -q --detach "$W" $BASE          # fresh-install case
# reinstall case instead: worktree at an older install commit, then
#   git -C "$W" switch -q -c local/browser-ctrl-f
export BF_TARGET='C:\Users\Hermes\AppData\Local\hermes\cache\scratch\bf-wt' BF_DRYRUN=1 \
  GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.autocrlf GIT_CONFIG_VALUE_0=false
cmd.exe /c 'C:\Users\Hermes\Projects\hermes-browser-find-data\install\Install-Browser-CtrlF.cmd'
# expect: branch local/browser-ctrl-f, HEAD~1 == $BASE, HEAD^{tree} == the dev tree
unset BF_TARGET BF_DRYRUN GIT_CONFIG_COUNT GIT_CONFIG_KEY_0 GIT_CONFIG_VALUE_0
git worktree remove --force "$W"; git branch -D local/browser-ctrl-f
```

`core.autocrlf=false` matches the everyday install (the dev copy uses `true`), so trees
compare equal. For a new release, copy the installer next to the staged patch in a scratch
folder and run that copy (it reads the patch beside itself). Cover three cases: after
Update now (worktree detached at `vX` plus a leftover `local/browser-ctrl-f` at the old
install commit) installs; running again re-applies; before updating (worktree on the old
install commit, switched to `local/browser-ctrl-f`) refuses and changes nothing. When the scripts change, also cover: install twice (re-applies), remove,
remove again (refuses), wrong release (add an empty commit on the scratch copy: refuses,
changes nothing), unsaved edits (refuses). Check the real "Hermes is open" guard
separately against the running app; dry-run mode skips it.

## Test copy

The desktop shortcut runs the Ctrl+F copy's built app with its own settings folder
(`...\hermes-browser-find-data\manual-test`), no AI, and stops its own gateway when
closed. It uses whatever `pnpm run build` last produced there. After a port, point the
launcher's `REPO` and `PY` lines at the new copy and engine (batch files keep CRLF), then
smoke-test it from a script: start it through the launcher, wait for the app and
`hermes-home\gateway.lock`, close it, and check the launcher finished and the engine
stopped. Don't hand-edit `_config_version`: the new release updates the test settings
itself on first start (v1.0.8: 58 to 60).

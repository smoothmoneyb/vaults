# Matching Hermes's chat search box

The Browser find box (`apps/desktop/src/app/chat/right-rail/preview-find-bar.tsx`) is a
copy of the chat box (`apps/desktop/src/components/find-bar.tsx`), placed inside the
Browser pane. Upstream files stay untouched.

## What makes them identical

- **Markup and classes copied from the chat box:** container skin, input classes (plus
  `min-w-0 shrink`), counter `min-w-[3rem] text-center text-[0.6875rem]
  text-(--ui-text-tertiary)`, three plain `h-7 w-7` buttons with the same inline SVGs,
  `Tip` on previous/next. Not the shared `Button`/`Codicon`: they look different.
- **`data-slot="find-bar"`**, so the redesign's rules in `app/redesign/portal-shell.css`
  (surface, hairline, radius, shadow, button hover, rounded input outline) apply to both.
  That file also parks `[data-slot='find-bar']` under the chat column's bar with a
  high-specificity `top:`; an inline `style={{ top: 0 }}` overrides only that. Nothing
  else in the app queries this slot (grep before relying on it after a port).
- **Typography reset on the box:** `font-(family-name:--dt-font-sans) font-[400]
  text-(--dt-foreground)`, which is what `body` uses (`styles.css`). The chat box
  inherits body text; ours would inherit the Browser pane's 72% ink
  (`text-muted-foreground` on its `aside`) and the workspace shell's medium weight
  (`[data-contrib-shell]`). Use a literal 400: the redesign maps `--font-weight-normal`
  to 500 (`tokens/type.css`), so `font-normal` renders medium.
- **Fixed-width counter slot:** the box is anchored on its right edge, so a counter that
  widens ("1/12" to "10/12") pushes the left edge out and the box jiggles while stepping.
- **`[&>button]:shrink-0`:** in a narrow pane only the query field shrinks; flex would
  otherwise squeeze the buttons too. `Tip` uses `asChild`, so the buttons are direct
  children.
- **Placement:** absolute inside a `relative shrink-0` wrapper around
  `PreviewBrowserToolbar`, at `top: 0` and `right-2.25`. Measured in the e2e: the toolbar
  starts a hairline below the chat box's top, and the pane ends 6px plus a hairline short
  of the window's right edge, so this lands within 1px of the chat box when the Browser
  is the rightmost pane. Like the chat box, it overhangs the top of the page slightly.
  `max-w-[calc(100%-7.5rem)]` keeps back/forward/reload visible: a deliberate difference
  from the chat box, which would cover them in a narrow pane.

## Tests that guard it

- `preview-find-in-page.test.tsx` renders the chat `FindBar` beside ours and compares
  slot, classes (minus placement) and button markup. If an update restyles chat search,
  it fails and shows what to re-copy.
- `e2e/core/browser-find.spec.ts` compares the two boxes in the real app: top, height and
  right edge within 1px; width equal to `min(chat width, pane width - 120)`; computed
  border, colour, font, radius, shadow, bar background, counter and button sizes. It also
  checks the box doesn't move from "1/12" to "10/12" (the fixture has 12 "marker" words).

## Debugging a mismatch

- Compare computed styles, not class lists. Slot-targeted rules, CSS-variable scope and
  redefined utility tokens change what the same classes render; jsdom loads no CSS.
- To find who sets an inherited value, temporarily log from the e2e, walking
  `element -> parentElement`: `getComputedStyle` weight/colour/family plus each node's
  attributes. The first ancestor where the value changes owns it. Remove the block after.
- E2E screenshots are at 1.25x the CSS pixels Playwright reports: scale boxes before
  cropping for a vision check. A grey highlight on one button is the test's pointer
  resting there, not a style difference.

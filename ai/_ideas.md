# AI and tech ideas

Brian's ideas for exploration. These are outside the compiled wiki until he asks to ingest them.

## 2026-12-05 — Second-agent review before answers are shown

- **Idea:** Explore having a second agent in Hermes review the main agent's answers before Brian sees them.
- **Status:** Captured for later exploration; not implemented or ingested.
- **Related:** [[entities/my-second-brain-architecture]] — the current Hermes setup, models and helper jobs.
- **Related source (ingested 2026-12-05):** [[raw/papers/2609.24974v1|Harness-Zero v1]]; summary: [[summaries/harness-zero-2609-24974v1]]; mechanism: [[concepts/agent-as-harness]]. The paper's guided reviewer checks proposed actions and final responses before execution, whereas this idea currently concerns reviewing answers before Brian sees them. Its unguided-review and weaker-reviewer results caution against assuming that a second agent automatically helps. This connection does not ingest or implement the idea.

## 2026-12-07 — Harnessing agent for skill-edit review

- **Idea:** Explore a harnessing agent that reviews proposed Hermes skill edits before Brian sees them and decides whether to approve them. Brian retains final approval.
- **Status:** Captured for later exploration; not implemented or ingested.
- **Related wiki pages:** [[concepts/agent-as-harness]] — the review-before-action concept; [[entities/my-second-brain-architecture]] — the current skills and approval-review workflow.
- **Related idea:** [[_ideas#2026-12-05 — Second-agent review before answers are shown]] — a separate review target: skill edits rather than answers.

## 2026-12-08 — Explore icm-architect for Hermes

- **Idea:** Explore different ways of incorporating `RinDig/icm-architect` into Brian's current Hermes setup.
- **Repository:** https://github.com/RinDig/icm-architect
- **Link capture:** [[inbox/2026-12-08-icm-architect]].
- **Related wiki pages:** [[entities/my-second-brain-architecture]] — the current setup to compare against; [[concepts/agent-harnesses]] — external structure and guidance around an agent.
- **Status:** Captured for later exploration; integration options and compatibility have not been evaluated. Not installed, implemented or ingested.

## 2026-12-10 — Ctrl+F in the Hermes in-app browser

- **Idea:** Add ordinary find-in-page to the website open in Hermes's in-app browser, distinct from searching the main chat transcript.
- **Desired behavior:** Ctrl+F opens a search field for the browser page, highlights matches and supports moving between them. Search should target the appropriate pane rather than accidentally searching the chat.
- **Implementation preference:** A supported Desktop plugin first. Consider a small core addition or a deliberately maintained custom app version only if needed; avoid fragile runtime changes to Hermes's private interface structure.
- **Assessment so far:** Prior read-only documentation and source inspection suggested reusing Electron's existing page-search machinery. This is a feasibility assessment, not a tested implementation; whether the current plugin interfaces are sufficient still needs checking before building.
- **Related wiki page:** [[entities/my-second-brain-architecture]] — the current Desktop workspace and existing Desktop customization.
- **Related idea:** [[_ideas#2026-12-10 — Text-only inline comments on Hermes responses]] — the other proposed Desktop improvement.
- **Outcome (2026-12-16):** Built and installed in the everyday app. A plugin couldn't reach Electron's native page search, so it became a small change to Hermes's own desktop code, made and tested in a separate copy first. The search box matches Hermes's chat search box. Every Hermes update removes it; the `browser-ctrl-f-patch` skill reapplies it and keeps the patch and installers, which the nightly backup carries to GitHub. Details: [[entities/my-second-brain-architecture]] (Desktop Browser search).
- **Status:** Implemented and installed (2026-12-16). Not ingested; no pull request submitted yet. Brian may offer it to Nous after using it for a while; the skill records the recommended clean-up for that.

## 2026-12-10 — Text-only inline comments on Hermes responses

- **Idea:** Quickly respond to several selected passages from an assistant answer in the main chat, with a separate note or question attached to each passage, and send them together as one message.
- **Preferred interaction:** Mouse-select text in a completed assistant response → a small nearby **Add comment** popup appears → write a note → click **Add to chat** → repeat for other passages → send the collected quote–comment pairs together, optionally alongside an ordinary message. A right-click **Add comment** menu item is an acceptable alternative; a keyboard shortcut is optional, not the required workflow.
- **Draft and sent result:** Keep each exact selected passage immediately beside or above its own note. Both must remain visible in the sent conversation. Compact editable cards near the composer are suitable before sending. Claude-style subdued quotes with a vertical line are a visual bonus, not a first-version requirement; clearly paired plain text is acceptable.
- **Keep the first version simple:** Text only. No screenshots, webpage HTML, styles or selectors. No originating-answer identifiers, jump-back links or persistent highlights over the original answer are required. Do not send each annotation separately or send anything until Brian submits the combined message.
- **Implementation preference:** A supported Desktop plugin first, with a plugin-owned selection popup as the leading approach. Brian is open to offering a small core improvement or missing extension point to Nous by pull request, and to a deliberately maintained custom build if necessary. Acceptance upstream is not a prerequisite for personal use. No implementation or submission is authorized merely by capturing this idea.
- **Assessment so far:** Prior read-only inspection suggested that standard text-selection handling plus plugin-owned controls and supported composer text insertion could cover a useful first version. The popup, selection preservation, draft handling and correct conversation targeting have not been prototyped. A native transcript right-click action and exact Claude-style sent-message appearance may need an additional supported interface or a small core change; do not treat either as already available.
- **Research starting points:** [Desktop Plugin SDK](https://hermesagent.com/docs/developer-guide/desktop-plugin-sdk), [plugin contribution rules](https://hermesagent.com/docs/developer-guide/plugins/catalog-submission), and [update behavior for custom versions](https://hermesagent.com/docs/getting-started/updating). These are pointers from the feasibility discussion, not ingested sources; recheck the live interfaces before implementation.
- **Related wiki page:** [[entities/my-second-brain-architecture]] — the current Desktop workspace and supported customization approach.
- **Related idea:** [[_ideas#2026-12-10 — Ctrl+F in the Hermes in-app browser]].
- **Name:** Brian calls this feature **inline annotations**.
- **Research update (2026-12-14 and 2026-12-16):** A `/review` by Kimi judged the earlier "viable as a supported plugin" verdict slightly too confident: the parts exist, but the select-then-popup step on assistant answers is unproven, as are keeping the selection when the popup is clicked and sending to the right chat. On 2026-12-16 Claude Opus 5.5 checked the installed v1.0.3 code. A plugin can likely show Claude-style removable cards in the strip above the typing box (the composer's `top` area) and merge them into the message on Send (composer middleware), or simply insert each quote and note as text in the draft (`insertText`); neither is tested. Hermes displays Brian's sent messages almost as plain text, so a real grey-bar quote in the sent message needs a small Hermes change (no plugin hook found); a plugin can imitate the bar with a bar character before each quoted line.
- **Brian's decisions (2026-12-16):** Build the draft the Claude way: each annotation becomes its own small removable bubble in the composer, and the bubbles accumulate until he sends. Use plain text in the draft only if bubbles prove too difficult or impossible. Plain text is fine for the sent message, with a `▎` before quoted lines welcome, as long as each quote stays right next to its note and both are kept in the conversation history. Grey bars and dimmed quotes aren't needed.
- **Handoff for the build:** `C:\Users\Hermes\Projects\hermes-inline-comments\HANDOFF.md`, the starting document for a new chat. It exists only on the laptop (not in the nightly backup); its key findings are summarized above.
- **Outcome (2026-12-18):** Built and installed in the everyday app as a standalone desktop plugin, with no change to Hermes's own code. It has two send buttons: ordinary Send/Enter ignores the bubbles, and **Send with N notes** sends them. Selecting text shows a small **Add comment** chip first, so the text can still be copied. Comments stay editable while the quotes stay locked. Recent batches can be recovered as bubbles without resending. Brian chose the sent format after seeing real renders: each quote in Hermes's shaded box, its comment below, then his typed text last (the way the ChatGPT and Claude apps do it). He set aside an on-screen-only restyle for now. Details: [[entities/my-second-brain-architecture]] (Desktop chat annotations).
- **Status:** Implemented and installed (2026-12-18); Brian is trying it in everyday use. Not ingested; no pull request submitted.

### Visual references

Brian supplied the selection-popup screenshot below as a replacement for the expired first attachment. The other two references were preserved from the same discussion; these are design references, not an implemented Hermes feature.

![[_idea-images/2026-12-10-inline-response-comments-selection-popup.png]]
Claude highlights a passage in an assistant response, opens a nearby comment editor, and shows a removable annotation chip alongside an ordinary message draft.

![[_idea-images/2026-12-10-inline-response-comments-sent-message.png]]
Claude's sent message displays several subdued quoted passages, each immediately followed by Brian's corresponding comment.

![[_idea-images/2026-12-10-inline-response-comments-browser-comparison.png]]
Hermes's existing browser annotation outlines a webpage paragraph in blue; this is a comparison with the proposed text-only main-chat annotations, not the desired capture method.

# Claude Code, Codex and Cursor

One plugin folder, `plugins/who-am-i/`, serves all three. Each app has its own small manifest and its own start hook; the skills and the texts are shared.

| | Claude Code | Codex | Cursor |
|---|---|---|---|
| Tried by us | yes | a little: one question, twice, without the start hook (29 December 2026, versions 0.172.0 and 0.180.0, model GPT-6 Luna) | **not yet** |
| Manifest | `.claude-plugin/plugin.json` | `.codex-plugin/plugin.json` | `.cursor-plugin/plugin.json` |
| Start | `hooks/hooks.json` | `hooks/hooks-codex.json`, after you trust it with `/hooks` | `hooks/hooks-cursor.json`, and `rules/who-am-i.mdc` behind it |
| Second reader | runs apart, by itself, read-only | runs apart only if the app is asked to start a subagent; else the same questions are asked in the same talk | as in Codex |

What was seen in Codex, with the start hook not yet trusted: the skills opened by themselves and the verse was read in the text. The constitution was not opened in either try. With low thinking the second reader was skipped; with high thinking it ran in a subagent of its own. So trust the hook, and choose high thinking.

The Codex and Cursor parts were written on 29 December 2026 from the apps' own documents and the Codex source. If something does not work there, please tell us.

There is no `plugin.json` at the root of the plugin folder on purpose: Codex and Cursor would read it as another form. The start scripts need `sh` and `awk`; Windows was not tried.

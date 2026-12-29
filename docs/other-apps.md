# Claude Code, Codex and Cursor

One plugin folder, `plugins/who-am-i/`, serves all three. Each app has its own small manifest and its own start hook; the skills and the texts are shared.

| | Claude Code | Codex | Cursor |
|---|---|---|---|
| Tried by us | yes | it installs (29 December 2026, version 0.172.0); a talk **not yet** | **not yet** |
| Manifest | `.claude-plugin/plugin.json` | `.codex-plugin/plugin.json` | `.cursor-plugin/plugin.json` |
| Start | `hooks/hooks.json` | `hooks/hooks-codex.json`, after you trust it with `/hooks` | `hooks/hooks-cursor.json`, and `rules/who-am-i.mdc` behind it |
| Second reader | runs apart, by itself, read-only | runs apart only if the app is asked to start a subagent; else the same questions are asked in the same talk | as in Codex |

The Codex and Cursor parts were written on 29 December 2026 from the apps' own documents and the Codex source. If something does not work there, please tell us.

There is no `plugin.json` at the root of the plugin folder on purpose: Codex and Cursor would read it as another form. The start scripts need `sh` and `awk`; Windows was not tried.

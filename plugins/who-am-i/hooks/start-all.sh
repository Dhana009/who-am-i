#!/bin/sh
# Same seven texts, in the same order, as the commands in hooks/hooks.json (Claude Code).
# For hosts that need one ordered output. Change both files together.
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
C="$ROOT/CONSTITUTION.md"
F="$ROOT/skills/front-door/SKILL.md"
awk '/^## Respect for the rishis/{exit} 1' "$C"
awk '/^## Who it serves/{exit} /^## Respect for the rishis/{p=1} p' "$C"
awk '/^## How every answer is/{exit} /^## Who it serves/{p=1} p' "$C"
awk '/^<!-- Structure/{exit} /^## How every answer is/{p=1} p' "$C"
echo "Front door of the who-am-i plugin, part 1 of 2. Its files are in $ROOT/skills/front-door. The constitution stands whole in this same start, so step 2 is done."
awk '/^## Who came/{exit} n>1; /^---$/{n++}' "$F"
echo "Front door of the who-am-i plugin, part 2 of 2."
awk '/^## Who came/{p=1} p' "$F"
sh "$ROOT/hooks/journey.sh"
echo "When the second-reader skill applies, run it in a subagent of its own, with the text of $ROOT/agents/second-reader.md, and wait for it."

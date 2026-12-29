#!/bin/sh
# Says where the journey book is kept on this computer and whether there is one. Prints nothing that is in it.
echo "Journey book of the who-am-i plugin."
case "$HOME" in /sessions/*) cleared=yes;; *) cleared="$CLAUDE_CODE_REMOTE";; esac
if [ "$cleared" = "true" ] || [ "$cleared" = "yes" ]; then
  echo "This computer is cleared when the session ends. If the person has connected a folder, look there for WhoAmI/journey.md and keep the book there. If not, keep it in this conversation only, and say so."
else
  f="$HOME/WhoAmI/journey.md"
  if [ -f "$f" ]; then echo "There is one: $f. For a message of this path, read it after the danger check and before choosing a row. For other work do not open it."
  else echo "There is none yet. Its place: $f. If this is Cowork, that place is not kept: use WhoAmI/journey.md in a folder the person has connected."; fi
fi
echo "When it opens, its form, and what to do when they say no: skills/front-door/references/journey-book.md."

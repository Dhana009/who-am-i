#!/bin/sh
# Cursor's sessionStart wants JSON: {"additional_context": "..."}.
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
sh "$DIR/start-all.sh" | awk 'BEGIN { printf "{\"additional_context\":\"" }
  { gsub(/\\/, "\\\\"); gsub(/"/, "\\\""); gsub(/\t/, "\\t"); gsub(/\r/, "\\r"); printf "%s\\n", $0 }
  END { printf "\"}\n" }'

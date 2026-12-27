#!/usr/bin/env bash
set -e
DEST="${1:-.}"
mkdir -p "$DEST/.claude"
cp -r .claude/skills .claude/agents "$DEST/.claude/"
[ -f "$DEST/CLAUDE.md" ] || cp CLAUDE.md "$DEST/CLAUDE.md"
echo "Instalado em $DEST/.claude — abra o Claude Code no projeto e use /agents ou peça uma skill pelo nome."

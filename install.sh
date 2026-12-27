#!/usr/bin/env bash
# Claude Forge Kit — instalador local: copia skills e agents para o projeto alvo.
set -e
DEST="${1:-.}"
mkdir -p "$DEST/.claude"
cp -r .claude/skills .claude/agents "$DEST/.claude/"
[ -f "$DEST/CLAUDE.md" ] || cp CLAUDE.md "$DEST/CLAUDE.md"
echo "Claude Forge Kit instalado em $DEST/.claude — abra o Claude Code no projeto e use /agents ou peça uma skill pelo nome."

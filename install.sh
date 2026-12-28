#!/usr/bin/env bash
# Instalador seguro do Claude Forge Kit. Exit: 0 sucesso, 1 falha operacional, 2 uso inválido, 3 pacote inválido.
set -uo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
DEST="${FORGE_KIT_DEST:-.}"
UPDATE=0
DRY_RUN=0
usage() { echo "Uso: $0 [--update] [--dry-run] [DESTINO]"; }
while (($#)); do
  case "$1" in
    --update) UPDATE=1 ;;
    --dry-run) DRY_RUN=1 ;;
    -h|--help) usage; exit 0 ;;
    --*) echo "Opção desconhecida: $1" >&2; usage >&2; exit 2 ;;
    *) if [[ "${DEST_SET:-0}" == 1 ]]; then echo "Informe apenas um destino." >&2; exit 2; fi; DEST="$1"; DEST_SET=1 ;;
  esac
  shift
done

for required in "$SCRIPT_DIR/.claude/agents" "$SCRIPT_DIR/.claude/skills" "$SCRIPT_DIR/.claude/core" "$SCRIPT_DIR/CLAUDE.md"; do
  if [[ ! -e "$required" ]]; then echo "Pacote incompleto: ausente $required" >&2; exit 3; fi
done
if [[ -e "$DEST" && ! -d "$DEST" ]]; then echo "Destino existe e não é diretório: $DEST" >&2; exit 1; fi
if [[ "$DRY_RUN" == 0 ]] && ! mkdir -p -- "$DEST/.claude"; then echo "Não foi possível preparar destino." >&2; exit 1; fi

STAMP="$(date -u +%Y%m%dT%H%M%SZ)-$$"
BACKUP_ROOT="$DEST/.forge-kit-backups/$STAMP"
ADDED=0 UPDATED=0 IGNORED=0 CONFLICTS=0
copy_item() {
  local src="$1" rel="$2" target
  target="$DEST/$rel"
  if [[ ! -e "$target" ]]; then
    echo "ADICIONAR $rel"; ADDED=$((ADDED+1))
    if [[ "$DRY_RUN" == 0 ]]; then mkdir -p -- "$(dirname -- "$target")" || return 1; cp -a -- "$src" "$target" || return 1; fi
  elif [[ -d "$src" && -d "$target" ]]; then
    local child
    while IFS= read -r -d '' child; do
      copy_item "$child" "$rel/${child##*/}" || return 1
    done < <(find "$src" -mindepth 1 -maxdepth 1 -print0)
  elif [[ -f "$src" && -f "$target" ]] && cmp -s -- "$src" "$target"; then
    echo "IGNORAR idêntico $rel"; IGNORED=$((IGNORED+1))
  else
    CONFLICTS=$((CONFLICTS+1))
    if [[ "$DRY_RUN" == 1 ]]; then echo "CONFLITO $rel (backup e atualização planejados: $BACKUP_ROOT/$rel)"; return 0; fi
    local backup="$BACKUP_ROOT/$rel"
    mkdir -p -- "$(dirname -- "$backup")" || return 1
    cp -a -- "$target" "$backup" || return 1
    if [[ "$UPDATE" == 1 ]]; then
      echo "ATUALIZAR $rel (backup: $backup)"; cp -a -- "$src" "$target" || return 1; UPDATED=$((UPDATED+1))
    else
      echo "CONFLITO preservado $rel (backup: $backup; use --update para atualizar)"; IGNORED=$((IGNORED+1))
    fi
  fi
}
for part in agents skills core; do copy_item "$SCRIPT_DIR/.claude/$part" ".claude/$part" || { echo "Falha ao copiar $part" >&2; exit 1; }; done
copy_item "$SCRIPT_DIR/CLAUDE.md" "CLAUDE.md" || { echo "Falha ao copiar CLAUDE.md" >&2; exit 1; }
if [[ "$DRY_RUN" == 1 ]]; then echo "DRY-RUN: nenhuma alteração feita."; fi
echo "Resumo: adicionados=$ADDED atualizados=$UPDATED ignorados=$IGNORED conflitos=$CONFLICTS"
if ((CONFLICTS > 0 && UPDATE == 0)); then echo "Há conflitos preservados; consulte os backups e use --update conscientemente."; fi

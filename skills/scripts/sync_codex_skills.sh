#!/usr/bin/env bash

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
CODEX_SKILLS_DIR="${CODEX_SKILLS_DIR:-$HOME/.codex/skills}"
DEFAULT_REMOTE="${SYNC_REMOTE:-origin}"
DEFAULT_BRANCH="${SYNC_BRANCH:-main}"
DO_GIT_SYNC=1

log() {
  printf '[sync-codex-skills] %s\n' "$*"
}

ensure_codex_dir() {
  mkdir -p "${CODEX_SKILLS_DIR}"
}

resolve_tracking_ref() {
  local tracking_ref
  if tracking_ref="$(git -C "${REPO_ROOT}" rev-parse --abbrev-ref --symbolic-full-name '@{u}' 2>/dev/null)"; then
    printf '%s\n' "${tracking_ref}"
    return 0
  fi

  printf '%s/%s\n' "${DEFAULT_REMOTE}" "${DEFAULT_BRANCH}"
}

sync_git() {
  local tracking_ref
  tracking_ref="$(resolve_tracking_ref)"

  log "Fetching ${tracking_ref}"
  git -C "${REPO_ROOT}" fetch --prune "${tracking_ref%%/*}"

  if ! git -C "${REPO_ROOT}" diff --quiet || ! git -C "${REPO_ROOT}" diff --cached --quiet; then
    log "Working tree has local changes; skipping git pull"
    return 0
  fi

  if [ -n "$(git -C "${REPO_ROOT}" ls-files --others --exclude-standard)" ]; then
    log "Working tree has untracked files; skipping git pull"
    return 0
  fi

  if [ -z "$(git -C "${REPO_ROOT}" rev-list HEAD.."${tracking_ref}" --max-count=1 2>/dev/null)" ]; then
    log "Repository already up to date"
    return 0
  fi

  log "Pulling latest commits from ${tracking_ref}"
  git -C "${REPO_ROOT}" pull --ff-only "${tracking_ref%%/*}" "${tracking_ref#*/}"
}

sync_symlinks() {
  local skill_dir
  local skill_name

  ensure_codex_dir

  for skill_dir in "${REPO_ROOT}"/*/; do
    [ -d "${skill_dir}" ] || continue
    [ -f "${skill_dir}SKILL.md" ] || continue

    skill_name="$(basename "${skill_dir}")"
    ln -sfn "${skill_dir}" "${CODEX_SKILLS_DIR}/${skill_name}"
    log "Linked ${skill_name}"
  done
}

main() {
  while [ "$#" -gt 0 ]; do
    case "$1" in
      --links-only)
        DO_GIT_SYNC=0
        ;;
      *)
        log "Unknown argument: $1"
        exit 1
        ;;
    esac
    shift
  done

  if [ "${DO_GIT_SYNC}" -eq 1 ]; then
    sync_git
  fi
  sync_symlinks
  log "Done"
}

main "$@"

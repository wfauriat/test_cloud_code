#!/usr/bin/env bash
set -euo pipefail

MODE="venv"
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

usage() {
  cat <<'EOF'
Usage: scripts/build_gui_bundle.sh [--mode venv|pyinstaller]

Modes:
  venv         (default) Sync GUI dependencies via `uv sync --extra gui` and
               install a local CLI wrapper (~/.local/bin/uqfe-gui) and Linux
               desktop entry (~/.local/share/applications/uqfe-workbench.desktop).
  pyinstaller  Build a standalone Unix executable bundle (dist/uqfe-gui) using
               PyInstaller with PySide6, matplotlib, numpy, and scipy hooks.
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --mode)
      MODE="${2:-}"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown argument: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
done

cd "$ROOT_DIR"

if ! command -v uv >/dev/null 2>&1; then
  echo "Error: 'uv' is required on PATH. Install from https://docs.astral.sh/uv/" >&2
  exit 1
fi

case "$MODE" in
  venv)
    echo "[build_gui_bundle] Syncing environment with --extra gui..."
    uv sync --extra gui

    BIN_DIR="${HOME}/.local/bin"
    mkdir -p "$BIN_DIR"
    WRAPPER="${BIN_DIR}/uqfe-gui"
    cat >"$WRAPPER" <<EOF
#!/usr/bin/env bash
set -euo pipefail
cd "${ROOT_DIR}"
exec "${ROOT_DIR}/.venv/bin/uqfe-gui" "\$@"
EOF
    chmod +x "$WRAPPER"
    echo "[build_gui_bundle] Installed CLI wrapper: ${WRAPPER}"

    if [[ "$(uname -s)" == "Linux" ]]; then
      APP_DIR="${HOME}/.local/share/applications"
      mkdir -p "$APP_DIR"
      DESKTOP_FILE="${APP_DIR}/uqfe-workbench.desktop"
      cat >"$DESKTOP_FILE" <<EOF
[Desktop Entry]
Type=Application
Name=UQ-FE Workbench
Comment=2D Finite-Element Navier-Stokes & Uncertainty Quantification Workbench
Exec=${WRAPPER}
Path=${ROOT_DIR}
Terminal=false
Categories=Science;Engineering;
EOF
      echo "[build_gui_bundle] Installed desktop launcher: ${DESKTOP_FILE}"
    fi
    echo "[build_gui_bundle] Done (venv mode)."
    ;;

  pyinstaller)
    echo "[build_gui_bundle] Syncing environment with --extra gui..."
    uv sync --extra gui

    echo "[build_gui_bundle] Building standalone bundle dist/uqfe-gui..."
    uv run --with pyinstaller pyinstaller \
      --noconfirm \
      --clean \
      --onefile \
      --windowed \
      --name uqfe-gui \
      --paths "${ROOT_DIR}/src" \
      --collect-submodules ufe \
      --collect-submodules uqkit \
      --collect-submodules uqfe_adapter \
      --collect-submodules uqfe_gui \
      --collect-submodules PySide6 \
      --collect-submodules matplotlib \
      --collect-submodules scipy \
      --hidden-import numpy \
      --hidden-import scipy.special._cdflib \
      --hidden-import matplotlib.backends.backend_qtagg \
      "${ROOT_DIR}/src/uqfe_gui/app.py"

    echo "[build_gui_bundle] Built standalone bundle: ${ROOT_DIR}/dist/uqfe-gui"
    ;;

  *)
    echo "Unsupported --mode '${MODE}'. Expected 'venv' or 'pyinstaller'." >&2
    usage >&2
    exit 1
    ;;
esac

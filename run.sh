#!/usr/bin/env bash

clear

set -e

VENV_DIR="venv"
PYTHON_BIN="python3"
SCRIPT="bipbop.py"

echo "=== LABRATS RUNNER ==="

# ------------------------------------------------------------
# 1. Create venv if it doesn't exist
# ------------------------------------------------------------
if [ ! -d "$VENV_DIR" ]; then
    echo "[+] Creating virtual environment..."
    $PYTHON_BIN -m venv $VENV_DIR
fi

# ------------------------------------------------------------
# 2. Activate venv
# ------------------------------------------------------------
echo "[+] Activating virtual environment..."
source "$VENV_DIR/bin/activate"

# ------------------------------------------------------------
# 3. Install dependencies if needed
# ------------------------------------------------------------
echo "[+] Ensuring dependencies are installed..."
pip install --upgrade pip >/dev/null
pip install ollama >/dev/null

# ------------------------------------------------------------
# 4. Check that ollama is available
# ------------------------------------------------------------
if ! command -v ollama >/dev/null 2>&1; then
    echo "[!] Ollama is not installed or not in PATH."
    echo "    Install from: https://ollama.com"
    deactivate
    exit 1
fi

# ------------------------------------------------------------
# 5. Ensure model is available
# ------------------------------------------------------------
echo "[+] Ensuring model exists..."
ollama pull smollm:135m >/dev/null 2>&1 || true

# ------------------------------------------------------------
# 6. Run the experiment
# ------------------------------------------------------------
echo "[+] Running $SCRIPT..."
python "$SCRIPT"

# ------------------------------------------------------------
# 7. Deactivate venv
# ------------------------------------------------------------
echo "[+] Deactivating virtual environment..."
deactivate

echo "=== DONE ==="


#!/usr/bin/env bash

set -euo pipefail

PYTHON_BIN="${PYTHON_BIN:-python3}"

echo "===== Repository Validation ====="

echo "Checking required repository files..."

for file in \
    README.md \
    src/app.py \
    tests/test_app.py \
    scripts/validate-repository.sh
do
    if [[ ! -f "$file" ]]; then
        echo "ERROR: Missing required file: $file"
        exit 1
    fi

    echo "FOUND: $file"
done

echo "Checking Python version..."
"$PYTHON_BIN" --version

echo "Checking Python syntax..."
"$PYTHON_BIN" -m py_compile src/app.py tests/test_app.py

echo "Executing application..."
"$PYTHON_BIN" src/app.py

echo "Running unit tests..."
"$PYTHON_BIN" -m unittest discover -s tests -v

echo "===== Repository Validation Successful ====="

# Path filter experiment: script change.

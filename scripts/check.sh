
#!/usr/bin/env bash
set -e

# Move to the project root directory
cd "$(dirname "$0")/.."

# Run the complete test suite
python -m pytest -v

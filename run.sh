#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 scripts/validate_repository.py
python3 scripts/build_api_docs.py --check
python3 scripts/check_versioning.py --root .
python3 -m unittest discover -s tests -v

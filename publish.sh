#!/bin/sh
# Usage: PYPI_TOKEN=... NPM_TOKEN=... ./publish.sh   (either token may be unset)
set -eu
cd "$(dirname "$0")"
if [ -n "${NPM_TOKEN:-}" ]; then
  rc=$(mktemp); trap 'rm -f "$rc"' EXIT
  echo '//registry.npmjs.org/:_authToken=${NPM_TOKEN}' > "$rc"
  (cd js && npm test && NPM_CONFIG_USERCONFIG="$rc" npm publish --access public)
fi
if [ -n "${PYPI_TOKEN:-}" ]; then
  v=$(mktemp -d)
  python3 -m venv "$v"
  "$v/bin/pip" -q install build twine
  "$v/bin/python" -m build py --outdir "$v/dist"
  TWINE_USERNAME=__token__ TWINE_PASSWORD="$PYPI_TOKEN" "$v/bin/twine" upload "$v/dist/"*
fi

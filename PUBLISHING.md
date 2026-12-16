# Publishing

## npm (js/)
1. Create an npm account and an automation token (npmjs.com -> Access Tokens).
2. `cd js && npm test && npm publish --access public` (or add the token as repo secret `NPM_TOKEN` and create a GitHub release; see `.github/workflows/publish.yml`).

## PyPI (py/)
1. Create a PyPI account and an API token (pypi.org -> Account settings).
2. `cd py && python -m pip install build twine && python -m build && twine upload dist/*` (or add secret `PYPI_TOKEN` and create a GitHub release).

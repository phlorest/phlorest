
# Releasing phlorest

- Do platform test via tox:
  ```shell
  tox -r
  ```

- Make sure ruff passes:
  ```shell
  ruff check src
  ```

- Update the version number, by removing the trailing `.dev0` in:
  - `pyproject.toml`
  - `src/phlorest/__init__.py`

- Create the release commit:
  ```shell
  git commit -a -m "release <VERSION>"
  ```

- Create a release tag:
  ```
  git tag -a v<VERSION> -m"<VERSION> release"
  ```

- Release to PyPI: 
  ```shell
  rm dist/*
  python -m build -n
  twine upload dist/*
  ```

- Push to github:
  ```shell
  git push origin
  git push --tags
  ```

- Change version for the next release cycle, i.e. incrementing and adding .dev0

  - `pyproject.toml`
  - `src/phlorest/__init__.py`

- Commit/push the version change:
  ```shell
  git commit -a -m "bump version for development"
  git push origin
  ```

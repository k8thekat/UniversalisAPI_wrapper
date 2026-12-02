# Notes
---
- Use UV to handle packages

### Version Bumps
Before tagging a release, update the version string in all of these places:
- `async_universalis/__init__.py` - `__version__` (this is the single source, `pyproject.toml` reads it via `version = { attr = "async_universalis.__version__" }`)
- `pyproject.toml` - only if using a hardcoded `version` field instead of the dynamic attr

### Commit Message Structure

```
# file_name.py
- Change 1
- Change 2
-- Change 2 sub-change 1

$ Only this line is omitted from the changelog, because it starts with `$`
$ A line after it is kept unless it also starts with `$`, so prefix every line to hide
```

- One `# file_name.py` block per file touched.
- Sub-changes are flush-left `--` (commit messages are not rendered as markdown).
- The subject line of the commit names the overall change, no separate theme key needed.

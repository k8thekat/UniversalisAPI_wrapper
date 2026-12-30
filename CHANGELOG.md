# Version - 6.0.2.dev2 - [c6a0d76](https://github.com/k8thekat/UniversalisAPI_wrapper/commit/c6a0d76)
- *Claude AI-Assisted*

## Release notes
- `get_aggregated_data()` returns the data again, it raised `KeyError` on every reply.
- `AggregatedResponse` names the failed items `failedItems`, as the API does.

## Version 6.0.2.dev2

### async_universalis/__init__.py
- Bumped the version to `6.0.2.dev2`.

## Aggregated data fix

### async_universalis/__init__.py
- Fixed `get_aggregated_data()` raising `KeyError` on every reply.
	- It checked for `"result"`, the API's key is `"results"`.

### async_universalis/_types.py
- Renamed `AggregatedResponse.failItems` to `failedItems`.

### TODO.md
- Removed the fixed bug.

## Two recorded bugs

### TODO.md
- Added a "Bugs" section.
	- `get_aggregated_data()` always raises `KeyError`.
	- HQ and NQ can't be fetched together.

## neko_devkit 0.5.0

### pyproject.toml
- Moved the neko_devkit pin to v0.5.0.

### uv.lock
- Updated neko_devkit to v0.5.0.

### .github/workflows/changelog.yml
- Moved the neko_devkit pin to v0.5.0.

## Results file location

### local.py
- Updated `parse_items()` to write its results file into `.local_data`.
	- It wrote `<name>_results.md` into the repo root before.

# Version - 6.0.2.dev1 - [19cb936](https://github.com/k8thekat/UniversalisAPI_wrapper/commit/19cb936)
## Dev tooling moved to neko_devkit
- *Claude AI-Assisted*
- Bumped the version to `6.0.2.dev1`.

### local.py
- Removed the copied `Local`, `SQLHandler`, `LogHandler` and `Launcher` classes and the JSON dump TypedDicts.
	- Added imports of `Launcher`, `build_parser`, `run_launcher` and `write_data_to_file` from neko_devkit in their place.
- Updated `LOCAL_DATA_PATH` and `RESPONSE_PATH` to resolve from the working directory.
- Moved local data to `.local_data`.
- Fixed the error log in `marketboard_parse()`, it was missing the argument for its second placeholder.
- Updated `marketboard_parse()` to write `to_json()` instead of the private `_raw`.

### async_universalis/__init__.py
- Removed two `world_or_dc is None` checks that could never run.
	- `world_or_dc` defaults to `DEFAULT_DATACENTER` in each signature.
- Updated the package imports to the absolute form.
- Removed three `noqa` comments for rules the project now ignores.
- Reformatted with ruff.

### pyproject.toml
- Added the `neko-devkit` dev dependency, sourced from git at `v0.4.0`.
- Added `RUF003`, `SLF001`, `TD002`, `TRY400`, `T201`, `ASYNC240`, `C901`, `FBT001`, `FBT002` and `COM812` to the ignored rules.
- Added a ruff per-file ignore for `local.py` (`D103`).
- Updated the pyright exclude to `.logs/**`, `node_modules`, `__pycache__` and dot folders.

### uv.lock
- Added `neko-devkit` 0.4.0.

### .gitignore
- Updated the project folders to take a `.` prefix.
	- `*logs` and `*local_data/` became `.logs/` and `.local_data/`.

### .vscode/tasks.json
- Added the docstring tasks from Python_Template, which run `neko-docstring-attrs` and `neko-docstring-check`.

### .vscode/settings.json
- Added `python.analysis.supportRestructuredText`.

### numpy_templates/numpy.mustache
- Fixed the parameter lines to read `name : type`, with the space before the colon that numpydoc uses.

### NOTES.md
- Added the version bump checklist.
- Updated the commit message example to the current format.

### .github/workflows/changelog.yml
- Moved the neko_devkit pin to v0.4.0.

## License metadata
- *Claude AI-Assisted*

### pyproject.toml
- Updated `license` to the SPDX string `GPL-3.0-or-later`.
	- setuptools drops the table form on 2027-02-18.
- Added `license-files`.
- Removed the license classifier.
- Raised the `setuptools` minimum to `77.0`.

## neko_devkit pin
- *Claude AI-Assisted*

### .github/workflows/changelog.yml
- Moved the neko_devkit pin to v0.3.1.
	- It writes the subject line as the theme for a commit with no theme line.

## neko_devkit changelog
- *Claude AI-Assisted*

### .github/workflows/changelog.yml
- Replaced with the neko_devkit workflow, pinned to v0.2.0.

### .github/scripts/gen_changelog.py
- Removed, `neko-changelog` replaces it.

## Changelog generator fixes


### .github/scripts/gen_changelog.py *w/Claude
- Version lookup searches for the first `# Version -` header instead of assuming line 0, and accepts the older `## Version -`.
- Fixed the first line of every commit being dropped; `git log` was passed `'--format="%B"'`, and without a shell the quotes are literal.
	- Theme headers were lost and a `$` first line was never skipped once a release spanned more than one commit.
- Headers are one `#` deeper than the commit line and always spaced, so `# file.py` becomes `## file.py` and `## Sub` nests as `### Sub`.
- Branch check uses `git branch --show-current` instead of the first line of `git branch`, which is alphabetical.
- The branch error message reported the closed `changelog` file instead of the branch.

# Version - 6.0.2-dev - [857a9e5](https://github.com/k8thekat/UniversalisAPI_wrapper/commit/857a9e5)
## General function parameter update (defaults)
- Changed all `world_or_dc` function parameters to no longer default to `None` and now use `DEFAULT_DATACENTER`.
- Minor wording and format change to `UniversalisError` message.

# Version - 6.0.1-dev - [e2856f0](https://github.com/k8thekat/UniversalisAPI_wrapper/commit/e2856f0)
## Updated README.md
- Added the new endpoints to the documentation.

# Version - 6.0.0-dev - [9801aac](https://github.com/k8thekat/UniversalisAPI_wrapper/commit/9801aac)
## Additional endpoints added!
- Added new endpoints `get_aggregated_data()`, `get_marketable_items()` and `get_market_tax_rates()`.
- Updated docstrings and attribute docs for better info via Intellisense/Linters.
- Updated number of entries for history results from `10` to `25`.
- Added functionality to update the `items.json` file for `item_id` lookups. See `get_update_items()` and `write_data_to_file()`.
- Reorganized some functions.

# Version - 5.0.1-dev - [ad0683b](https://github.com/k8thekat/UniversalisAPI_wrapper/commit/ad0683b)
## Minor fixes for endpoints.
- Changed parameter type for `item_quality` from Enum to Literal strings.
	- Updated logic in `get_current_data()` to handle changes.
- Added minor formatting to the `__repr__()` func all object's use. Formatting the "price" values.

# Version - 5.0.0-dev - [f569ea1](https://github.com/k8thekat/UniversalisAPI_wrapper/commit/f569ea1)
## Minor Update
- Changed from `ItemQuality` to a Literal for getting current marketboard functions.
- Added a `get_worlds` to the DataCenterToWorlds enum.

# Version - 4.1.0-dev - [45a28dc](https://github.com/k8thekat/UniversalisAPI_wrapper/commit/45a28dc)
## Minor fixes
- Added default values for `world_name` and `dc_name` for CurrentDataEntries` and `HistoryDataEntries`.
- Updated documentation.

# Version - 4.0.2-dev - [b07cf6e](https://github.com/k8thekat/UniversalisAPI_wrapper/commit/b07cf6e)
## Reverted formatting on price values.
- Realized doing math on strings.. :cry:

## ISSUES
- Fixed data return on `MultiPart` as it was overwriting the object not returning full results.

# Version - 4.0.1-dev - [28136d2](https://github.com/k8thekat/UniversalisAPI_wrapper/commit/28136d2)
##Changelog generation code formatting typo.


# Version - 4.0.0-dev - [9cd794b](https://github.com/k8thekat/UniversalisAPI_wrapper/commit/9cd794b)
## Development Release: Updated data structure for bulk searching.
- Bulk Item searching was keyed into the resulting items not allowing users to access `unresolved_items`.
	- Added a new data structure. `MultiPart` which houses the entire response.
- Added formatting to currency's and counts.
- Moved sample code to a separate file.
- Updated attributes that are printed via __str__() and __repr__() for `HistoryData` and `CurrentData`.

## # Issues
- Fixed path issue in `settings.json` for Numpy template.

# Version - 3.0.2-dev - [091437d](https://github.com/k8thekat/UniversalisAPI_wrapper/commit/091437d)
## Manifest path issue.
- Missing package files.

# Version - 3.0.1-dev - [a19bc92](https://github.com/k8thekat/UniversalisAPI_wrapper/commit/a19bc92)
## Fixed package data.
- Forgot to update directory.

# Version - 3.0.0-dev - [f7aa97a](https://github.com/k8thekat/UniversalisAPI_wrapper/commit/f7aa97a)
## Pypi release
- Changed project naming to `async_universalis`.
- Updated relevant files.

# Version - 2.0.2-dev - [8c8641a](https://github.com/k8thekat/UniversalisAPI_wrapper/commit/8c8641a)
## Failure to build.
- Fixed typo in pyproject.toml.
- Cleaned up changelog.

# Version - 2.0.1 - [5719619](https://github.com/k8thekat/UniversalisAPI_wrapper/commit/5719619)
## Overall
Merge branch 'development' of https://github.com/k8thekat/UniversalisAPI_wrapper into development
- Changed `init repo` flag to False.


# Version - 2.0.0 - [7094191](https://github.com/k8thekat/UniversalisAPI_wrapper/commit/7094191)
## v2.0.0 - Remove sort listings and suggested pricing.
- Removed two functions as they were out of scope for the library.
- Updated readme to reflect code changes.
- Added logic checks inside bulk search functions to handle single entry lists(if it occurs).
- Added `world_name` attribute to `CurrentDataEntries` and `HistoryDataEntries` when you search by World, as by default they are not included.
- Fixed  typo's in the docstring for UniversalisAPI class.
- Fixed a logic error in the query loops. (oops).
- Updated `MANIFEST.in` to incluide `items.json`.
- Added a `name` attribute to `HistoryData` and `CurrentData`.
- Updated the `TODO.md`.
- Attempting to include `data` files.
- Version bump.
- Fixed error in `pyproject.toml` in an attempt to include a `json` structure needed.
- Added a `MANIFEST` file.
- Fixed some formatting on `debug` logger statements.
- Updated the docstring on `from_camel_case()`.
- Updated legal notice names as they were incorrect.
- Removed un-used TypedDict.
- Added py.typed file.
- Switched to using `uv` instead of manually managing the package.
- Updated `.gitignore`.
- Updated `README.md` with a better example.
- Removed `reqs.txt`
- Removed functionality related to "rate limiting" as it wasn't needed.
- Changed naming of some data response structures and keys.
- Added `get_bulk_history_data()` function.
- Defined keys to be returned when `__repr__()` is called on our listing, history and entry objects.
- Fixed init attributes and naming for `default_datacenter` oops..
- Added debug/warning logger statements to `_request` function.
- Added a few more rules to `[tool.ruff.lint]` to be ignored. Mostly notifications for TODOs.
- Re-organized dunder methods.
- Added a DataTypeAliases for interacting with `_raw` attribute.
- Set up properties to set default language and datacenter when getting results.
- Set up Context manager dunder methods for UniversalisAPI.
- Set up function for closing our local aiohttp.ClientSession.
- Updated the typed dict for bulk data results.
Following ruff and pyright standards
Thanks for the feedback @AbrstractUmbra"
Signed-off-by: Alex Nørgaard <umbra@abstractumbra.dev>
- Basic functionality built for getting `current` and `history` marketboard data.
- Support for `bulk` item searching for `current` data.
- Support for suggested pricing.
- Item lookup to reference item id to an name with minimal language support.

# Version - 0.0.0 [000000]
- Init of repo.
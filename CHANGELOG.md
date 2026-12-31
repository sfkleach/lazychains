# Change Log for Lazychains Project

Following the style in https://keepachangelog.com/en/1.0.0/

## [0.3.2] Lazy slicing and prompt release of memory, 2026-12-31

### Added

- Chains can now be sliced, e.g. `c[1:2]` or `c[::2]`. A slice is itself a lazy
  chain, so forward slices work on infinite chains. Slices with negative bounds,
  and reverse slices without a start, need a finite chain. Thanks to
  @littleghoul for this contribution.

### Changed

- Updated development dependencies following vulnerability alerts. The package
  itself has no dependencies, so its users are not affected.
- Building the documentation now requires Python 3.13. The package itself still
  supports Python 3.12.

### Fixed

- Iterating over a chain no longer keeps the items already passed alive. In
  particular, walking along the result of `map`, `filter` or `zip` now allows
  the store to be reclaimed promptly.
- Corrected the maze-solving example in the documentation, which could return a
  path that included moves from other branches of the search.

## [0.3.1] Switch to trusted publication, 2026-05-30

### Added

- The origin repo is now a trusted publisher, so will cause all
  the PyPI links to be verified.

## [0.3.0] Drop support for Python 3.10 and 3.11, 2026-05-19

### Changed

- Minimum supported Python version raised to 3.12

## [0.2.13] Switch to uv and updated dependencies, 2026-05-18

### Changed

- Switched from poetry to uv
- Updated dependencies
- Switched from CircleCI to GitHub CI workflow & added release workflow
- Removed Makefile in favour of using `just` in the workflows

## [0.2.12] Updates poetry.lock following vulnerability alert, 2024-08-13

### Changed

- poetry.lock

## [0.2.11] Updated dependencies & added Justfile

### Added

- Justfile

### Changed

- poetry.lock

## [0.2.9] Updates poetry.lock following vulnerability alert, 2023-10-20

### Changed

- poetry.lock

## [0.2.9] Updates poetry.lock following vulnerability alert, 2023-10-03

### Changed

- poetry.lock

## [0.2.8] Updates poetry.lock following vulnerability alert, 2023-08-19

### Changed

- poetry.lock

## [0.2.7] Updates development packages following vulnerability alert, 2023-05-24

### Changed

- Versions of mypy, sphinx and pytest updated to latest.


## [0.2.6] Fixes type hint, 2023-02-03

### Added

- mypy added

### Fixed

- Type hints

## [0.2.4] Bug fix for len_is_more_than, 2023-02-12

### Added

- Reasonable coverage of unit tests

### Fixed

- `len_is_more_than` method referenced an undefined variable.


## [0.2.4] Bug fix for expanded_len, 2023-02-12

### Fixed

- `expanded_len` method did not correctly handle fully expanded chains.


## [0.2.3] Lazycall and New Methods, 2023-02-03

### Added

- `lazycall` method and top-level calls implemented for implementing lazy functions that deliver chains.
- `map`, `filter` and `zip` methods added that have identical parameters to the built-ins, except they returns chains, as you might expect.
- Negative indexes have been implemented for `__getitem__`.
- New `dest` method added - returns the head and tail at the same time.
- New `expanded_len` method added to support teaching and debugging.

### Changed

- Test methods slightly extended.
- Documentation expanded with the maze example.
- Backfilled CHANGELOG.md.

## [0.1.3] Tidy up, 2023-01-30

### Changes

- Improved error message in `__getitem__`.
- Improved code comments.
- Added a few more tests.

## [0.1.2] Bug Fixes, 2023-01-29

### Fixed 

- Bug in negative indexing fixed.

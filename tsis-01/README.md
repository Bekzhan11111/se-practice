# TSIS 01 project package

This directory is intended to be copied into the top level of the `se-practice` repository as `tsis-01/`.

## Local preview

Open `site/index.html` in a browser. No build step or dependencies are required.

## Run local tests from repository root

```bash
python -m unittest tsis-01/tests/test_site.py -v
```

The instructor-provided commands must also be run from the repository root:

```bash
python tests/check_tsis.py
python tests/validate_submission.py
```

Do not mark the project complete until the instructor validators pass and the public InfinityFree HTTPS deployment has been checked.

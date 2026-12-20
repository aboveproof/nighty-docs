# Contributing to NightyScript Documentation

Pull requests and issue reports keep this reference accurate for Nighty 2.6.3 and Python 3.14.

## Before you open a pull request

1. **Test against Nighty.** Verify any new API, UI property, or example script inside Nighty before submitting it.
2. **Check Python 3.14 syntax locally.** Run `py -3.14 -m py_compile path/to/script.py` on Windows (or `python3.14 -m py_compile path/to/script.py` on Linux).
3. **Follow NightyScript rules.**
   - Do not import `nighty`, `discord`, `discord.py`, or `discord.py-self`.
   - Prefix `getConfigData` / `updateConfigData` keys with the script name.
   - Clean up background tasks and listeners across reloads when a script uses them.
   - Keep tokens, cookies, API keys, and webhook URLs out of source files and logs.
4. **Update indexes.** If you add a file under `example-scripts/`, add a row to [`example-scripts/README.md`](example-scripts/README.md). If you add a guide under `docs/`, link it in [`README.md`](README.md) and [`llms.txt`](llms.txt).

## Writing style

- Write active, direct sentences.
- Skip filler phrases and vague claims.
- Show minimal, working code blocks rather than partial pseudocode.

## Reporting bugs or outdated APIs

Open an issue using the [bug report form](.github/ISSUE_TEMPLATE/bug_report.yml) with the Nighty console traceback, your Nighty version, and the smallest script that reproduces the failure.

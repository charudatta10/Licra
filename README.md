# Licra

[Open Licra on GitHub Pages](https://charudatta10.github.io/Licra/) to assemble
a custom license draft from the MPLS clause catalog. The browser loads a pinned
Pyodide runtime from the same site and executes the same Python generator as
the CLI. Selections are not submitted to a server. Review the terms before use.

```sh
uv sync --frozen
uv run licra U1 P0 D2 A1 W1 W2
```

Run `uv run licra` without arguments for the list and interactive prompt.
The [v1 questionnaire](https://charudatta10.github.io/Licra/wizard.html)
is a separate, standalone HTML tool recovered from the Rust release. For the
historical Rust CLI and its documentation see [v1.0.0](https://github.com/charudatta10/Licra/releases/tag/v1.0.0).
The [original MPLS examples](https://github.com/charudatta10/Licra/tree/1dbe6bad1ae4aff9abe22d8d2dd06d7b6b58e492/_archive/license)
are available in Git history.

To preview the actual Pages artifact:

```sh
uv run python tools/build_pages.py
uv run python -m http.server --directory site 8080
```

The build fetches and verifies the Pyodide distribution. No third-party runtime
CDN or Python service is needed by visitors. See [LICENSE.md](LICENSE.md) for
this repository's terms; Pyodide and CPython retain their respective licenses.

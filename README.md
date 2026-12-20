# Markdown Architectural Decision Records

> "Markdown Architectural Decision Records" (MADR) `[ˈmæɾɚ]` – decisions that [matter `[ˈmæɾɚ]`](https://en.wiktionary.org/wiki/matter#Pronunciation).

For user documentation, please head to <https://adr.github.io/madr/>.

## Quick start

* [`adr-template.md`](template/adr-template.md) has all sections, with explanations about them.
* [`adr-template-minimal.md`](template/adr-template-minimal.md) only contains mandatory sections, with explanations about them. <!-- ### Consequences also contained, though marked as "optional" -->
* [`adr-template-bare.md`](template/adr-template-bare.md) has all sections, which are empty (no explanations).
* [`adr-template-bare-minimal.md`](template/adr-template-bare-minimal.md) has the mandatory sections, without explanations. <!-- ### Consequences also contained, though marked as "optional" -->

Copy it into `docs/decisions`.
For each ADR, copy the template to `nnnn-title.md` and adapt.
Longer explanation: Head to <https://adr.github.io/madr/#applying-madr-to-your-project>.

## Development hints

* MADR follows [Semantic Versioning 2.0.0](https://semver.org/) and documents changes in a `CHANGELOG.md` following [keep a changelog 1.0.0](http://keepachangelog.com/en/1.0.0/).
* Issues can be reported at <https://github.com/adr/madr/issues>.
* Suggestions can be contributed via pull requests. MADR offers pre-configured VS Code web environment at [Gitpod](https://gitpod.io/#https://github.com/adr/madr).
* MADR uses [markdownlint](https://github.com/DavidAnson/markdownlint) as Linter for Markdown files. Use [markdownlint](https://marketplace.visualstudio.com/items?itemName=DavidAnson.vscode-markdownlint) for checking for linting issues in VS Code.
* `template/adr-template.md` is mirrored to `docs/decisions/adr-template.md`.
  However, following YAML front matter is added to give the page its title in the navigation of the homepage. <!-- markdownlint-disable-next-line MD031 -->
  ```markdown
  ---
  title: ADR Template
  ---
  ```

### Branches

| Branch       | Meaning                                                                                                                                     |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| `develop`    | Latest developments. Published as version "develop", the default version of the homepage.                                                   |
| `release/vY` | Branch for latest release Y.x version of MADR. Introduced to fix [#92](https://github.com/adr/madr/issues/92). Published as version "Y.x".  |
| `gh-pages`   | Generated homepage with all versions, written by [mike](https://github.com/squidfunk/mike) from the GitHub workflow. Never edit it by hand. |

The branch name conventions follow the [git flow model](https://www.atlassian.com/git/tutorials/comparing-workflows/gitflow-workflow).

See also [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Cite MADR

To cite MADR in your scientific work, use following citation:

```bibtex
@InProceedings{Kopp2018,
  author    = {Kopp, Oliver and Armbruster, Anita and Zimmermann, Olaf},
  booktitle = {ZEUS},
  title     = {Markdown Architectural Decision Records: Format and Tool Support},
  year      = {2018},
}
```

## How to render the homepage locally

The homepage in `docs/` is built with [Zensical](https://zensical.org/), which reads [`mkdocs.yml`](mkdocs.yml).
The navigation is in `mkdocs.yml`: a new decision record has to be added there.

```terminal
pip install -r requirements.txt
zensical serve
```

and go to <http://localhost:8000/madr/> in your browser.

`zensical build --strict` builds the site to `site/` as Netlify ([`netlify.toml`](netlify.toml)) does.

## Publishing the homepage

The [GitHub workflow](.github/workflows/pages.yaml) runs on each push to `develop` or `release/vY`.
It builds `docs/` and publishes it with [mike](https://github.com/squidfunk/mike) as one version:
`develop` as version "develop" (the default), `release/vY` as version "Y.x".
The highest `release/vY` also gets the alias "latest".
The version selector in the header switches between the versions.
mike commits the generated pages to `gh-pages`, which GitHub Pages serves ("Deploy from a branch").
The workflow also writes redirects from the URLs of the former Jekyll homepage (such as `tooling.html`) to "latest".

## Updating Zensical and mike

* Adapt the versions in `requirements.txt`.
* Check the releases of <https://github.com/zensical/zensical> and <https://github.com/squidfunk/mike>.
  The mike fork is a temporary solution until Zensical supports versioning natively.

## Releasing a new version

1. Update the examples at `docs/index.md` and `docs/examples.md`.
2. Update the concrete decisions in `docs/decisions/*` with the new template.
3. Commit ("Update examples and decisions") and push. Possibly as pull request.
4. Adapt the version reference in `template/0000-use-markdown-architectural-decision-records.md`.
5. Update "template" files in `docs/decisions`:
   * Copy `template/0000-use-markdown-architectural-decision-records.md` to `docs/decisions/0000-use-markdown-architectural-decision-records.md`.
   * Adapt content of `docs/decisions/adr-template.md` based on `template/adr-template.md`.
     Thereby, ensure that the YAML front matter in `docs/decisions/adr-template.md` is kept.
6. Add link to `docs/index.md` at "Older versions" (for the homepage).
7. Copy `.markdownlint.yml` to `template/.markdownlint.yml` (and possibly to `docs/.markdownlint.yml`).
8. Update `CHANGELOG.md`.
9. Commit.
10. Update `package.json` and publish to [npmjs](https://www.npmjs.com/package/madr) using [release-it](https://www.npmjs.com/package/release-it) (do not create a release on GitHub). This also does a commit.
11. Create GitHub release using [github-release-from-changelog](https://www.npmjs.com/package/github-release-from-changelog).
12. Merge `develop` into `release/vY` (or create `release/vY` for a new major version). The workflow publishes the version.

## License

This work is dual-licensed under [MIT](https://opensource.org/licenses/MIT) and
[CC0](https://creativecommons.org/share-your-work/public-domain/cc0/).
You can choose between one of them if you use this work.

```yaml
SPDX-License-Identifier: MIT OR CC0-1.0
```

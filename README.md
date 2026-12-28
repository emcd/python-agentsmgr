# emcd-agents

[![Package Version](https://img.shields.io/pypi/v/emcd-agents)](https://pypi.org/project/emcd-agents/)
[![PyPI - Status](https://img.shields.io/pypi/status/emcd-agents)](https://pypi.org/project/emcd-agents/)
[![Tests Status](https://github.com/emcd/python-agentsmgr/actions/workflows/tester.yaml/badge.svg?branch=master&event=push)](https://github.com/emcd/python-agentsmgr/actions/workflows/tester.yaml)
[![Code Coverage Percentage](https://emcd.github.io/python-agentsmgr/coverage.svg)](https://github.com/emcd/python-agentsmgr/actions/workflows/tester.yaml)
[![Project License](https://img.shields.io/github/license/emcd/python-agentsmgr)](https://github.com/emcd/python-agentsmgr/blob/master/LICENSE.txt)
[![Python Versions](https://img.shields.io/pypi/pyversions/emcd-agents)](https://pypi.org/project/emcd-agents/)

🤖 **Command-line tool for generating and populating AI coding agent configurations from structured sources.**

`agentsmgr` populates the configuration files that AI coding tools read — commands, agents, skills, and static resources, plus the symlinks that expose them — from version-controlled sources, into either a project checkout or per-user locations. The Copier template and distribution content it populates from live in [agents-common](https://github.com/emcd/agents-common).

## Key Features ⭐

- **One source, every machine** — generate the same agent setup from a versioned git or local source instead of copying configuration by hand.
- **Preview before writing** — `--simulate` reports what would be generated and leaves the target unchanged.
- **Project and per-user targets** — populate a single project or your per-user configuration, with symlinks and ignore entries managed for you.
- **Several coding tools** — Claude, Opencode, and Codex configurations populated from the same source.

## Installation 📦

### Method: Download Standalone Executable

Download the latest standalone executable for your platform from [GitHub
Releases](https://github.com/emcd/python-agentsmgr/releases). These
executables have no dependencies and work out of the box.

### Method: Install Executable Script

Install via the [uv](https://github.com/astral-sh/uv/blob/main/README.md)
`tool` command:

```sh
uv tool install emcd-agents
```

or, run directly with [uvx](https://github.com/astral-sh/uv/blob/main/README.md):

```sh
uvx --from emcd-agents agentsmgr
```

Or, install via [pipx](https://pipx.pypa.io/stable/how-to/install-pipx.html):

```sh
pipx install emcd-agents
```

### Method: Install Python Package

Install via [uv](https://github.com/astral-sh/uv/blob/main/README.md) `pip`
command:

```sh
uv pip install emcd-agents
```

Or, install via `pip`:

```sh
pip install emcd-agents
```

## Usage 💡

First apply the [agents-common](https://github.com/emcd/agents-common) Copier template to your project, then run `agentsmgr populate` from the configured project root. Populate a project from the agents-common distribution over git:

```sh
agentsmgr populate project github:emcd/agents-common@master#distribution
```

From a local agents-common checkout, point populate at its `distribution/` directory, where the per-project content lives:

```sh
agentsmgr populate project path/to/agents-common/distribution
```

Preview a population while leaving the target unchanged:

```sh
agentsmgr populate project --simulate github:emcd/agents-common@master#distribution
```

## Documentation 📚

- [Published documentation](https://emcd.github.io/python-agentsmgr/)
- [Changelog](https://github.com/emcd/python-agentsmgr/blob/master/documentation/changelog.rst)
- [agents-common](https://github.com/emcd/agents-common) — Copier template and distribution content

## Contribution 🤝

Contribution to this project is welcome! However, it must follow the [code of
conduct](https://emcd.github.io/documentation-common/v1/sphinx-html/common/conduct.html)
for the project.

Please file bug reports and feature requests in the [issue tracker](https://github.com/emcd/python-agentsmgr/issues) or submit [pull
requests](https://github.com/emcd/python-agentsmgr/pulls) to
improve the source code or documentation.

For development guidance and standards, please see the [development guide](https://emcd.github.io/python-agentsmgr/stable/sphinx-html/contribution.html#development).

## Additional Indicia

[![GitHub last commit](https://img.shields.io/github/last-commit/emcd/python-agentsmgr)](https://github.com/emcd/python-agentsmgr)
[![Copier](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/copier-org/copier/master/img/badge/badge-grayscale-inverted-border-orange.json)](https://github.com/copier-org/copier)
[![Hatch](https://img.shields.io/badge/%F0%9F%A5%9A-Hatch-4051b5.svg)](https://github.com/pypa/hatch)
[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit)](https://github.com/pre-commit/pre-commit)
[![Pyright](https://microsoft.github.io/pyright/img/pyright_badge.svg)](https://microsoft.github.io/pyright)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![PyPI - Implementation](https://img.shields.io/pypi/implementation/emcd-agents)](https://pypi.org/project/emcd-agents/)
[![PyPI - Wheel](https://img.shields.io/pypi/wheel/emcd-agents)](https://pypi.org/project/emcd-agents/)

## Other Projects by This Author 🌟

* [agentmux](https://github.com/emcd/agentmux/) ([agentmux](https://crates.io/crates/agentmux/) on crates.io)

  📡 Provides **relays for inter-agent communication** and a single pane of glass for managing multiple agent harness sessions.
* [cistella](https://github.com/emcd/cistella/) ([cistella](https://crates.io/crates/cistella/) on crates.io)

  🧺 A **sandboxing application** which **isolates agent sessions** via various technologies.
* [documentation-common](https://github.com/emcd/documentation-common/)

  📖 Canonical shared documentation guides linked by fleet templates.
* [nb-mcp-server](https://github.com/emcd/nb-mcp-server/) ([nb-mcp-server](https://crates.io/crates/nb-mcp-server/) on crates.io)

  📓 An MCP server for `nb` notebooks offering **LLM-friendly note-taking**.
* [python-accretive](https://github.com/emcd/python-accretive/) ([accretive](https://pypi.org/project/accretive/) on PyPI)

  🌌 A Python library package which provides **accretive data structures** - collections which can grow but never shrink.
* [python-classcore](https://github.com/emcd/python-classcore/) ([classcore](https://pypi.org/project/classcore/) on PyPI)

  🏭 A Python library package which provides **foundational class factories and decorators** for providing classes with attributes immutability and concealment and other custom behaviors.
* [python-detextive](https://github.com/emcd/python-detextive/) ([detextive](https://pypi.org/project/detextive/) on PyPI)

  🕵️ A Python library which provides consolidated text detection capabilities for reliable content analysis. Offers MIME type detection, character set detection, and line separator processing.
* [python-dynadoc](https://github.com/emcd/python-dynadoc/) ([dynadoc](https://pypi.org/project/dynadoc/) on PyPI)

  📝 A Python library package which bridges the gap between **rich annotations** and **automatic documentation generation** with configurable renderers and support for reusable fragments.
* [python-falsifier](https://github.com/emcd/python-falsifier/) ([falsifier](https://pypi.org/project/falsifier/) on PyPI)

  🎭 A very simple Python library package which provides a **base class for falsey objects** - objects that evaluate to `False` in boolean contexts.
* [python-frigid](https://github.com/emcd/python-frigid/) ([frigid](https://pypi.org/project/frigid/) on PyPI)

  🔒 A Python library package which provides **immutable data structures** - collections which cannot be modified after creation.
* [python-ictr](https://github.com/emcd/python-ictr/) ([ictr](https://pypi.org/project/ictr/) on PyPI)

  🪶 **Non-Intrusive Debugging** - A Python library which provides flavored traces, configuration hierarchies, customized outputs, and ready-made recipes for logging and debug printing.

# tag-based-releases

## Purpose

Enables lightweight, rapid `agentsmgr` package releases through tag-based
versioning without heavyweight release processes. Provides installable,
consistent package artifacts for downstream projects.

## Requirements

### Requirement: Tag-Based Release Distribution

The system SHALL publish the `agentsmgr` package through lightweight tag-based releases on this repository, independent of the `agents-common` template and distribution content tag line.

Priority: High

#### Scenario: Package tag scheme
- **WHEN** a package release is published
- **THEN** the release tag on this repository, with its leading `v` stripped, equals the package `__version__`
- **AND** the version continues the `emcd-agents` line without reset or rename

#### Scenario: Independence from content releases
- **WHEN** `agents-common` publishes template or distribution content
- **THEN** no package release is required
- **AND** when a package release is published, no template or content release is required

#### Scenario: Downstream CLI pinning
- **WHEN** a downstream project installs the CLI
- **THEN** it can pin a specific `emcd-agents` version from PyPI or the standalone executable for that release
- **AND** the distribution name and console script remain `emcd-agents` and `agentsmgr`

#### Scenario: Rollback capability
- **WHEN** an issue is found with a CLI release
- **THEN** downstream projects can return to a previous `emcd-agents` release
- **AND** releases published before the split remain installable

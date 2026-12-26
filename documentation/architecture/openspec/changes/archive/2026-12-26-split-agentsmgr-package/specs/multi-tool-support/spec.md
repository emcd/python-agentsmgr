## REMOVED Requirements

### Requirement: Multi-Tool Skill Distribution

**Reason**: The skill-distribution lifecycle is owned by the `agents-common` content repository; this repository owns the generation engine.

**Migration**: The requirement remains in the `agents-common` `multi-tool-support` spec, where the distributed skills live.

## MODIFIED Requirements

### Requirement: Multi-Tool Content Generation

The system SHALL support extensible content generation for multiple AI tools
without restructuring existing data sources when new tools are added.

#### Scenario: Adding a tool or item type
- **WHEN** a new AI tool or item type is added
- **THEN** only a new renderer or item-type registration and its templates are added
- **AND** existing renderers, item types, and source layouts remain valid
- **AND** existing output layouts are unchanged

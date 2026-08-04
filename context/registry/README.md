# CAMEAL Context Definition Registry

## Overview

The CAMEAL Context Definition Registry is the authoritative registry
for defining, managing, and governing context dimensions used across
the CAMEAL ecosystem.

It provides machine-readable definitions for how CAMEAL understands
and represents the conditions surrounding data, evidence, knowledge,
decisions, and operational activities.

The registry does not execute context resolution or inference.
It provides the definitions, vocabularies, schemas, and rules consumed
by the Context Engine and other CAMEAL services.

---

# Purpose

The Context Definition Registry exists to:

- Define mandatory CAMEAL context dimensions.
- Maintain optional domain-specific context extensions.
- Standardize context terminology.
- Provide validation rules for context objects.
- Enable interoperability between CAMEAL components.

---

# Context Dimensions

## Core Dimensions

The following dimensions are mandatory across CAMEAL:

| Dimension | Description |
|---|---|
| Spatial | Geographic location, boundaries, and physical reference |
| Temporal | Time periods, events, trends, and validity periods |
| Jurisdictional | Laws, mandates, authority, and governance scope |
| Institutional | Organizations, actors, ownership, and responsibilities |
| Operational | Processes, workflows, capabilities, and execution context |

---

## Extension Dimensions

Optional dimensions activated based on domain requirements:

| Dimension | Description |
|---|---|
| Environmental | Climate, ecosystems, physical conditions |
| Socioeconomic | Livelihoods, demographics, economic conditions |
| Technological | Infrastructure, systems, digital maturity |
| Political | Political environment and policy context |
| Cultural | Cultural factors and practices |
| Demographic | Population characteristics |
| Legal | Regulatory and compliance context |
| Security | Threats, risks, and protection requirements |
| Infrastructure | Physical and digital infrastructure |

---

# Registry Structure

```text
registry/

├── core/
│   ├── spatial.yaml
│   ├── temporal.yaml
│   ├── jurisdictional.yaml
│   ├── institutional.yaml
│   └── operational.yaml
│
├── extensions/
│   ├── environmental.yaml
│   ├── socioeconomic.yaml
│   ├── technological.yaml
│   └── ...
│
└── custom/

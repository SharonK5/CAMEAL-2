# CAMEAL Repository Layer – Extension Guide

**Version:** 1.0.0  
**Status:** Extension Baseline  
**Owner:** CAMEAL Core Architecture Team  
**Last Updated:** 2026-07-21  

---

## 1. Overview

The CAMEAL Repository Layer is designed to be extensible across multiple dimensions:

- **New repositories** – add domain-specific collections (e.g., `WaterResourceRepository`).
- **New sectors** – adapt the layer for agriculture, climate, health, governance, etc.
- **Custom validators** – enforce sector-specific data quality rules.
- **Custom parsers** – ingest new file formats with sector-specific extraction logic.
- **Custom connectors** – integrate external data sources (APIs, databases, sensors).
- **Custom events** – emit domain-specific events for integration with other services.
- **Custom monitoring** – add repository-specific health checks and metrics.

This guide explains how to extend each part of the repository layer without modifying the core.

---

## 2. Extension Points

### 2.1 Adding a New Repository

**When to add:** You need to store and manage a new type of information not covered by existing repositories.

**Steps:**

1. **Create a new directory** under `repository/` (e.g., `water_repository/`).
2. **Define models** in `models.py` (inherit from `BaseEntity`).
3. **Implement the repository class** in `repository.py` (inherit from `Repository`).
4. **Implement CRUD and domain-specific methods**.
5. **Implement lifecycle methods** (`start`, `stop`, `health`).
6. **Emit events** on state changes.
7. **Add the repository to the factory** (`RepositoryFactory`).
8. **Write unit tests**.

**Example skeleton:**

```python
# repository/water_repository/models.py
from dataclasses import dataclass
from ..models import BaseEntity

@dataclass
class WaterResource(BaseEntity):
    name: str
    location: str
    type: str  # river, lake, dam, borehole
    capacity: float
    current_level: float

# repository/water_repository/repository.py
from ..base import Repository
from .models import WaterResource
from kernel.lifecycle import HealthStatus

class WaterRepository(Repository):
    def __init__(self, event_bus=None):
        self._event_bus = event_bus
        self._storage = {}
        self._initialized = False

    def start(self):
        self._initialized = True

    def stop(self):
        self._initialized = False

    def health(self):
        return HealthStatus.HEALTHY if self._initialized else HealthStatus.UNHEALTHY

    def store_water_resource(self, resource: WaterResource) -> str:
        self._storage[resource.id] = resource
        # emit event
        return resource.id

    def get_water_resource(self, id: str):
        return self._storage.get(id)
2.2 Adding a New Sector
When to add: You need to adapt the repository layer for a new domain (e.g., health, mobility, education).

Steps:

Create a sector package under sector/ (e.g., sector/health/).

Define a SectorConfig in config.py.

Implement validators in validators.py (if needed).

Implement parsers in parsers.py (if needed).

Define ontology in ontology.py (optional).

Define indicators in indicators.yaml or as Python constants.

Define assessment rules in assessment_rules.yaml.

Register the sector in the SectorRegistry during bootstrap.

Example:

python
Copy
Download
# sector/health/config.py
from repository.sector import SectorConfig

HEALTH_SECTOR = SectorConfig(
    name="health",
    description="Public health data and decision support",
    metadata_schema={
        "disease": {"type": "string", "required": True},
        "outbreak": {"type": "boolean"},
        "population": {"type": "number", "min": 0}
    },
    validators=["sector.health.validators.HealthValidator"],
    parsers={"csv": "sector.health.parsers.HealthCSVParser"},
    default_tags=["health", "public_health"],
    ontology="sector.health.ontology.HealthOntology",
    indicators=["incidence_rate", "mortality_rate", "coverage"],
    assessment_rules=["sector.health.rules.outbreak_risk"]
)
Register:

python
Copy
Download
from repository.sector_registry import SectorRegistry
from sector.health.config import HEALTH_SECTOR

SectorRegistry.register(HEALTH_SECTOR)
2.3 Adding Custom Validators
When to add: You need sector‑specific validation for metadata or content.

Steps:

Create a validator class that implements validate_document() and/or validate_dataset().

Reference it in the sector config under validators.

Example:

python
Copy
Download
# sector/health/validators.py
from repository.exceptions import ValidationError

class HealthValidator:
    def validate_document(self, data, filename, file_format):
        # Check that disease metadata is present
        # Check population data
        pass

    def validate_dataset(self, data, name, schema):
        # Ensure required columns exist
        pass
2.4 Adding Custom Parsers
When to add: You need to parse a new file format or parse existing format with sector‑specific logic.

Steps:

Create a parser class with a parse(data) method that returns a dict of extracted fields.

Reference it in the sector config under parsers.

Example:

python
Copy
Download
# sector/health/parsers.py
class HealthCSVParser:
    def parse(self, data: bytes) -> dict:
        # Parse CSV with health-specific columns
        return {"disease": "...", "incidence": 123}
2.5 Adding Custom Connectors
When to add: You need to ingest data from external sources (APIs, databases, sensors).

Steps:

Create a connector class under raw_repository/connectors/ or in a sector package.

Implement fetch() and ingest() methods.

Use the connector in a scheduled job or workflow.

Example:

python
Copy
Download
# repository/raw_repository/connectors/api_connector.py
class APIConnector:
    def __init__(self, base_url, auth_token):
        self._base_url = base_url
        self._auth_token = auth_token

    def fetch(self, endpoint, params=None):
        response = requests.get(f"{self._base_url}/{endpoint}", headers={"Authorization": self._auth_token})
        return response.json()
2.6 Adding Custom Events
When to add: You need to emit domain‑specific events for integration.

Steps:

Define a new event class inheriting from RepositoryEvent.

Emit it in the repository method after the state change.

Example:

python
Copy
Download
# repository/events/water_events.py
from dataclasses import dataclass
from .repository_events import RepositoryEvent

@dataclass
class WaterResourceCreated(RepositoryEvent):
    repository_name: str = "water"
    event_type: str = "created"

# In WaterRepository:
self._event_bus.publish(WaterResourceCreated(entity_id=resource.id, payload={"name": resource.name}))
2.7 Adding Custom Monitoring
When to add: You need repository‑specific health metrics.

Steps:

Extend the health check in the repository's health() method.

Add custom metrics to the monitoring/metrics.py or in a separate module.

Example:

python
Copy
Download
def health(self):
    if not self._initialized:
        return HealthStatus.UNHEALTHY
    # Check connectivity to external data source
    try:
        self._connector.ping()
        return HealthStatus.HEALTHY
    except Exception:
        return HealthStatus.UNHEALTHY
3. Implementation Guidelines
3.1 Do Not Modify Core Repositories
Extensions should not require changes to the core repositories (base.py, models.py, etc.). If you find yourself needing to change the core, consider whether:

You are adding a new repository (add it as a separate module).

You are adding a new sector (use SectorConfig).

You are adding a new capability that belongs in a separate service (not in the repository layer).

3.2 Use the Sector Registry
Always register sector configurations so they can be discovered and used by the repositories.

3.3 Test Extensions Thoroughly
Unit tests for validators, parsers, and connectors.

Integration tests for the full flow with the new repository or sector.

3.4 Document Extensions
Update the repository README or add a sector-specific README.

Add examples to the examples/ directory.

4. Testing Extensions
4.1 Testing a New Repository
python
Copy
Download
import pytest
from unittest.mock import Mock
from repository.water_repository import WaterRepository

def test_water_repository():
    repo = WaterRepository(event_bus=Mock())
    repo.start()
    resource = WaterResource(id="w1", name="River", location="Kakamega", type="river", capacity=1000, current_level=800)
    repo.store_water_resource(resource)
    assert repo.get_water_resource("w1") is resource
    assert repo.health() == HealthStatus.HEALTHY
4.2 Testing a New Sector
python
Copy
Download
from repository.sector import SectorConfig
from repository.sector_registry import SectorRegistry

def test_health_sector():
    config = SectorConfig(name="health", metadata_schema={"disease": {"type": "string", "required": True}})
    SectorRegistry.register(config)
    assert SectorRegistry.get("health") is config
5. Example: Adding a Health Sector
This example shows how to add a complete health sector.

Step 1: Create sector directory

text
Copy
Download
sector/health/
├── __init__.py
├── config.py
├── validators.py
├── parsers.py
├── ontology.py
├── indicators.yaml
└── assessment_rules.yaml
Step 2: Define config

python
Copy
Download
# sector/health/config.py
from repository.sector import SectorConfig

HEALTH_SECTOR = SectorConfig(
    name="health",
    description="Public health data and decision support",
    metadata_schema={
        "disease": {"type": "string", "required": True},
        "outbreak": {"type": "boolean"},
        "population": {"type": "number", "min": 0}
    },
    validators=["sector.health.validators.HealthValidator"],
    parsers={"csv": "sector.health.parsers.HealthCSVParser"},
    default_tags=["health", "public_health"],
    ontology="sector.health.ontology.HealthOntology",
    indicators=["incidence_rate", "mortality_rate", "coverage"],
    assessment_rules=["sector.health.rules.outbreak_risk"]
)
Step 3: Register during bootstrap

python
Copy
Download
from repository.sector_registry import SectorRegistry
from sector.health.config import HEALTH_SECTOR

SectorRegistry.register(HEALTH_SECTOR)
Step 4: Use repositories with the health sector

python
Copy
Download
factory = RepositoryFactory(storage_provider, event_bus)
raw_repo = factory.create_raw_repository(sector=SectorRegistry.get("health"))
Step 5: Ingest health data

python
Copy
Download
doc_id = raw_repo.ingest_document(
    data=b"...",
    filename="outbreak_report.csv",
    source_type=SourceType.DATASET,
    file_format=FileFormat.CSV,
    metadata={"disease": "cholera", "population": 500000},
    tags=["outbreak"]
)
6. Summary
Extension Type	Where to Add
New repository	repository/ directory
New sector	sector/ directory
Custom validator	Sector package, referenced in SectorConfig
Custom parser	Sector package, referenced in SectorConfig
Custom connector	raw_repository/connectors/ or sector package
Custom event	repository/events/ or sector package
Custom monitoring	Repository health() method or monitoring/ module
The repository layer is designed to be extended without modifying the core. By following this guide, developers can add new sectors, new data types, and new capabilities while preserving the architectural integrity of CAMEAL.

7. Related Documents
ARCHITECTURE.md – System architecture

DESIGN.md – Design decisions and patterns

API.md – Public API reference

EXECUTION_FLOW.md – End‑to‑end flow

text
Copy
Download

---

This completes the documentation set for the repository layer. All five documents are now frozen:

1. `README.md` – Overview
2. `ARCHITECTURE.md` – What exists and how it fits
3. `DESIGN.md` – Why it was designed that way
4. `API.md` – Public interface
5. `EXECUTION_FLOW.md` – End‑to‑end walkthrough
6. `EXTENSION_GUIDE.md` – How to extend

With these, the repository layer is fully specified and ready for implementation.

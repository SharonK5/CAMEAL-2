import sys, logging
from pathlib import Path
from unittest.mock import Mock
from uuid import UUID
sys.path.insert(0, str(Path(__file__).parent))

from knowledge.ports.event.event_runtime_port import EventRuntimePort
from knowledge.ports.provenance.provenance_port import ProvenancePort
from knowledge.test_planes import InMemoryEventPort, InMemoryProvenancePort, InMemoryMemoryPort
from knowledge.observation.climate_observer import ClimateObserver
from knowledge.observation.observation_registry.registry import ObservationRegistry
from knowledge.reality import RealityRegistry
from knowledge.reality import RealityInterpreter
from knowledge.evidence.models import Evidence   # if not existing, create a minimal Evidence stub
from knowledge.core.types import ContextEnvelope, SpatialContext, TemporalContext
from knowledge.ports.baseline_evidence_repository_port import BaselineEvidenceRepositoryPort

logging.basicConfig(level=logging.INFO)

def main():
    print("="*60)
    print("🌍 PLANE 5 TEST: Observation → Reality (Constitutional v2.0.0)")
    context = ContextEnvelope(spatial=SpatialContext(location="Nairobi", region="Nairobi Region"),
                              temporal=TemporalContext(season="dry"))
    # Mock evidence
    baseline_evidence = Evidence(id=UUID("12345678-1234-5678-1234-567812345678"),
                                 value={"mean": 25.0, "std": 3.0},
                                 context=context,
                                 status="trusted")
    mock_repo = Mock(spec=BaselineEvidenceRepositoryPort)
    mock_repo.get_historical_normals.return_value = baseline_evidence

    event_bus = InMemoryEventPort()
    provenance = InMemoryProvenancePort()
    obs_registry = ObservationRegistry()
    reality_registry = RealityRegistry()

    interpreter = RealityInterpreter(event_bus, provenance, reality_registry, mock_repo)
    observer = ClimateObserver(event_bus, provenance, obs_registry)

    obs_id = observer.observe(location="Nairobi", region="Nairobi Region",
                              temperature_c=35.0, rainfall_mm=10.0, provider="test")
    print(f"Observation: {obs_id}")
    realities = reality_registry.list()
    print(f"Realities: {len(realities)}")
    for r in realities:
        print(f"  {r.id} | {r.domain} | {r.phenomenon} | {r.lifecycle}")

if __name__ == "__main__":
    main()

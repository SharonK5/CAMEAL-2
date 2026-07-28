# repository/data_memory/evidence_repository/tests/test_evidence_repository.py
import pytest
from unittest.mock import Mock

from repository.asset_repository.legacy.evidence_repository import EvidenceRepository
from repository.asset_repository.legacy.evidence_repository.models import EvidenceObject, EvidenceClaim
from repository.asset_repository.legacy.exceptions import ValidationError, DuplicateEntityError
from repository.asset_repository.legacy.models import HealthStatus


class TestEvidenceRepository:
    @pytest.fixture
    def repo(self):
        return EvidenceRepository(event_bus=Mock())

    def test_start_stop(self, repo):
        repo.start()
        assert repo._initialized is True
        assert repo.health() == HealthStatus.HEALTHY
        repo.stop()
        assert repo._initialized is False

    def test_store_evidence(self, repo):
        claim = EvidenceClaim(
            claim="Rainfall variability affects maize yield",
            confidence=0.87,
            source_id="src123",
            source_type="document",
        )
        evidence = EvidenceObject(
            id="ev1",
            title="Maize and Rainfall",
            claims=[claim],
            source="Climate Dataset",
            domain="agriculture",
        )
        ev_id = repo.store_evidence(evidence)
        assert ev_id == "ev1"
        retrieved = repo.get_evidence("ev1")
        assert retrieved is evidence

    def test_store_duplicate(self, repo):
        claim = EvidenceClaim(
            claim="Test claim",
            confidence=0.9,
            source_id="src",
            source_type="document",
        )
        evidence = EvidenceObject(
            id="ev1",
            title="Test",
            claims=[claim],
            source="Test",
        )
        repo.store_evidence(evidence)
        with pytest.raises(DuplicateEntityError):
            repo.store_evidence(evidence)

    def test_validate_evidence(self, repo):
        claim = EvidenceClaim(
            claim="Test claim",
            confidence=0.9,
            source_id="src",
            source_type="document",
        )
        evidence = EvidenceObject(
            id="ev1",
            title="Test",
            claims=[claim],
            source="Test",
        )
        repo.store_evidence(evidence)
        repo.validate_evidence("ev1", "validator_test")
        retrieved = repo.get_evidence("ev1")
        assert retrieved.validated is True
        assert retrieved.validator == "validator_test"

    def test_query_evidence(self, repo):
        claim1 = EvidenceClaim(
            claim="Rainfall variability affects maize yield",
            confidence=0.87,
            source_id="src1",
            source_type="document",
        )
        claim2 = EvidenceClaim(
            claim="Temperature affects rice yield",
            confidence=0.82,
            source_id="src2",
            source_type="document",
        )
        repo.store_evidence(
            EvidenceObject(
                id="ev1",
                title="Maize and Rainfall",
                claims=[claim1],
                source="Climate Dataset",
                domain="agriculture",
            )
        )
        repo.store_evidence(
            EvidenceObject(
                id="ev2",
                title="Rice and Temperature",
                claims=[claim2],
                source="Climate Dataset",
                domain="agriculture",
            )
        )
        results = repo.query_evidence("rainfall")
        assert len(results) == 1
        assert results[0].id == "ev1"

        results = repo.query_evidence("temperature")
        assert len(results) == 1
        assert results[0].id == "ev2"

        results = repo.query_evidence("", filters={"domain": "agriculture"})
        assert len(results) == 2

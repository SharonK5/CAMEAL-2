import pytest
from uuid import UUID
from datetime import datetime

from knowledge.foundation.core import Entity, KnowledgeObject, KnowledgeType, KnowledgeStatus
from knowledge.foundation.epistemic_state import EpistemicState, Confidence, UncertaintyProfile
from knowledge.foundation.lifecycle import LifecycleState
from knowledge.foundation.metadata import Metadata, Classification
from knowledge.foundation.identity import Identity


class TestEntity:
    def test_entity_creation(self):
        entity = Entity(namespace="test", tenant_id="tenant1")
        assert entity.id is not None
        assert isinstance(entity.id, UUID)
        assert entity.namespace == "test"
        assert entity.tenant_id == "tenant1"
        assert entity.lifecycle_state == LifecycleState.DRAFT
        assert entity.epistemic_state == EpistemicState.UNKNOWN
        assert entity.version == 1
        assert entity.created_at is not None
        assert entity.updated_at is not None

    def test_entity_touch(self):
        entity = Entity(namespace="test")
        old_updated = entity.updated_at
        entity.touch()
        assert entity.updated_at > old_updated
        assert entity.version == 2


class TestKnowledgeObject:
    def test_knowledge_object_creation(self):
        metadata = Metadata(
            provenance={"source": "test"},
            ownership={"tenant": "tenant1"},
            timestamps={"created": datetime.now()},
            classification=Classification.INTERNAL
        )
        ko = KnowledgeObject(
            namespace="test",
            provenance={"source": "test"},
            metadata=metadata,
            epistemic_state=EpistemicState.HYPOTHESIS,
            confidence=0.2,
            knowledge_type=KnowledgeType.HYPOTHESIS,
            knowledge_status=KnowledgeStatus.DRAFT
        )
        assert ko.epistemic_state == EpistemicState.HYPOTHESIS
        assert ko.confidence == 0.2
        assert ko.knowledge_type == KnowledgeType.HYPOTHESIS
        assert ko.knowledge_status == KnowledgeStatus.DRAFT
        assert len(ko.evidence) == 0
        assert ko.provenance == {"source": "test"}

    def test_epistemic_transition(self):
        metadata = Metadata(
            provenance={"source": "test"},
            ownership={"tenant": "t1"},
            timestamps={"created": datetime.now()},
            classification=Classification.INTERNAL
        )
        ko = KnowledgeObject(
            namespace="test",
            provenance={},
            metadata=metadata,
            epistemic_state=EpistemicState.HYPOTHESIS,
            confidence=0.1
        )
        # Transition to SUPPORTED (allowed)
        ko.transition_epistemic_state(EpistemicState.SUPPORTED, 0.4, "actor")
        assert ko.epistemic_state == EpistemicState.SUPPORTED
        assert ko.confidence == 0.4

        # Transition to VERIFIED (allowed from SUPPORTED)
        ko.transition_epistemic_state(EpistemicState.VERIFIED, 0.7, "actor")
        assert ko.epistemic_state == EpistemicState.VERIFIED

        # Invalid transition (from VERIFIED to HYPOTHESIS is not allowed)
        with pytest.raises(ValueError):
            ko.transition_epistemic_state(EpistemicState.HYPOTHESIS, 0.1, "actor")


class TestEpistemicState:
    def test_enum_values(self):
        assert EpistemicState.UNKNOWN.value == "UNKNOWN"
        assert EpistemicState.INVALIDATED.value == "INVALIDATED"
        assert EpistemicState.ESTABLISHED.maturity_level() == 4
        assert EpistemicState.INVALIDATED.maturity_level() == 5

    def test_confidence_range(self):
        min_c, max_c = EpistemicState.confidence_range(EpistemicState.VERIFIED)
        assert min_c == 0.6
        assert max_c == 0.8

    def test_can_transition_to(self):
        # From HYPOTHESIS to SUPPORTED is allowed
        assert EpistemicState.HYPOTHESIS.can_transition_to(EpistemicState.SUPPORTED) is True
        # From VERIFIED to HYPOTHESIS is not allowed (structural)
        assert EpistemicState.VERIFIED.can_transition_to(EpistemicState.HYPOTHESIS) is False


class TestConfidence:
    def test_confidence_validation(self):
        c = Confidence(value=0.5)
        assert c.value == 0.5
        with pytest.raises(ValueError):
            Confidence(value=1.5)

    def test_strengthen_weaken(self):
        c = Confidence(0.5)
        c2 = c.strengthen(0.2)
        assert c2.value == 0.7
        c3 = c2.weaken(0.3)
        assert c3.value == pytest.approx(0.4)

    def test_validate_for_state(self):
        c = Confidence(0.75)
        assert c.validate_for_state(EpistemicState.VERIFIED) is True   # 0.6-0.8
        assert c.validate_for_state(EpistemicState.HYPOTHESIS) is False  # 0.0-0.3


class TestUncertaintyProfile:
    def test_from_confidence(self):
        u = UncertaintyProfile.from_confidence(0.8)
        assert u.value == pytest.approx(0.2)

    def test_combine(self):
        u1 = UncertaintyProfile(0.2)
        u2 = UncertaintyProfile(0.4)
        combined = u1.combine(u2, method="average")
        assert combined.value == pytest.approx(0.3)


class TestIdentity:
    def test_identity_generation(self):
        ident = Identity.generate("test")
        assert ident.namespace == "test"
        assert isinstance(ident.uuid, UUID)

    def test_identity_deterministic(self):
        ident1 = Identity.deterministic("test", "name1")
        ident2 = Identity.deterministic("test", "name1")
        assert ident1.uuid == ident2.uuid
        assert str(ident1) == str(ident2)

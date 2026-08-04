# repository/intelligence_memory/graph_repository/validators.py
from ...foundation.exceptions import ValidationError


class GraphValidator:
    @staticmethod
    def validate_node(node: "GraphNode") -> None:
        if not node.label:
            raise ValidationError("Node label is required")
        if not node.type:
            raise ValidationError("Node type is required")

    @staticmethod
    def validate_edge(edge: "GraphEdge") -> None:
        if not edge.source_id:
            raise ValidationError("Source ID is required")
        if not edge.target_id:
            raise ValidationError("Target ID is required")
        if not edge.relationship:
            raise ValidationError("Relationship is required")
        if edge.source_id == edge.target_id:
            raise ValidationError("Self-loops are not allowed")

    @staticmethod
    def validate_ontology(ontology: "Ontology") -> None:
        if not ontology.name:
            raise ValidationError("Ontology name is required")
        if not ontology.domain:
            raise ValidationError("Domain is required")

    @staticmethod
    def validate_causal_model(model: "CausalModel") -> None:
        if not model.name:
            raise ValidationError("Causal model name is required")
        if not model.domain:
            raise ValidationError("Domain is required")

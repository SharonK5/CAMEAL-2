from . import (
    SymbolicReasoningStage,
    OntologyReasoningStage,
    GraphReasoningStage,
    MLReasoningStage,
    LLMReasoningStage,
)


def register(stage_registry):

    stages = [

        SymbolicReasoningStage(),

        OntologyReasoningStage(),

        GraphReasoningStage(),

        MLReasoningStage(),

        LLMReasoningStage(),

    ]


    for stage in stages:
        stage_registry.register(stage)

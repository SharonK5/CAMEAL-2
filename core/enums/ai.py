"""
Canonical AI enumerations.

Only stable architectural concepts belong here.

Provider names, model names, deployment
configurations, thresholds and policies belong
in external registries.
"""

from enum import Enum


class AIModelType(str, Enum):
    """
    Capability category of an AI model.
    """

    CLASSIFIER = "classifier"
    REGRESSOR = "regressor"

    GENERATIVE = "generative"

    EMBEDDING = "embedding"

    RANKER = "ranker"

    DETECTOR = "detector"

    FORECASTER = "forecaster"

    CLUSTERER = "clusterer"

    OCR = "ocr"

    SPEECH = "speech"

    VISION = "vision"

    MULTIMODAL = "multimodal"

    AGENT = "agent"



class AITaskType(str, Enum):
    """
    AI task ontology.
    """

    CLASSIFICATION = "classification"

    EXTRACTION = "extraction"

    ENTITY_RECOGNITION = "entity_recognition"

    QUESTION_ANSWERING = "question_answering"

    RETRIEVAL = "retrieval"

    EMBEDDING_GENERATION = "embedding_generation"

    SUMMARIZATION = "summarization"

    TRANSLATION = "translation"

    FORECASTING = "forecasting"

    ANOMALY_DETECTION = "anomaly_detection"



class AIExecutionMode(str, Enum):
    """
    Runtime execution mode.
    """

    SYNCHRONOUS = "synchronous"

    ASYNCHRONOUS = "asynchronous"

    BATCH = "batch"

    STREAMING = "streaming"

    REALTIME = "realtime"



class AIOutputType(str, Enum):
    """
    Output semantic types.
    """

    PREDICTION = "prediction"

    CLASSIFICATION = "classification"

    EMBEDDING = "embedding"

    GENERATED_TEXT = "generated_text"

    STRUCTURED_DATA = "structured_data"

    SCORE = "score"

    RANKING = "ranking"

    DECISION_SUPPORT = "decision_support"



class AIModelLifecycle(str, Enum):
    """
    Model lifecycle state.
    """

    REGISTERED = "registered"

    TRAINING = "training"

    VALIDATION = "validation"

    APPROVED = "approved"

    DEPLOYED = "deployed"

    MONITORING = "monitoring"

    RETIRED = "retired"

    ARCHIVED = "archived"



class AIArtifactFormat(str, Enum):
    """
    Model serialization formats.
    """

    ONNX = "onnx"

    TENSORFLOW = "tensorflow"

    PYTORCH = "pytorch"

    TORCHSCRIPT = "torchscript"

    GGUF = "gguf"

    SAFETENSORS = "safetensors"

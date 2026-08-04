# ingestion/tests/unit/test_stages.py
from ingestion.stages import AcquisitionStage
from ingestion.runtime import ExecutionContext
from ingestion.models import IngestionRequest

def test_acquisition(tmp_path):
    test_file = tmp_path / "test.txt"
    test_file.write_text("Hello world")
    request = IngestionRequest(source_uri=f"file://{test_file}", source_type="file")
    context = ExecutionContext(request)
    stage = AcquisitionStage()
    context = stage.process(context)
    assert context.document is not None
    assert context.document.raw_bytes == b"Hello world"

# ai_core/test_pipeline.py

import os
import tempfile
from unittest.mock import patch

from ai_core.pipeline import AIPipeline


MOCK_RESPONSE = "Mocked LLM Output"


@patch("ai_core.llm.inference.generate_response", return_value=MOCK_RESPONSE)
def test_pipeline_full_flow(mock_llm):

    with tempfile.TemporaryDirectory() as temp_dir:

        # Create fake Python file
        file_path = os.path.join(temp_dir, "main.py")
        with open(file_path, "w") as f:
            f.write("def hello():\n    return 'world'")

        # Create fake requirements.txt
        req_path = os.path.join(temp_dir, "requirements.txt")
        with open(req_path, "w") as f:
            f.write("fastapi\nuvicorn")

        pipeline = AIPipeline(temp_dir)

        parse_result = pipeline.parse_project()
        assert parse_result["files_parsed"] > 0

        deps = pipeline.extract_dependencies()
        assert "fastapi" in deps

        pipeline.build_rag_index()

        review = pipeline.review_project()
        assert "review_summary" in review

        architecture = pipeline.generate_architecture()
        assert "architecture_plan" in architecture

        docs = pipeline.generate_documentation()
        assert "documentation" in docs
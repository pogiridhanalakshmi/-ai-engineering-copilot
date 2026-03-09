# tests/integration/test_full_flow.py

import os
import tempfile
import pytest
from unittest.mock import patch

from ai_core.pipeline import AIPipeline


MOCK_LLM_OUTPUT = "Integration Test Mocked LLM Output"


@pytest.mark.integration
@patch("ai_core.llm.inference.generate_response", return_value=MOCK_LLM_OUTPUT)
def test_full_pipeline_flow(mock_llm):

    with tempfile.TemporaryDirectory() as temp_dir:

        # -----------------------------
        # Create fake Python file
        # -----------------------------
        python_file = os.path.join(temp_dir, "app.py")
        with open(python_file, "w") as f:
            f.write("""
import fastapi

class MyApp:
    def run(self):
        return "running"
""")

        # -----------------------------
        # Create requirements.txt
        # -----------------------------
        requirements_file = os.path.join(temp_dir, "requirements.txt")
        with open(requirements_file, "w") as f:
            f.write("fastapi\nuvicorn\n")

        # -----------------------------
        # Initialize pipeline
        # -----------------------------
        pipeline = AIPipeline(temp_dir)

        # STEP 1: Parse
        parse_result = pipeline.parse_project()
        assert parse_result["files_parsed"] >= 1
        assert parse_result["python_files_analyzed"] >= 1

        # STEP 2: Dependencies
        dependencies = pipeline.extract_dependencies()
        assert "fastapi" in dependencies

        # STEP 3: RAG Index
        rag_status = pipeline.build_rag_index()
        assert rag_status["status"] == "RAG index built"

        # STEP 4: Review
        review = pipeline.review_project()
        assert "review_summary" in review
        assert review["review_summary"] == MOCK_LLM_OUTPUT

        # STEP 5: Architecture
        architecture = pipeline.generate_architecture()
        assert "architecture_plan" in architecture

        # STEP 6: Documentation
        docs = pipeline.generate_documentation()
        assert "documentation" in docs

        # STEP 7: DevOps
        devops = pipeline.generate_devops_plan()
        assert "devops_plan" in devops
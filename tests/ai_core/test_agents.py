# ai_core/test_agents.py

import pytest
from unittest.mock import patch

from ai_core.agents.review_agent import ReviewAgent
from ai_core.agents.architecture_agent import ArchitectureAgent
from ai_core.agents.documentation_agent import DocumentationAgent
from ai_core.agents.refactor_agent import RefactorAgent
from ai_core.agents.devops_agent import DevOpsAgent


MOCK_RESPONSE = "Mocked LLM Response"


@patch("ai_core.llm.inference.generate_response", return_value=MOCK_RESPONSE)
def test_review_agent(mock_llm):
    agent = ReviewAgent()
    result = agent.review_code("print('hello')")
    assert "review_summary" in result
    assert result["review_summary"] == MOCK_RESPONSE


@patch("ai_core.llm.inference.generate_response", return_value=MOCK_RESPONSE)
def test_architecture_agent(mock_llm):
    agent = ArchitectureAgent()
    result = agent.generate_architecture("Simple API project")
    assert "architecture_plan" in result


@patch("ai_core.llm.inference.generate_response", return_value=MOCK_RESPONSE)
def test_documentation_agent(mock_llm):
    agent = DocumentationAgent()
    result = agent.generate_documentation("Project structure info")
    assert "documentation" in result


@patch("ai_core.llm.inference.generate_response", return_value=MOCK_RESPONSE)
def test_refactor_agent(mock_llm):
    agent = RefactorAgent()
    result = agent.refactor_code("x=1")
    assert "refactored_code" in result


@patch("ai_core.llm.inference.generate_response", return_value=MOCK_RESPONSE)
def test_devops_agent(mock_llm):
    agent = DevOpsAgent()
    result = agent.generate_devops_plan("Deploy API")
    assert "devops_plan" in result
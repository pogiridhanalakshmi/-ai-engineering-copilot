# ai_core/agents/documentation_agent.py

from ai_core.llm.inference import generate_response


class DocumentationAgent:

    def generate_documentation(self, project_structure: str) -> dict:
        prompt = f"""
        You are a technical documentation expert.

        Generate:
        - Project overview
        - API documentation
        - Setup instructions
        - Folder structure explanation

        Project Structure:
        {project_structure}
        """

        response = generate_response(prompt)

        return {
            "documentation": response
        }
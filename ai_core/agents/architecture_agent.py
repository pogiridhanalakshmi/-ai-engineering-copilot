# ai_core/agents/architecture_agent.py

from ai_core.llm.inference import generate_response


class ArchitectureAgent:

    def generate_architecture(self, project_summary: str) -> dict:
        prompt = f"""
        You are a senior system architect.

        Analyze the following project description and generate:
        - Backend architecture
        - Frontend architecture
        - Database design
        - Caching strategy
        - Deployment strategy

        Project:
        {project_summary}
        """

        response = generate_response(prompt)

        return {
            "architecture_plan": response
        }
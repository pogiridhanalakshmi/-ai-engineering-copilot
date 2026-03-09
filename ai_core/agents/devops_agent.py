# ai_core/agents/devops_agent.py

from ai_core.llm.inference import generate_response


class DevOpsAgent:

    def generate_devops_plan(self, project_summary: str) -> dict:
        prompt = f"""
        You are a DevOps engineer.

        Generate:
        - Docker setup
        - CI/CD pipeline
        - Nginx config
        - Scaling strategy
        - Cloud deployment recommendation

        Project:
        {project_summary}
        """

        response = generate_response(prompt)

        return {
            "devops_plan": response
        }
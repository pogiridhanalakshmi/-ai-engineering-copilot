# ai_core/agents/refactor_agent.py

from ai_core.llm.inference import generate_response


class RefactorAgent:

    def refactor_code(self, code_snippet: str) -> dict:
        prompt = f"""
        You are a senior software engineer.

        Refactor the following code:
        - Improve readability
        - Improve performance
        - Improve modularity
        - Follow best practices

        Code:
        {code_snippet}
        """

        response = generate_response(prompt)

        return {
            "refactored_code": response
        }
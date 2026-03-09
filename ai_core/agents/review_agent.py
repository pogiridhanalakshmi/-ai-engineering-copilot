# ai_core/agents/review_agent.py

from ai_core.llm.inference import generate_response


class ReviewAgent:

    def review_code(self, code_snippet: str) -> dict:
        prompt = f"""
        You are a senior software engineer performing code review.

        Analyze the following code and identify:
        - Bugs
        - Security issues
        - Performance issues
        - Code smells
        - Suggested improvements

        Code:
        {code_snippet}
        """

        response = generate_response(prompt)

        return {
            "review_summary": response
        }
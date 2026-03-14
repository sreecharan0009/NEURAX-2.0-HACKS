from app.agents.base import BaseAgent
from app.prompts.templates import EMAIL_RESPONSE_SYSTEM


class EmailResponseAgent(BaseAgent):
    async def run(self, payload: dict) -> dict:
        user_prompt = (
            "Generate a personalized response email in subject/body format.\n"
            f"Input:\n{payload}"
        )
        generated = await self.llm_service.generate(EMAIL_RESPONSE_SYSTEM, user_prompt)
        return {"email": generated}

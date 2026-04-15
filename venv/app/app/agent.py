import os
from openai import OpenAI
from dotenv import load_dotenv
from prompts import SYSTEM_PROMPT

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class SocialMediaAgent:
    def __init__(self):
        self.system_prompt = SYSTEM_PROMPT

    def generate_post(self, topic, platform):
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": f"Create a {platform} post about: {topic}"}
            ]
        )

        return response.choices[0].message.content
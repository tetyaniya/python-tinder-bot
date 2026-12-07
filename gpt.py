from openai import AsyncOpenAI

# gpt-6-luna, gpt-6.1-terra
# Ці моделі НЕ підтримують max_tokens (лише max_completion_tokens) і temperature != 1.
MODEL = "gpt-6-luna"
TELEGRAM_MAX_LEN = 4096


class ChatGptService:
    client: AsyncOpenAI = None
    message_list: list = None

    def __init__(self, token):
        # асинхронний клієнт: не блокує бота, поки модель думає
        self.client = AsyncOpenAI(base_url="https://openai.javarush.com/v1", api_key=token)
        self.message_list = []

    async def send_message_list(self) -> str:
        completion = await self.client.chat.completions.create(
            model=MODEL,
            messages=self.message_list,
            max_completion_tokens=3000
        )
        content = completion.choices[0].message.content or ""
        self.message_list.append({"role": "assistant", "content": content})

        if not content.strip():
            # модель витратила весь ліміт на міркування або нічого не повернула
            return "ChatGPT не зміг сформувати відповідь. Спробуйте ще раз 🙏"
        return content[:TELEGRAM_MAX_LEN]

    def set_prompt(self, prompt_text: str) -> None:
        self.message_list.clear()
        self.message_list.append({"role": "system", "content": prompt_text})

    async def add_message(self, message_text: str) -> str:
        self.message_list.append({"role": "user", "content": message_text})
        return await self.send_message_list()

    async def send_question(self, prompt_text: str, message_text: str) -> str:
        self.message_list.clear()
        self.message_list.append({"role": "system", "content": prompt_text})
        self.message_list.append({"role": "user", "content": message_text})
        return await self.send_message_list()

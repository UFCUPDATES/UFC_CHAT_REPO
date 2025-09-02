import requests

class ChatGptEs:
    API_URL = "https://chatapi.anshppt19.workers.dev/?prompt="

    def ask_question(self, message: str) -> str:
        try:
            url = self.API_URL + requests.utils.quote(message)

            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            # API se reply field nikalna
            return data.get("reply", "❖ Error: API ne reply nahi diya.").strip()

        except Exception as e:
            return f"❖ I got an error: {str(e)}"


# Example run
chatbot_api = ChatGptEs()
print(chatbot_api.ask_question("Hello Taunu ❤️"))
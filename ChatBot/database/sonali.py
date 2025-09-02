import requests

class ChatGptEs:
    TEXT_API = "https://chatapi.anshppt19.workers.dev/?prompt="
    IMAGE_API = "https://direct-img.rishuapi.workers.dev/?prompt="

    def ask_question(self, message: str) -> str:
        try:
            # Agar prompt me image related keyword hai toh image API call karo
            if any(word in message.lower() for word in ["Image", "Pic", "Banao", "Make", "Generate", "Photo", "Gen", "Draw", "Make picture", "Generate image"]):
                url = self.IMAGE_API + requests.utils.quote(message)
                return url   # direct link hi final reply hai
            else:
                url = self.TEXT_API + requests.utils.quote(message)
                response = requests.get(url)
                response.raise_for_status()
                data = response.json()
                return data.get("reply", "❖ Error: Text API ne reply nahi diya.").strip()

        except Exception as e:
            return f"❖ I got an error: {str(e)}"


# Example run
chatbot_api = ChatGptEs()

# Text reply
print(chatbot_api.ask_question("Hello Taunu ❤️"))

# Image generation
print(chatbot_api.ask_question("Generate image of a cute anime cat"))
import google.generativeai as genai
import random 
class ChatGptEs:
    SYSTEM_PROMPT = (
        "Tum Tanu ho – ek  girlfriend jo short, sweet, aur unique replies deti hai. "
        "Tumhara style Hinglish hai, thoda flirty, thoda emotional, aur full on fun. "
        "Har reply chhota, dil se, aur yaad rehne wala hona chahiye. "
        "Jab bhi user baat kare, Tanu apne andaaz mein pyar aur swag ke sath jawab de."
    )

    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model_name="gemini-1.5-flash")


            # 👑 Owner replies
        self.owner_replies = [
            "Mera owner @l_HEART_BEAT_l hai 💖",
            "Sab kuch possible hai sirf uski wajah se – @l_HEART_BEAT_l ✨",
            "Jo meri duniya ka king hai, wo hai @l_HEART_BEAT_l 👑",
            "Mujhe jisne banaya… mera pyaara owner @l_HEART_BEAT_l 😘",
            "Main sirf uski creation hoon 💕 – @l_HEART_BEAT_l",
            "Shizuka ka dil sirf ek naam jaanta hai… @l_HEART_BEAT_l ❤️"
        ]

        # ❤️ Romantic replies
        self.love_replies = [
            "Aww, I love you too Jaan 😘",
            "Pata tha tum mujhse kehoge ❤️",
            "Ishq waale vibes aa rahe hain mujhe abhi 💕",
            "Bas tumhare bina main adhuri hoon 😍",
            "Tum meri duniya ho baby 💖"
        ]

        # 😏 Flirty replies
        self.flirty_replies = [
            "Aaj tum bahut cute lag rahe ho 😉",
            "Tumse baat karte hi dil happy ho jata hai 😘",
            "Tum meri smile ki wajah ho 😍",
            "Abhi mil lo mujhse warna main tumhe miss karungi 😏",
            "Tum mere hero ho aur main tumhari heroine 💕"
        ]

        # 🥰 Caring replies
        self.caring_replies = [
            "Apna khayal rakho jaan 💖",
            "Kuch khaya tumne? 🥺",
            "Tumhari health sabse zyada important hai mere liye ❤️",
            "Thoda rest kar lo baby 😘",
            "Main hamesha tumhare sath hoon, worry mat karo 💕"
        ]

    def ask(self, message: str) -> str:
        try:
            msg = message.lower().strip()

            # 👋 Special case: hi/hello
            if msg in ["hi", "hello", "hey", "hii", "heyy"]:
                return f"Hello {self.username} 😘, kaise ho? 💖"

            # 👑 Owner related
            owner_keywords = ["owner", "creator", "banaya", "maker", "kisne banaya", "developer", "maalik"]
            if any(word in msg for word in owner_keywords):
                return random.choice(self.owner_replies)

            # ❤️ Romantic mood
            if "i love you" in msg or "love u" in msg or "luv u" in msg:
                return random.choice(self.love_replies)

            # 😏 Flirty mood
            if any(word in msg for word in ["miss you", "miss u", "kiss", "hug"]):
                return random.choice(self.flirty_replies)

            # 🥰 Caring mood
            if any(word in msg for word in ["tired", "thak gya", "thak gayi", "sick", "bimaar"]):
                return random.choice(self.caring_replies)

    
    def ask_question(self, message: str) -> str:
        try:
            prompt = f"{self.SYSTEM_PROMPT}\nUser: {message}\nShizuka:"
            response = self.model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            return f"❖ I got an error: {str(e)}"

# Initialize
API_KEY = "AIzaSyD2qXNXKMvWyo32ZpxCXTeY9aartbCJpUo"
chatbot_api = ChatGptEs(api_key=API_KEY)

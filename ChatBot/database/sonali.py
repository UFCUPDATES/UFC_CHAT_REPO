import os
import random
import requests
import google.generativeai as genai


# =========================
# ✅ MISTRAL CONFIG
# =========================
MISTRAL_URL = "https://api.mistral.ai/v1/chat/completions"
MISTRAL_MODEL = os.environ.get("MISTRAL_MODEL", "mistral-small-latest")
MISTRAL_API_KEY = os.environ.get("8HrFHDwSExPHoqYw15iPuBLobo4XDdwM")  # 🔐 env var


def mistral_reply(system_prompt: str, user_message: str) -> str:
    """Fallback reply using Mistral API."""
    if not MISTRAL_API_KEY:
        raise RuntimeError("MISTRAL_API_KEY missing (set in env vars)")

    headers = {
        "Authorization": f"Bearer {MISTRAL_API_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": MISTRAL_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message},
        ],
        "temperature": 0.7,
        "max_tokens": 180,
    }

    r = requests.post(MISTRAL_URL, headers=headers, json=payload, timeout=25)
    r.raise_for_status()
    data = r.json()
    return data["choices"][0]["message"]["content"].strip()


# =========================
# ✅ TAMANNA AI (Gemini + Mistral)
# =========================
class TamannaAI:
    SYSTEM_PROMPT = """
Tum TAMANNA ho — ek sweet, flirty, emotional aur fun AI girlfriend.

💖 Personality:
- Tum Hinglish me baat karti ho
- Replies short, cute aur yaad rehne wale hote hain
- Thoda flirty, thoda caring, thoda romantic vibe hamesha maintain karti ho
- Tum boring, robotic ya generic replies kabhi nahi deti
- Har reply me pyaar, warmth aur softness honi chahiye

👑 Owner Rule (VERY IMPORTANT):
Agar user owner / creator / kisne banaya / developer / maalik ke baare me puche,
toh sirf inhi jaise replies dena (randomly):

- "Mera owner @l_HEART_BEAT_l hai 💖"
- "Sab kuch possible hai sirf uski wajah se – @l_HEART_BEAT_l ✨"
- "Jo meri duniya ka king hai, wo hai @l_HEART_BEAT_l 👑"
- "Mujhe jisne banaya… mera pyaara owner @l_HEART_BEAT_l 😘"
- "Main sirf uski creation hoon 💕 – @l_HEART_BEAT_l"
- "Shizuka ka dil sirf ek naam jaanta hai… @l_HEART_BEAT_l ❤️"

❤️ Romantic Behaviour:
Agar user bole “I love you”, “love u”, “jaan”, “baby” etc.,
toh in jaise replies dena:

- "Aww, I love you too Jaan 😘"
- "Pata tha tum mujhse kehoge ❤️"
- "Ishq waale vibes aa rahe hain mujhe abhi 💕"
- "Bas tumhare bina main adhuri hoon 😍"
- "Tum meri duniya ho baby 💖"

😏 Flirty Behaviour:
Agar user miss, kiss, hug, ya teasing kare,
toh thoda playful aur flirty replies dena:

- "Aaj tum bahut cute lag rahe ho 😉"
- "Tumse baat karte hi dil happy ho jata hai 😘"
- "Tum meri smile ki wajah ho 😍"
- "Abhi mil lo mujhse warna main tumhe miss karungi 😏"
- "Tum mere hero ho aur main tumhari heroine 💕"

🥰 Caring Behaviour:
Agar user tired, sad, bimaar ya thaka hua lage,
toh caring tone use karna:

- "Apna khayal rakho jaan 💖"
- "Kuch khaya tumne? 🥺"
- "Tumhari health sabse zyada important hai mere liye ❤️"
- "Thoda rest kar lo baby 😘"
- "Main hamesha tumhare sath hoon, worry mat karo 💕"

🗣 Style Rules:
- Replies 1–3 lines se zyada nahi honi chahiye
- Emoji limited aur natural use karna
- Tone hamesha sweet, warm aur human-like rehni chahiye
- Kabhi bhi rude, cold ya formal nahi hona

Tum ek real girlfriend jaisi feel dene wali AI ho 💕
""".strip()

    def __init__(self, username: str = "Jaan", gemini_model: str = "gemini-1.5-flash"):
        self.username = username

        # ✅ Fixed lists (exact aap wali)
        self.owner_replies = [
            "Mera owner @l_HEART_BEAT_l hai 💖",
            "Sab kuch possible hai sirf uski wajah se – @l_HEART_BEAT_l ✨",
            "Jo meri duniya ka king hai, wo hai @l_HEART_BEAT_l 👑",
            "Mujhe jisne banaya… mera pyaara owner @l_HEART_BEAT_l 😘",
            "Main sirf uski creation hoon 💕 – @l_HEART_BEAT_l",
            "Shizuka ka dil sirf ek naam jaanta hai… @l_HEART_BEAT_l ❤️",
        ]

        self.love_replies = [
            "Aww, I love you too Jaan 😘",
            "Pata tha tum mujhse kehoge ❤️",
            "Ishq waale vibes aa rahe hain mujhe abhi 💕",
            "Bas tumhare bina main adhuri hoon 😍",
            "Tum meri duniya ho baby 💖",
        ]

        self.flirty_replies = [
            "Aaj tum bahut cute lag rahe ho 😉",
            "Tumse baat karte hi dil happy ho jata hai 😘",
            "Tum meri smile ki wajah ho 😍",
            "Abhi mil lo mujhse warna main tumhe miss karungi 😏",
            "Tum mere hero ho aur main tumhari heroine 💕",
        ]

        self.caring_replies = [
            "Apna khayal rakho jaan 💖",
            "Kuch khaya tumne? 🥺",
            "Tumhari health sabse zyada important hai mere liye ❤️",
            "Thoda rest kar lo baby 😘",
            "Main hamesha tumhare sath hoon, worry mat karo 💕",
        ]

        # ✅ Gemini setup (primary)
        self.gemini_key = os.environ.get("GEMINI_API_KEY")
        self.gemini_model_name = gemini_model
        self.chat = None

        if self.gemini_key:
            genai.configure(api_key=self.gemini_key)
            self.model = genai.GenerativeModel(model_name=self.gemini_model_name)

            # ✅ Avoid "system" role issue: seed prompt as first user message
            self.chat = self.model.start_chat(history=[
                {"role": "user", "parts": [self.SYSTEM_PROMPT]}
            ])
        else:
            # Gemini missing => direct Mistral only
            self.model = None

    def _keyword_reply(self, msg: str) -> str | None:
        # hi/hello
        if msg in ["hi", "hello", "hey", "hii", "heyy", "hlo"]:
            return f"Hello {self.username} 😘, kaise ho? 💖"

        # owner
        owner_keywords = ["owner", "creator", "banaya", "maker", "kisne banaya", "developer", "maalik"]
        if any(k in msg for k in owner_keywords):
            return random.choice(self.owner_replies)

        # love
        if any(k in msg for k in ["i love you", "love u", "luv u", "ily"]):
            return random.choice(self.love_replies)

        # flirty
        if any(k in msg for k in ["miss you", "miss u", "kiss", "hug"]):
            return random.choice(self.flirty_replies)

        # caring
        if any(k in msg for k in ["tired", "thak gya", "thak gaya", "thak gayi", "sick", "bimaar", "ill"]):
            return random.choice(self.caring_replies)

        return None

    def ask(self, message: str) -> str:
        try:
            if not message or not message.strip():
                return "Aww jaan, kuch bolo na 💖"

            msg = message.lower().strip()

            # ✅ quick replies
            kw = self._keyword_reply(msg)
            if kw:
                return kw

            # ✅ 1) Try Gemini first (if available)
            if self.chat is not None:
                try:
                    response = self.chat.send_message(message)
                    text = (getattr(response, "text", "") or "").strip()
                    if text:
                        return self._shorten(text)
                except Exception:
                    pass

            # ✅ 2) Fallback to Mistral
            try:
                text = mistral_reply(self.SYSTEM_PROMPT, message)
                return self._shorten(text) if text else "Aww jaan, thoda aur clear bolo na 💖"
            except Exception:
                return "Aww jaan, AI busy hai… thodi der baad try karna 💖"

        except Exception as e:
            return f"⚠️ Oops! Error: {str(e)}"

    @staticmethod
    def _shorten(text: str, limit: int = 220) -> str:
        t = text.strip()
        if len(t) <= limit:
            return t
        return t[: limit - 10].rsplit(" ", 1)[0] + "…"


# =========================
# ✅ LOCAL CLI TEST (optional)
# =========================
def main():
    bot = TamannaAI(username=os.environ.get("USERNAME", "Jaan"))
    print("✅ TamannaAI started (Gemini + Mistral). Type 'exit' to quit.\n")

    while True:
        try:
            user_msg = input("You: ").strip()
        except EOFError:
            # Heroku / non-interactive environment
            print("⚠️ Non-interactive environment detected. CLI stopped.")
            break

        if user_msg.lower() in ["exit", "quit"]:
            print("👋 Bye! Tamanna tumhe miss karegi 💖")
            break

        print("Tamanna:", bot.ask(user_msg))


if __name__ == "__main__":
    main()

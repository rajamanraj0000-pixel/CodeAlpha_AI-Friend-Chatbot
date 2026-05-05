# 💬 AI Friend — Human-like Chatbot

An internship project built for **CodeAlpha**.  
A conversational AI chatbot that talks like a real human friend — not a boring assistant!

---

## ✨ Features

- 🧠 **Memory** — Remembers your name, interests & past chats
- 😊 **Mood detection** — Understands if you're sad, happy, stressed, tired
- 🕐 **Time-aware greetings** — Says good morning / evening based on time
- 💬 **Human-like responses** — Casual tone, slang, emojis, opinions
- ⌨️ **Typing effect** — Simulates real human typing
- 🎭 **Bot personality moods** — Cheerful, thoughtful, playful, chill
- 🔁 **Conversation history** — Remembers context within a session
- 📅 **Returning user detection** — Knows how long since you last chatted

---

## 🛠️ Requirements

- Python 3.8+
- Groq API key (free) — [console.groq.com](https://console.groq.com/)
- Internet connection

---

## ⚙️ Installation

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/ai-friend-chatbot.git
cd ai-friend-chatbot
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up your API key
```bash
# Copy the example config file
copy config.example.py config.py       # Windows
cp config.example.py config.py         # Mac/Linux
```

Then open `config.py` and paste your Groq API key:
```python
GROQ_API_KEY = "your_actual_key_here"
```

### 4. Run the chatbot
```bash
python chatbot.py
```

---

## 💬 Example Chat

Bot: Good evening! 🌆
I'm your AI buddy. Pretty smart, kinda funny, always here to chat! 😄
What should I call you?
You: My name is Aman
Bot: Hey Aman! Nice to meet you 😊 What's on your mind?
You: I have an exam tomorrow and I'm stressed
Bot: Ugh, exam stress is the worst honestly 😩
How much have you prepared so far?

---

## 📁 Project Structure

ai-friend-chatbot/
├── chatbot.py           # Main chatbot code
├── config.example.py    # API key template (copy → config.py)
├── requirements.txt     # Python dependencies
├── .gitignore           # Hides config.py & memory file
└── README.md            # This file

---

## 🔐 Security Note

Your `config.py` file containing the API key is listed in `.gitignore`  
and will **never be uploaded** to GitHub. Never share your API key publicly.

---

## 🏢 Internship

This project was built as part of my internship at **CodeAlpha**.

---

## 👤 Author

**Your Name**  
[GitHub](https://github.com/rajamanraj0000-pixel) • [LinkedIn](https://www.linkedin.com/in/aman-raj-7a043a377/)

---

## 📜 License

MIT License — free to use and modify.


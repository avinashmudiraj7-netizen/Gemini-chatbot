# 🤖 Gemini Chatbot

A terminal-based conversational chatbot built with Python and Google Gemini AI. Chat naturally in your terminal — Gemini remembers the full conversation context within each session.

---

## ✨ Features

- 💬 Multi-turn conversation — Gemini remembers what you said earlier
- ⚡ Powered by `gemini-1.5-flash` — fast and free-tier friendly
- 🔐 Secure API key handling via environment variables
- 🛑 Graceful error handling for network issues
- 🧹 Clean, beginner-readable Python code with comments

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/avinashmudiraj7-netizen/gemini-chatbot.git
cd gemini-chatbot
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Get your Gemini API key
- Go to [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)
- Sign in with your Google account
- Click **"Create API Key"** and copy it

### 4. Set your API key
**On Mac/Linux:**
```bash
export GEMINI_API_KEY="your_api_key_here"
```
**On Windows:**
```cmd
set GEMINI_API_KEY=your_api_key_here
```

### 5. Run the chatbot
```bash
python chatbot.py
```

---

## 💻 Demo

```
==================================================
   Gemini Chatbot — by Sunkari Avinash
   Type 'exit' or 'quit' to stop
==================================================

You: What is machine learning?

Gemini: Machine learning is a branch of AI where systems learn
from data to improve their performance without being explicitly
programmed. Think of it like teaching a child — instead of
giving exact rules, you show examples and let them figure out
the pattern...

You: Can you give me a simple example?

Gemini: Sure! A spam filter is a classic example. Instead of
manually writing rules like "if email contains 'win a prize'
mark as spam", you feed thousands of spam and non-spam emails
to the model and it learns the patterns itself...

You: exit
Gemini: Goodbye! Have a great day.
```

---

## 🛠 Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.8+ | Core programming language |
| Google Gemini API | AI language model |
| google-generativeai | Official Python SDK |

---

## 📁 Project Structure

```
gemini-chatbot/
├── chatbot.py          # Main chatbot script
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

---

## 🔮 Future Improvements

- [ ] Save and load chat history from a file
- [ ] Add a web UI using Streamlit
- [ ] Support voice input/output
- [ ] Add custom system prompt (personality settings)

---

## 👤 Author

**Sunkari Avinash**  
📧 avinashmudiraj7@gmail.com  
🐙 [github.com/avinashmudiraj7-netizen](https://github.com/avinashmudiraj7-netizen)

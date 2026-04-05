# 🕶️ CoolBot — The Gen Z Bestie 🦾

CoolBot is a high-energy, witty, and lowkey-wise AI companion that talks like your Gen Z bestie. It supports both **Text Chat** and **Voice Chat**, remembers your details, and translates boring AI speak into pure fire slang.

## ✨ Features
- **Gen Z Vibes**: Automatically "genzifies" responses with slang (`rizz`, `no cap`, `bet`) and emojis.
- **Voice Intelligence**: High-quality **Speech-to-Text (Whisper)** and **Text-to-Speech (Coqui)**.
- **Twin Memory System**:
    - **Short-Term**: Powered by **Upstash Redis** (remembers the last 1 hour of chat).
    - **Long-Term**: Persistent JSON storage for personal facts (your name, study, job).
- **Sentiment-Aware**: Adjusts its tone based on your mood (empathetic when you're sad, hype when you're happy).
- **Infinite Slang**: Easily update vocabulary via `data/slang.csv`.

---

## 🛠️ Tech Stack
- **Frontend**: Gradio (Web UI)
- **Brain**: Google Gemini 1.5 Flash (via `google-generativeai`)
- **Memory**: Redis (Upstash) + Local JSON
- **STT**: OpenAI Whisper (Python-native)
- **TTS**: Coqui TTS
- **Environment**: Python 3.10+

---

## 🧠 Workflow Logic

The "Systematic Brain" of CoolBot follows this flow for every message:

1. **Input Analysis**: Detects user sentiment and extracts personal facts (Saved to Long-Term Memory).
2. **Context Building**: Fetches the last hour of chat from Redis + a random fact from JSON.
3. **LLM Execution**: Gemini 1.5 Flash generates a raw "helpful" response.
4. **Slang Mapping**: The raw reply is passed through `genzify()` which replaces keywords from the Slang CSV and injects emojis.
5. **Output Delivery**: The final text is sent to the Chatbot or synthesized into a `.wav` for voice chat.

---

## 🚀 Setup & Run

### 1. Requirements
Ensure you have Python 3.10 or 3.11 installed.

### 2. Environment Variables (`.env`)
Create a `.env` file in the root with:
```env
GEMINI_API_KEY=your_gemini_key
UPSTASH_REDIS_URL=your_redis_url
UPSTASH_REDIS_TOKEN=your_redis_token
```

### 3. Installation
```bash
# Create Virtual Environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install Dependencies
pip install -r requirements.txt
```

### 4. Launch
```bash
python app.py
```

---

## 📁 Project Structure
- `app.py`: The Gradio UI and main orchestrator.
- `chatbot_response.py`: Central logic for the bot's "brain."
- `slang_mapper.py`: Logic for mapping boring words to slang.
- `conversation_memory.py`: Integration with Redis and local storage.
- `voice/`: Dedicated modules for STT (Whisper) and TTS (Coqui).
- `data/`: Slang CSV and Lottie animations.

import os
import random
from dotenv import load_dotenv
import google.generativeai as genai

from conversation_memory import ShortTermMemory, LongTermMemory
from prompts import COOLBOT_PERSONA
from slang_mapper import reverse_slang_dict

# Load environment variables
load_dotenv()

# Configure Google Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Initialize memories
short_term = ShortTermMemory()
long_term = LongTermMemory()

def genzify(text):
    words = text.split()
    for i, word in enumerate(words):
        if word.lower() in reverse_slang_dict:
            words[i] = random.choice(reverse_slang_dict[word.lower()])
    emojis = ["🔥", "😎", "✨", "💯", "💅", "🥶"]
    if random.random() > 0.65:
        words.append(random.choice(emojis))
    return " ".join(words)

def detect_sentiment(text):
    sad = ["sad", "lonely", "upset", "tired", "depressed"]
    happy = ["happy", "excited", "love", "great", "amazing"]
    if any(w in text.lower() for w in sad):
        return "sad"
    if any(w in text.lower() for w in happy):
        return "happy"
    return "neutral"

def extract_important_info(user_message):
    text = user_message.lower()
    triggers = ["my name", "i live", "my birthday", "i study", "i’m studying", "i am studying", "i work"]
    for t in triggers:
        if t in text:
            long_term.save_info("personal", user_message.strip())
            break

def build_context(user_message: str) -> str:
    """Builds persona + memory context string for model."""
    context = COOLBOT_PERSONA
    
    # Mood-based tone adjustment
    mood = detect_sentiment(user_message)
    if mood == "sad":
        context += "\nTone: empathetic, comforting 💖."
    elif mood == "happy":
        context += "\nTone: hype, celebratory 🎉."

    # Include any remembered personal facts
    facts = long_term.get_info("personal")
    if facts:
        context += f"\nYo, last time you said '{random.choice(facts)}' — update me!"

    # Include recent short-term conversation
    st_context = short_term.get_context()
    if st_context:
        context += "\nRecent chat:\n" + st_context

    return context

def chatbot_response(user_input: str) -> str:
    """Generate CoolBot's reply using Google Gemini API."""
    # Logic: Extract info -> Build Prompt -> Query -> Genzify
    extract_important_info(user_input)
    short_term.add_message("user", user_input)

    full_prompt = f"{build_context(user_input)}\nUser: {user_input}"

    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(contents=[full_prompt])
        reply = (response.text or "").strip()
        
        if not reply:
            reply = "Yo, my brain’s taking a coffee break ☕ — try again."

        # Save the raw reply in memory but return the genzified version
        short_term.add_message("assistant", reply)
        return genzify(reply)

    except Exception as e:
        print(f"[Gemini API Error] {e}")
        reply = "Oops, I couldn't reach my brain right now 😅"
        return reply

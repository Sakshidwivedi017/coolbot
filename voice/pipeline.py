from voice.speech_to_text import stt_whispercpp
from voice.text_to_speech import tts_coqui

from chatbot_response import chatbot_response

from conversation_memory import ShortTermMemory, LongTermMemory

# Initialize your memories (use a user_id if multi-user)
short_term_memory = ShortTermMemory(user_id="default")
long_term_memory = LongTermMemory(filename="long_term_memory.json")


def get_reply(user_text, short_mem, long_mem):
    """
    Dummy example combining memories with chatbot logic.
    Replace with your actual CoolBot LLM/chat logic that uses these.
    """
    # Example: Retrieve context from memories
    short_context = short_mem.get_context()
    long_info = long_mem.get_info("facts")

    # This is where you'd call your LLM/chatbot model with user_text + context
    # For demo, we just echo user_text and show context sizes
    reply = (
        f"Received: {user_text}\n"
        f"Short-term context length: {len(short_context)} chars\n"
        f"Long-term facts count: {len(long_info)}"
    )
    return reply


def update_memory(user_text, bot_reply, short_mem, long_mem):
    short_mem.add_message(role="user", content=user_text)
    short_mem.add_message(role="bot", content=bot_reply)
    # Optionally update long term memory here if needed
    # long_mem.save_info(category="facts", content=some_fact)


def coolbot_voice_turn(audio_path):
    user_text = stt_whispercpp(audio_path)
    print(f"[User]: {user_text}")

    bot_reply = chatbot_response(user_text)
    update_memory(user_text, bot_reply, short_term_memory, long_term_memory)
    print(f"[CoolBot]: {bot_reply}")

    lively_reply = bot_reply 

    audio_reply_path = tts_coqui(lively_reply, file_path="coolbot_reply.wav", speaker="p294", emotion="excited")
    print(f"CoolBot voice reply saved as: {audio_reply_path}")

    return bot_reply, audio_reply_path



if __name__ == "__main__":
    # Test example: update path to your wav file
    audio_file = "C:/Users/paras/Downloads/audio.wav"
    reply_text, reply_audio = coolbot_voice_turn(audio_file)
    print(f"\nTranscripted Text: {reply_text}\nAudio reply file: {reply_audio}")

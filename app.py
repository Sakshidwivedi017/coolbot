import os
import gradio as gr
import random
from dotenv import load_dotenv
import google.generativeai as genai

from prompts import COOLBOT_PERSONA
from slang_mapper import reverse_slang_dict
from voice.pipeline import coolbot_voice_turn  # Your voice pipeline with STT+TTS
from chatbot_response import chatbot_response  # reuse — it manages its own memory
from conversation_memory import LongTermMemory

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Only LongTermMemory is needed here if you want to use it for initial context, 
# although chatbot_response handles it now.
long_term = LongTermMemory()

# ----------- UI Starts Here ------------

# Load your Lottie JSON file
with open("data/coolbot_animation.json", "r", encoding="utf-8") as f:
    lottie_json = f.read()

def coolbot_voice_ui(audio_file):
    if not audio_file:
        return None
    _, bot_audio_file = coolbot_voice_turn(audio_file)
    return bot_audio_file

def respond(message, history):
    reply = chatbot_response(message)
    history = history or []
    history.append({"role": "user", "content": message})
    history.append({"role": "assistant", "content": reply})
    return history, ""  # reset textbox

with gr.Blocks(
    css="""
    #voice-mic {margin:auto;width:330px;}
    #bot-reply-audio {margin:auto;width:330px;}
    """
) as demo:
    gr.Markdown("# CoolBot - Text and Voice Chat 🤖")

    mode = gr.Radio(
        choices=["Text Chat", "Voice Chat"],
        value="Text Chat",
        label="Choose mode",
        interactive=True
    )

    # Standard text chat UI
    chatbot_text = gr.Chatbot(
        label="Chatbot (Text)",
        visible=True,
        type="messages",
        height=400
    )

    # Voice chat UI (hidden by default, only animation + mic + audio reply)
    lottie_html = gr.HTML(
        f"""
        <div style='display:flex; flex-direction:column; align-items:center; justify-content:center;'>
            <script src="https://unpkg.com/@lottiefiles/lottie-player@latest/dist/lottie-player.js"></script>
            <lottie-player src='data:application/json;base64,{lottie_json.encode("utf-8").hex()}' background='transparent' speed='1' style='width:230px;height:230px;margin-bottom:24px;' loop autoplay></lottie-player>
        </div>
        """,
        visible=False
    )

    audio_input = gr.Audio(
        label="🎤 Tap to Talk",
        type="filepath",
        show_label=False,
        elem_id="voice-mic",
        visible=False
    )

    bot_audio = gr.Audio(
        label="CoolBot's Voice Reply",
        type="filepath",
        elem_id="bot-reply-audio",
        visible=False
    )

    # --- Show/hide UI elements based on mode ---
    def change_mode(selected_mode):
        if selected_mode == "Text Chat":
            return (
                gr.update(visible=True),    # chatbot_text
                gr.update(visible=False),   # lottie_html
                gr.update(visible=False),   # audio_input
                gr.update(visible=False),   # bot_audio
            )
        else:
            return (
                gr.update(visible=False),
                gr.update(visible=True),
                gr.update(visible=True),
                gr.update(visible=True),
            )

    mode.change(
        fn=change_mode,
        inputs=mode,
        outputs=[chatbot_text, lottie_html, audio_input, bot_audio]
    )

    txt_input = gr.Textbox(placeholder="Type your message here...", label="Your Message")
    txt_input.submit(respond, [txt_input, chatbot_text], [chatbot_text, txt_input])

    # connect voice
    audio_input.stop_recording(
        coolbot_voice_ui,
        inputs=audio_input,
        outputs=bot_audio,
        concurrency_limit=1
    )

demo.launch()

"""
telephony_server.py
===================
Bridges your core VoiceInterviewEngine logic to an actual live phone line via Twilio.
"""

import asyncio
import json
import os
from twilio.rest import Client
from starlette.applications import Starlette
from starlette.routing import WebSocketRoute, Route
from starlette.responses import HTMLResponse
import uvicorn

# Twilio Authentication
TWILIO_ACCOUNT_SID = os.environ.get("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.environ.get("TWILIO_PHONE_NUMBER")
SERVER_HOST = "your-ngrok-public-url.ngrok-free.app" # Needs public URL for Twilio to reach you

twilio_client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)

def trigger_outbound_call(to_phone_number: str):
    """Triggers an actual phone ring on a candidate's device."""
    # Twilio instructions directing it to open a raw audio stream to our server URL
    twiml_instruction = f"""
    <Response>
        <Connect>
            <Stream url="wss://{SERVER_HOST}/media-stream" />
        </Connect>
    </Response>
    """
    
    call = twilio_client.calls.create(
        twiml=twiml_instruction,
        to=to_phone_number,
        from_=TWILIO_PHONE_NUMBER
    )
    print(f"📞 [TELEPHONY] Call initiated successfully. SID: {call.sid}")

async def handle_media_stream(websocket):
    """
    Handles the continuous duplex streaming websocket.
    Replaces the terminal 'input()' loops with real-time stream buffers.
    """
    await websocket.accept()
    print("🎙️  [TELEPHONY] Phone audio stream connected from Twilio!")
    
    # Here, you instantiate your existing state machine layers!
    # Instead of reading terminal text, you pass the binary chunks 
    # to your production STT/TTS adapter pipelines.
    
    try:
        async for message in websocket:
            packet = json.loads(message)
            
            if packet['event'] == 'connected':
                print("🔗 Stream protocol handshaking complete.")
                
            elif packet['event'] == 'media':
                # Raw Mu-law audio bytes arriving directly from the user's microphone!
                payload_audio_chunks = packet['media']['payload']
                
                # TODO: 
                # 1. Feed chunk into Deepgram streaming connection
                # 2. On full sentence text callback -> append to engine.messages
                # 3. Query Qwen3 via your existing OllamaClient
                # 4. Feed reply text to Cartesia TTS -> get audio bytes back
                # 5. websocket.send_json({"event": "media", "media": {"payload": base64_audio}})
                pass
                
            elif packet['event'] == 'stop':
                print("⏹️  [TELEPHONY] Call ended by remote user.")
                break
    except Exception as e:
        print(f"Telephony stream error: {e}")

# Minimal, hyper-fast server routes
app = Starlette(routes=[
    WebSocketRoute("/media-stream", handle_media_stream)
])

if __name__ == "__main__":
    # Example trigger target (your phone)
    # trigger_outbound_call("+91XXXXXXXXXX")
    uvicorn.run(app, host="0.0.0.0", port=8000)
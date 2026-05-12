from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import uvicorn
import os
from engine import NovaEngine
from memory import load_memory, save_memory
from chatbot import get_gemini_response
from commands import handle_command
import threading

app = FastAPI(title="Nova AI Backend")

# Serve static files and frontend
app.mount("/assets", StaticFiles(directory="."), name="assets")
# Navigate up to the root to find the frontend folder
frontend_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend")
if os.path.exists(frontend_path):
    app.mount("/ui", StaticFiles(directory=frontend_path, html=True), name="ui")

# Enable CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict this to your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global shared state
chat_history = []
global_status = "Waiting for 'Hey Nova'..."

class ChatRequest(BaseModel):
    text: str
    sender: str = "User"

# Mock App class to interface with commands.py from both Web and Voice
class NovaAppInterface:
    def update_history(self, message):
        clean_msg = message.replace("Nova: ", "") if "Nova: " in message else message
        chat_history.append({"sender": "Nova", "text": clean_msg, "id": len(chat_history)})
    
    def quit(self):
        print("Nova Backend received quit command.")

# Initialize Nova Engine for background voice features
engine = NovaEngine(
    message_callback=lambda msg: chat_history.append({
        "sender": "Nova" if "Nova:" in msg else "User", 
        "text": msg.replace("Nova: ", "").replace("You: ", ""), 
        "id": len(chat_history)
    }),
    status_callback=lambda status: globals().update(global_status=status)
)

@app.on_event("startup")
async def startup_event():
    # Show attractive dashboard
    print("\n" + "="*50)
    print("      🌟 NOVA AI WEB SERVICE 🌟")
    print("="*50)
    print("  Status  : ONLINE")
    print("  Mode    : CLOUD/WEB" if "RENDER" in os.environ or "PORT" in os.environ else "  Mode    : LOCAL")
    print("="*50 + "\n")
    
    # Start the background voice engine only if not in cloud deployment
    if "RENDER" not in os.environ and "PORT" not in os.environ:
        engine.start()
    else:
        print("Voice Engine (NovaEngine) disabled for Cloud Deployment.")

@app.get("/")
def read_root():
    return {"message": "Nova AI Backend is running"}

@app.get("/status")
def get_status():
    return {
        "status": global_status.replace("Status: ", ""), 
        "engine_running": engine.running,
        "history": chat_history
    }

@app.get("/history")
def get_history():
    return chat_history

@app.post("/listen")
async def listen_trigger():
    try:
        # Manually trigger the engine to listen for a command
        engine.start_listening_thread()
        return {"status": "Listening started"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        # Add user message to shared history
        chat_history.append({"sender": "User", "text": request.text, "id": len(chat_history)})
        
        # Interface for command handling
        interface = NovaAppInterface()
        
        # Check for local commands first
        handle_command(request.text.lower(), interface)
        
        # Then get the conversational response from AI
        response = get_gemini_response(request.text)
        
        # Add Nova's response to shared history
        chat_history.append({"sender": "Nova", "text": response, "id": len(chat_history)})
        
        return {"text": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/clear_history")
def clear_history():
    global chat_history
    chat_history = []
    return {"message": "History cleared"}

from gui import NovaApp

def run_server():
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="error")

if __name__ == "__main__":
    # Start the web server in the background
    server_thread = threading.Thread(target=run_server)
    server_thread.daemon = True
    server_thread.start()
    
    # Launch the Desktop GUI "Box" in the main thread
    gui = NovaApp(shared_history=chat_history, engine=engine)
    gui.mainloop()

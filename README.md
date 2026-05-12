# Nova AI: Full-Stack Web & Desktop Assistant

Nova has been transformed into a modern full-stack application. It now features a ChatGPT-style web interface while maintaining its powerful desktop automation and voice-controlled "Hey Nova" mode.

## Architecture
- **Backend (FastAPI)**: The central brain. It handles local commands (shutdown, screenshots, etc.), manages the background "Hey Nova" voice engine, and provides an API for the web UI.
- **Frontend (React + Tailwind)**: A premium web interface with animated chat bubbles, a sidebar for history, and responsive design.

## Project Structure
```text
├── backend/            # Python FastAPI & Nova Logic
│   ├── main.py         # Entry point (Starts API & Voice Engine)
│   ├── engine.py       # Background Voice Service
│   ├── commands.py     # Desktop Automation Logic
│   └── requirements.txt
├── frontend/           # React + Vite UI
│   ├── src/            # Components and Logic
│   └── package.json    # Frontend dependencies
└── .env                # API Keys (Gemini)
```

## Setup Instructions

### 1. Backend Setup
1. Open a terminal in the `backend/` directory.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Add your Gemini API key to `chatbot.py` or set an environment variable `GEMINI_API_KEY`.
4. Run the backend:
   ```bash
   python main.py
   ```
   *Nova will start the web server on http://localhost:8000 and start listening for "Hey Nova" in the background.*

### 2. Frontend Setup
1. Open a terminal in the `frontend/` directory.
2. Install dependencies:
   ```bash
   npm install
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```
4. Open your browser to the URL shown (usually http://localhost:5173).

## Features
- **ChatGPT-Style Chat**: Text with Nova via the browser.
- **Background Voice Mode**: Just say **"Hey Nova"** any time the server is running.
- **Desktop Commands**: "Take a screenshot", "Mute volume", "Open Chrome" work from both the web UI and voice.
- **Smart Memory**: Remembers your name and chat mode status.
- **Premium UI**: Framer Motion animations and Tailwind CSS styling.

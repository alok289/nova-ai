# Nova Voice Assistant

Nova is a beginner-friendly Python voice assistant with a modern dark-mode GUI built using CustomTkinter.

## Features
- **AI Conversation Mode**: Toggle **"Chat Mode"** for deep conversations, coding help, and questions powered by Gemini AI.
- **Smart Memory**: Nova remembers your name and preferences across sessions using `memory.json`.
- **Security Authentication**: Protects sensitive system commands (shutdown/restart) with a customizable **Security Phrase**.
- **System Control**: Powerful commands for volume, brightness, and power management.
- **Wake Word Detection**: Simply say **"Hey Nova"** to activate.

## Advanced Commands
- **Chat mode / Exit chat mode**: Toggles conversational AI.
- **My name is [Name]**: Teaches Nova your name.
- **Shutdown / Restart**: Secure commands (Requires security phrase if set).
- **Mute / Unmute**: Controls system volume.
- **Brightness [0-100]**: Adjusts screen brightness.
- **Register security [Phrase]**: Sets your voice authentication phrase.
- **Take screenshot**: Captures your screen.

## Setup Instructions

1. **Install Python**: Ensure you have Python installed on your system.
2. **Install Dependencies**: Run the following command in your terminal:
   ```bash
   pip install -r requirements.txt
   ```
   *Note: If you encounter issues with `pyaudio`, you may need to install platform-specific tools (like `pip install pipwin` then `pipwin install pyaudio` on Windows, or `apt install python3-pyaudio` on Linux).*

3. **Run Nova**:
   ```bash
   python main.py
   ```

## Gemini AI Integration
Nova now has a "Smart Brain" powered by Google's Gemini API for conversational responses.

1. **Get an API Key**: Visit [Google AI Studio](https://aistudio.google.com/) and create a free API key.
2. **Configure Nova**:
   - Open `chatbot.py`.
   - Replace `"YOUR_API_KEY_HERE"` with your actual key.
   - *Alternative*: Set an environment variable named `GEMINI_API_KEY`.

## Project Structure
- `main.py`: The entry point of the application.
- `gui.py`: Contains the CustomTkinter GUI code and animations.
- `commands.py`: Logic for all the voice commands (offline).
- `chatbot.py`: Logic for Gemini AI conversational mode (online).
- `utils.py`: Voice recognition and text-to-speech utilities.
- `requirements.txt`: List of required libraries.

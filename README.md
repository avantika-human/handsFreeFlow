# 🎙️ Hands-Free PC Control

Control your computer with your voice. Say what you want done — it opens apps, types text, scrolls, and opens files — no mouse, no keyboard.

## How It Works
- **Faster Whisper** listens and transcribes your voice locally
- **Qwen2.5:3b** (via Ollama) parses your command into structured actions
- The action executor maps those to real PC interactions using PyAutoGUI

Everything runs locally — no cloud, no API costs, no data leaving your machine.

## Supported Actions
| Voice Command | What Happens |
|---------------|--------------|
| "Open Chrome" | Launches the app |
| "Type hello world" | Types the text |
| "Scroll down" | Scrolls the screen |
| "Open my resume from documents" | Finds and opens the file |

## Tech Stack
- Python
- Faster Whisper
- Ollama (Qwen2.5:3b)
- PyAutoGUI
- PyGetWindow
- difflib (fuzzy file matching)

## Run It
```bash
pip install faster-whisper pyautogui pygetwindow ollama
python main.py
```
Requires Ollama running locally with qwen2.5:3b pulled.

## Limitations
- Windows only (uses `os.startfile` and `start` command)
- File search covers Desktop, Downloads, and Documents only
- App detection depends on window title matching

## Planned
- Wake word detection ("Hey Manga")
- Screenshot + vision for context-aware commands
- Support for more folders and browsers

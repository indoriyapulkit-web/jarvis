# Jarvis — Python Voice Assistant

A desktop voice-activated assistant built in Python using speech recognition, text-to-speech synthesis, and web automation.

## Features
- **Wake-Word Detection:** Activates upon hearing `"Jarvis"` via microphone input with ambient noise calibration.
- **Web Navigation:** Opens YouTube, Google, Facebook, and Twitter via voice commands.
- **Music Playback:** Plays mapped tracks from `music.py` using `"play <song_name>"`.
- **Voice Calculator:** Performs spoken addition, subtraction, multiplication, and division.
- **Web & Wikipedia Search:** Opens Google search results and reads aloud a 1-sentence Wikipedia summary.

## Prerequisites
- **OS:** Windows (uses the `sapi5` speech driver in `pyttsx3`)
- **Python:** 3.8+
- **Hardware:** Working microphone and internet connection (for Google Speech Recognition and Wikipedia queries)

## Setup & Usage
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/indoriyapulkit-web/](https://github.com/indoriyapulkit-web/)<YOUR_JARVIS_REPO_NAME>.git
   cd <YOUR_JARVIS_REPO_NAME>
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure songs in `music.py`:**
   ```python
   music_links = {
       "songname": "[https://www.youtube.com/watch?v=](https://www.youtube.com/watch?v=)..."
   }
   ```

4. **Run the assistant:**
   ```bash
   python main.py
   ```

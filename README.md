# Terminal FM Radio AI

A beautiful, interactive terminal-based radio player built in Python. Search for your favorite radio stations by name, city, or frequency and stream them directly in your command line.

## Features

*   **Interactive Search:** Find stations by City, Station Name, or FM Frequency.
*   **Beautiful UI:** Powered by the `rich` library for a vibrant and clean terminal experience.
*   **Easy Control:** Simple playback with an immediate ESC-key exit.
*   **Verified Streams:** Automatically filters for active, non-broken radio streams.

## Prerequisites

1.  **Python 3.x**
2.  **FFmpeg:** You must have `ffplay` (part of the FFmpeg suite) installed and available in your system `PATH`.
    *   *Windows:* `choco install ffmpeg`
    *   *macOS:* `brew install ffmpeg`
    *   *Linux:* `sudo apt install ffmpeg`

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/terminal-fm-radio.git
   cd terminal-fm-radio
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application:
```bash
python fm_radio.py
```

Follow the on-screen prompts to search for your local station or favorite frequency (e.g., "Hyderabad" or "93.5"). Press `ESC` at any time to stop playback and exit.

## Acknowledgments
*   Powered by the [Radio Browser API](https://www.radio-browser.info/).
*   Built with [Rich](https://github.com/Textualize/rich) for terminal UI.

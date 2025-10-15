# 🎵 MPlayer - Terminal Media Player

A terminal-based media player that searches, downloads, and plays audio from YouTube with local library management, playlists, and instant seeking capabilities.

## Features

- 🔍 **Smart Search** - Search your local library first, then YouTube
- ⚡ **Instant Playback** - Fast seeking and speed control using VLC
- 💾 **Library Management** - Save favorite songs, organize with playlists
- ⌨️ **Media Keys** - Control playback with keyboard media keys
- 📊 **Playback History** - Track and replay your listening history
- 🎚️ **Playlist Support** - Create and manage custom playlists

## Requirements

- **Python 3.7+**
- **VLC Media Player** - [Download here](https://www.videolan.org/vlc/)
- **FFmpeg** - Required for audio conversion

## Installation

1. Install VLC Media Player from [videolan.org](https://www.videolan.org/vlc/)

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. Run the player:
```bash
python main.py
```

Or use the provided batch file (Windows):
```bash
run.bat
```

## Usage

### Basic Commands

- **`play <query>`** - Search and play music (local library first, then YouTube)
- **`save`** - Save the current playing song to your library
- **`list`** - Show all saved songs
- **`pause/resume`** - Control playback
- **`volume <0-100>`** - Adjust volume
- **`speed <0.5-2.0>`** - Change playback speed
- **`next/prev`** - Navigate through your library

### Playlist Commands

- **`playlist create <name>`** - Create a new playlist
- **`playlist list`** - Show all playlists
- **`playlist add <name>`** - Add current song to playlist
- **`use <playlist>`** - Switch to a playlist context
- **`favorite`** - Mark current song as favorite

### Quick Examples

```
mplayer> play shape of you
mplayer> save
mplayer> playlist create workout
mplayer> playlist add workout
mplayer> volume 80
mplayer> speed 1.5
```

Type **`help`** in the player for a complete list of commands.

## Directory Structure

- **`cache/`** - Temporary downloads from YouTube
- **`saved/`** - Your saved music library
- **`player.db`** - SQLite database for library management

## Media Key Support

Control playback using your keyboard media keys:
- Play/Pause
- Next/Previous track
- Volume Up/Down

## License

Open source project for personal use.

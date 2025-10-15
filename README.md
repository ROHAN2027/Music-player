# 🎵 MPlayer - Terminal Media Player# 🎵 MPlayer - Terminal Media Player# 🎵 MPlayer - Terminal Media Player# 🎵 MPlayer - Terminal Media Player



A powerful terminal-based media player with YouTube integration, playlist management, and instant playback controls.



## ✨ FeaturesA powerful terminal-based media player with YouTube integration, playlist management, and instant playback controls.



- 🎥 **YouTube Integration**: Search and download music from YouTube

- 🔍 **Smart Fuzzy Search**: Find songs even with typos

- ⚡ **Instant Controls**: Real-time seeking and speed control with VLC (0.1s response)## ✨ FeaturesA powerful terminal-based media player with YouTube integration, playlist management, and instant playback controls.A powerful terminal-based media player with YouTube integration, playlist management, and instant playback controls.

- 🎹 **Global Hotkeys**: Control playback without switching windows

- 📚 **Playlist System**: Create custom playlists, organize your music

- 🎯 **Context-Aware Commands**: Smart behavior based on current playlist

- 💾 **Database Storage**: SQLite database tracks all songs and playlists- 🎥 **YouTube Integration**: Search and download music from YouTube

- 📊 **Play Tracking**: Monitor play counts and listening history

- 🎨 **Beautiful UI**: Colorful terminal interface with autocomplete- 🔍 **Smart Fuzzy Search**: Find songs even with typos

- ⌨️ **Tab Completion**: Auto-complete commands as you type

- 📜 **Command History**: Navigate through previous commands- ⚡ **Instant Controls**: Real-time seeking and speed control with VLC (0.1s response)## ✨ Features## ✨ Features



## 📋 Prerequisites- 🎹 **Global Hotkeys**: Control playback without switching windows



- Python 3.8+- 📚 **Playlist System**: Create custom playlists, organize your music

- VLC Media Player

- FFmpeg (for audio conversion)- 🎯 **Context-Aware**: Commands respect your current playlist



## 🚀 Installation- 💾 **Database Storage**: SQLite database tracks all songs and playlists- 🎥 **YouTube Integration**: Search and download music from YouTube- 🎥 **YouTube Integration**: Search and download music from YouTube



### 1. Install VLC Media Player- 📊 **Play Tracking**: Monitor play counts and listening history

**Windows**:

```powershell- 🎨 **Beautiful UI**: Colorful terminal interface with autocomplete- 🔍 **Smart Fuzzy Search**: Find songs even with typos- 🔍 **Smart Fuzzy Search**: Find songs even with typos

winget install VideoLAN.VLC

```- ⌨️ **Tab Completion**: Auto-complete commands as you type



**Linux**:- 📜 **Command History**: Navigate through previous commands- ⚡ **Instant Controls**: Real-time seeking and speed control with VLC (0.1s response)- ⚡ **Instant Controls**: Real-time seeking and speed control with VLC (0.1s response)

```bash

sudo apt install vlc

```

## 📋 Prerequisites- 🎹 **Global Hotkeys**: Control playback without switching windows- 🎹 **Global Hotkeys**: Control playback without switching windows

**macOS**:

```bash

brew install vlc

```- Python 3.8+- 📚 **Playlist System**: Create custom playlists, organize your music- � **Playlist System**: Create custom playlists, organize your music



### 2. Install FFmpeg- VLC Media Player

**Windows**:

- Download from: https://ffmpeg.org/download.html- FFmpeg (for audio conversion)- 🎯 **Context-Aware**: Commands respect your current playlist- 🎯 **Context-Aware**: Commands respect your current playlist

- Or use chocolatey: `choco install ffmpeg`

- Add to PATH



**Linux**:## 🚀 Installation- 💾 **Database Storage**: SQLite database tracks all songs and playlists- � **Database Storage**: SQLite database tracks all songs and playlists

```bash

sudo apt install ffmpeg

```

### 1. Install VLC Media Player- 📊 **Play Tracking**: Monitor play counts and listening history- 📊 **Play Tracking**: Monitor play counts and listening history

**macOS**:

```bash**Windows**:

brew install ffmpeg

``````powershell- 🎨 **Beautiful UI**: Colorful terminal interface with autocomplete- 🎨 **Beautiful UI**: Colorful terminal interface with autocomplete



### 3. Install Python Dependencieswinget install VideoLAN.VLC

```bash

pip install -r requirements.txt```- ⌨️ **Tab Completion**: Auto-complete commands as you type- ⌨️ **Tab Completion**: Auto-complete commands as you type

```



### 4. Run the Player

**Windows (recommended)**:**Linux**:- 📜 **Command History**: Navigate through previous commands- 📜 **Command History**: Navigate through previous commands

```powershell

.\run.bat```bash

```

sudo apt install vlc

**Manual start**:

```bash```

python main.py

```## 📋 Prerequisites



## 🎹 Global Keyboard Controls**macOS**:



| Key | Action |```bash

|-----|--------|

| `Ctrl + →` | Next song (respects playlist context) |brew install vlc

| `Ctrl + ←` | Previous song (respects playlist context) |

| `Shift + →` | Seek forward 10 seconds |```- Python 3.8+##  Prerequisites

| `Shift + ←` | Seek backward 10 seconds |

| `Ctrl + ↑` | Increase playback speed (0.25x increment) |

| `Ctrl + ↓` | Decrease playback speed (0.25x decrement) |

| `F9` | Play/Pause |### 2. Install FFmpeg- VLC Media Player



**Note**: These hotkeys work globally, even when the terminal is not in focus! Navigation (`Ctrl + ←/→`) respects your current playlist context and won't interfere with normal typing.**Windows**:



## 💻 Terminal Commands- Download from: https://ffmpeg.org/download.html- FFmpeg (for audio conversion)- Python 3.8+



### Basic Playback- Or use chocolatey: `choco install ffmpeg`



| Command | Aliases | Description |- Add to PATH- VLC Media Player

|---------|---------|-------------|

| `play <query>` | `p` | Search and play (checks local library first, then YouTube) |

| `pause` | `pa` | Pause current playback |

| `resume` | `res` | Resume paused playback |**Linux**:## 🚀 Installation- FFmpeg (for audio conversion)

| `stop` | - | Stop playback completely |

| `next` | - | Skip to next song |```bash

| `prev` | - | Go to previous song |

| `volume <0-100>` | `vol` | Set volume level (e.g., `vol 80`) |sudo apt install ffmpeg

| `speed <0.5-2.0>` | - | Set playback speed (e.g., `speed 1.5` for 1.5x) |

| `status` | `st` | Show current playback information |```



### Library Management### 1. Install VLC Media Player## 🚀 Installation



| Command | Aliases | Description |**macOS**:

|---------|---------|-------------|

| `list` | `ls` | List all songs in library with play counts |```bash**Windows**:

| `search <query>` | - | Fuzzy search your local music library |

| `history` | `hist` | Show recently played songs |brew install ffmpeg

| `save [#]` | `s` | Save current song or song from history by number |

| `delete <#>` | `del` | Delete song from history by number |``````powershell### 1. Install VLC Media Player

| `remove <name>` | - | **Context-aware**: In playlist → remove from playlist only, Global → delete file everywhere |



**Important**: The `remove` command behaves differently based on context:

- **In playlist** (`mplayer/rohan>`): Removes song from that playlist only (file stays in library)### 3. Install Python Dependencieswinget install VideoLAN.VLC**Windows**:

- **In global** (`mplayer>`): Deletes the file and removes from ALL playlists and database

```bash

### Playlist Management

pip install -r requirements.txt``````powershell

| Command | Description |

|---------|-------------|```

| `playlist create <name>` | Create a new playlist |

| `playlist list` | List all your playlists |winget install VideoLAN.VLC

| `playlist show <name>` | Show songs in a specific playlist |

| `playlist add <song> <playlist>` | Add a song to a playlist (fuzzy search) |### 4. Run the Player

| `playlist remove <song> <playlist>` | Remove a song from a playlist |

| `playlist delete <name>` | Delete a playlist (cannot delete system playlists) |**Windows (recommended)**:**Linux**:```

| `playlist play <name>` | Play all songs from a playlist |

| `pl` | Short alias for `playlist` command |```powershell



### Playlist Context.\run.bat```bash



| Command | Aliases | Description |```

|---------|---------|-------------|

| `use <playlist>` | - | Switch to a playlist context (changes prompt) |sudo apt install vlc**Linux**:

| `use` | - | Exit current playlist context (back to global) |

| `add <song> [<playlist>]` | - | Quick add: uses current playlist if not specified |**Manual start**:

| `show` | - | Show songs in current playlist (when in context) |

```bash``````bash

### Favorites (Quick Access)

python main.py

| Command | Description |

|---------|-------------|```sudo apt install vlc

| `favorite <song>` | Add a song to Favorites playlist (fuzzy search) |

| `unfavorite <song>` | Remove a song from Favorites playlist |



### System Commands## 🎹 Global Keyboard Controls**macOS**:```



| Command | Aliases | Description |

|---------|---------|-------------|

| `help` | `h` | Show help menu with all commands || Key | Action |```bash

| `clear` | - | Clear the screen |

| `exit` | `quit`, `q` | Exit the application ||-----|--------|



## 🎯 Playlist System Explained| `Ctrl + →` | Next song (respects playlist context) |brew install vlc**macOS**:



### System Playlists (Auto-created)| `Ctrl + ←` | Previous song (respects playlist context) |

- **Cache**: Temporarily downloaded songs (auto-cleaned on exit)

- **Saved**: Permanently saved favorite songs| `Shift + →` | Seek forward 10 seconds |``````bash

- **Favorites**: Songs you've marked as favorites

- **History**: Your recently played songs (last 20)| `Shift + ←` | Seek backward 10 seconds |



### Custom Playlists| `Ctrl + ↑` | Increase playback speed (0.25x increment) |brew install vlc

Create your own playlists for organizing music by mood, genre, or any category:

```| `Ctrl + ↓` | Decrease playback speed (0.25x decrement) |

mplayer> playlist create workout

✓ Created playlist: workout| `F9` | Play/Pause |### 2. Install FFmpeg```



mplayer> playlist add eye of the tiger workout

✓ Added "Survivor - Eye Of The Tiger.mp3" to playlist "workout"

```**Note**: These hotkeys work globally, even when the terminal is not in focus! Navigation (`Ctrl + ←/→`) respects your current playlist context and won't interfere with normal typing.**Windows**:



### Playlist Context Mode

When you "use" a playlist, the prompt changes and commands respect that context:

```## 💻 Terminal Commands- Download from: https://ffmpeg.org/download.html### 2. Install FFmpeg

mplayer> use workout

mplayer/workout> show

🎵 Playlist: workout

  1. Survivor - Eye Of The Tiger.mp3 (3 plays)### Basic Playback- Or use chocolatey: `choco install ffmpeg`**Windows**:

  2. Eminem - Lose Yourself.mp3 (8 plays)



mplayer/workout> p lose

✓ Found in playlist: Eminem - Lose Yourself.mp3| Command | Aliases | Description |- Add to PATH- Download from: https://ffmpeg.org/download.html

✓ Now playing: Eminem - Lose Yourself.mp3

|---------|---------|-------------|

mplayer/workout> remove lose

✓ Removed 'Eminem - Lose Yourself.mp3' from playlist 'workout'| `play <query>` | `p` | Search and play (checks local library first, then YouTube) |- Or use chocolatey: `choco install ffmpeg`

ℹ File still exists in library

| `pause` | `pa` | Pause current playback |

mplayer/workout> use

mplayer> remove lose| `resume` | `res` | Resume paused playback |**Linux**:- Add to PATH

🗑 Deleted: Eminem - Lose Yourself.mp3

ℹ Removed from all playlists and database| `stop` | - | Stop playback completely |

```

| `next` | - | Skip to next song |```bash

**In playlist context:**

- `play <song>` searches ONLY within that playlist| `prev` | - | Go to previous song |

- `show` displays songs in current playlist

- `add <song>` adds to current playlist automatically| `volume <0-100>` | `vol` | Set volume level (e.g., `vol 80`) |sudo apt install ffmpeg**Linux**:

- `remove <song>` removes from playlist only (file stays)

- Global hotkeys (`Ctrl + ←/→`) navigate within playlist only| `speed <0.5-2.0>` | - | Set playback speed (e.g., `speed 1.5` for 1.5x) |

- `ls` still shows full library (for reference)

| `status` | `st` | Show current playback information |``````bash

**In global context:**

- `remove <song>` deletes file and removes from ALL playlists

- All commands work on entire library

### Library Managementsudo apt install ffmpeg

## 📖 Usage Examples



### Example 1: Basic Playback

```| Command | Aliases | Description |**macOS**:```

mplayer> p bohemian rhapsody

ℹ Searching for: bohemian rhapsody|---------|---------|-------------|

ℹ Not found locally, searching YouTube...

ℹ Searching YouTube for: bohemian rhapsody| `list` | `ls` | List all songs in library with play counts |```bash

✓ Found: Queen - Bohemian Rhapsody (Official Video)

ℹ Downloading audio...| `search <query>` | - | Fuzzy search your local music library |

✓ Downloaded: Queen - Bohemian Rhapsody (Official Video)

✓ Now playing: Queen - Bohemian Rhapsody (Official Video).mp3| `history` | `hist` | Show recently played songs |brew install ffmpeg**macOS**:



mplayer> vol 80| `save [#]` | `s` | Save current song or song from history by number |

ℹ Volume set to 80%

| `delete <#>` | `del` | Delete song from history by number |``````bash

mplayer> speed 1.25

✓ Speed applied! Now playing at 1.25x| `remove <name>` | `rm` | Remove song from library by name |

(continues playing without restart!)

brew install ffmpeg

mplayer> save

✓ Saved: Queen - Bohemian Rhapsody (Official Video).mp3### Playlist Management

```

### 3. Install Python Dependencies```

### Example 2: Creating and Using a Playlist

```| Command | Description |

mplayer> pl create chill

✓ Created playlist: chill|---------|-------------|```bash



mplayer> pl add lofi chill| `playlist create <name>` | Create a new playlist |

ℹ Searching for song matching: lofi

✓ Added "Lofi Hip Hop Beats.mp3" to playlist "chill"| `playlist list` | List all your playlists |pip install -r requirements.txt### 3. Install Python Dependencies



mplayer> pl add jazz chill| `playlist show <name>` | Show songs in a specific playlist |

✓ Added "Smooth Jazz Mix.mp3" to playlist "chill"

| `playlist add <song> <playlist>` | Add a song to a playlist (fuzzy search) |``````bash

mplayer> use chill

mplayer/chill> show| `playlist remove <song> <playlist>` | Remove a song from a playlist |

🎵 Playlist: chill

  1. Lofi Hip Hop Beats.mp3 (12 plays)| `playlist delete <name>` | Delete a playlist (cannot delete system playlists) |pip install -r requirements.txt

  2. Smooth Jazz Mix.mp3 (5 plays)

| `playlist play <name>` | Play all songs from a playlist |

mplayer/chill> p lofi

✓ Found in playlist: Lofi Hip Hop Beats.mp3| `pl` | Short alias for `playlist` command |### 4. Run the Player```

✓ Now playing: Lofi Hip Hop Beats.mp3

(press Ctrl+→ to go to next song in playlist)

```

### Playlist Context**Windows (recommended)**:

### Example 3: Context-Aware Remove

```

mplayer> pl create workout

✓ Created playlist: workout| Command | Aliases | Description |```powershell### 4. Run the Player



mplayer> pl add eye of the tiger workout|---------|---------|-------------|

✓ Added to playlist

| `use <playlist>` | - | Switch to a playlist context (changes prompt) |.\run.bat**Windows (recommended)**:

mplayer> pl add lose yourself workout

✓ Added to playlist| `use` | - | Exit current playlist context (back to global) |



mplayer> use workout| `add <song> [<playlist>]` | - | Quick add: uses current playlist if not specified |``````powershell

mplayer/workout> show

🎵 Playlist: workout| `show` | - | Show songs in current playlist (when in context) |

  1. Survivor - Eye Of The Tiger.mp3 (3 plays)

  2. Eminem - Lose Yourself.mp3 (8 plays).\run.bat



# Remove from playlist only (file stays in library)### Favorites (Quick Access)

mplayer/workout> remove lose

✓ Removed 'Eminem - Lose Yourself.mp3' from playlist 'workout'**Manual start**:```

ℹ File still exists in library. Use global 'remove' to delete completely.

| Command | Description |

mplayer/workout> show

🎵 Playlist: workout|---------|-------------|```bash

  1. Survivor - Eye Of The Tiger.mp3 (3 plays)

| `favorite <song>` | Add a song to Favorites playlist (fuzzy search) |

# Exit to global context

mplayer/workout> use| `unfavorite <song>` | Remove a song from Favorites playlist |python main.py**Manual start**:

ℹ Cleared playlist context



# Now delete file completely from everywhere

mplayer> remove lose### System Commands``````bash

🗑 Deleted: Eminem - Lose Yourself.mp3

ℹ Removed from all playlists and database

```

| Command | Aliases | Description |python main.py

### Example 4: Favorites Management

```|---------|---------|-------------|

mplayer> favorite bohemian

ℹ Searching for song matching: bohemian| `help` | `h` | Show help menu with all commands |## 🎹 Global Keyboard Controls```

✓ Added "Queen - Bohemian Rhapsody (Official Video).mp3" to Favorites

| `clear` | - | Clear the screen |

mplayer> use Favorites

mplayer/Favorites> show| `exit` | `quit`, `q` | Exit the application |

🎵 Playlist: Favorites

  1. Queen - Bohemian Rhapsody (Official Video).mp3 (42 plays)

  2. Eminem - Lose Yourself.mp3 (28 plays)

  3. Linkin Park - Numb.mp3 (35 plays)## 🎯 Playlist System Explained| Key | Action |



mplayer/Favorites> pl play Favorites

✓ Playing playlist: Favorites (3 songs)

```### System Playlists (Auto-created)|-----|--------|



### Example 5: Library Management- **Cache**: Temporarily downloaded songs (auto-cleaned on exit)

```

mplayer> ls- **Saved**: Permanently saved favorite songs| `.` | Next song (respects playlist context) |## 🎹 Keyboard ControlsOr install individually:

📁 Cache Files:

  1. Song1.mp3 (1.2 MB) - 1 plays- **Favorites**: Songs you've marked as favorites

  2. Song2.mp3 (3.4 MB) - 0 plays

- **History**: Your recently played songs (last 20)| `,` | Previous song (respects playlist context) |

📁 Saved Files:

  1. Favorite1.mp3 (4.5 MB) - 15 plays

  2. Favorite2.mp3 (3.8 MB) - 8 plays

### Custom Playlists| `Shift + →` | Seek forward 10 seconds |```bash

mplayer> history

Recent Play History:Create your own playlists for organizing music by mood, genre, or any category:

  1. Queen - Bohemian Rhapsody (Official Video).mp3

  2. Eminem - Lose Yourself.mp3```| `Shift + ←` | Seek backward 10 seconds |

  3. Linkin Park - Numb.mp3

mplayer> playlist create workout

mplayer> save 2

✓ Saved: Eminem - Lose Yourself.mp3✓ Created playlist: workout| `Ctrl + ↑` | Increase playback speed (0.1x increment) || Key | Action |pip install yt-dlp pygame rapidfuzz prompt_toolkit sqlite-utils colorama



mplayer> delete 3

✓ Deleted from history: Linkin Park - Numb.mp3

```mplayer> add eye of the tiger workout| `Ctrl + ↓` | Decrease playback speed (0.1x decrement) |



## 📁 Project Structure✓ Added "Survivor - Eye Of The Tiger.mp3" to playlist "workout"



``````| `F9` | Play/Pause ||-----|--------|```

music player/

├── main.py           # Entry point

├── cli.py            # Interactive CLI with playlist context

├── player.py         # VLC media player wrapper### Playlist Context Mode

├── search.py         # Local fuzzy search engine

├── download.py       # YouTube downloader (yt-dlp)When you "use" a playlist, the prompt changes and commands respect that context:

├── storage.py        # SQLite database manager

├── utils.py          # Utility functions```**Note**: These hotkeys work globally, even when the terminal is not in focus! Navigation (`.` and `,`) respects your current playlist context.| `.` | Next song |

├── mediakeys.py      # Global keyboard handler

├── requirements.txt  # Python dependenciesmplayer> use workout

├── run.bat          # Windows launcher

├── mplayer.db       # SQLite database (auto-created)mplayer/workout> show

├── cache/           # Temporary downloads (auto-cleaned)

└── saved/           # Permanent storage🎵 Playlist: workout

```

  1. Survivor - Eye Of The Tiger.mp3 (3 plays)## 💻 Terminal Commands| `,` | Previous song |3. **Verify pygame installation**:

## 🗄️ Database Schema

  2. Eminem - Lose Yourself.mp3 (8 plays)

```sql

-- Songs table

CREATE TABLE songs (

    song_id INTEGER PRIMARY KEY AUTOINCREMENT,mplayer/workout> p lose

    title TEXT NOT NULL,

    filename TEXT NOT NULL UNIQUE,✓ Found in playlist: Eminem - Lose Yourself.mp3### Basic Playback| `Shift + →` | Seek forward 10 seconds |```python

    folder TEXT NOT NULL,

    file_size INTEGER,✓ Now playing: Eminem - Lose Yourself.mp3

    play_count INTEGER DEFAULT 0,

    last_played TEXT,

    added_date TEXT DEFAULT CURRENT_TIMESTAMP

);mplayer/workout> add rocky (automatically adds to "workout" playlist)



-- Playlists table| Command | Aliases | Description || `Shift + ←` | Seek backward 10 seconds |import pygame

CREATE TABLE playlists (

    playlist_id INTEGER PRIMARY KEY AUTOINCREMENT,mplayer/workout> use

    name TEXT NOT NULL UNIQUE,

    is_system INTEGER DEFAULT 0,mplayer> (back to global context)|---------|---------|-------------|

    created_date TEXT DEFAULT CURRENT_TIMESTAMP

);```



-- Playlist songs junction table| `play <query>` | `p` | Search and play (checks local library first, then YouTube) || `Ctrl + ↑` | Increase playback speed |print(pygame.version.ver)

CREATE TABLE playlist_songs (

    id INTEGER PRIMARY KEY AUTOINCREMENT,**In playlist context:**

    playlist_id INTEGER NOT NULL,

    song_id INTEGER NOT NULL,- `play <song>` searches ONLY within that playlist| `pause` | `pa` | Pause current playback |

    position INTEGER,

    added_date TEXT DEFAULT CURRENT_TIMESTAMP,- `show` displays songs in current playlist

    FOREIGN KEY (playlist_id) REFERENCES playlists(playlist_id) ON DELETE CASCADE,

    FOREIGN KEY (song_id) REFERENCES songs(song_id) ON DELETE CASCADE,- `add <song>` adds to current playlist automatically| `resume` | `res` | Resume paused playback || `Ctrl + ↓` | Decrease playback speed |```

    UNIQUE(playlist_id, song_id)

);- Global hotkeys (`Ctrl + ←/→`) navigate within playlist only

```

- `ls` still shows full library (for reference)| `stop` | - | Stop playback completely |

**Features:**

- Automatic CASCADE deletes (removing a playlist removes all its songs associations)

- Play count tracking per song

- Last played timestamp## 📖 Usage Examples| `next` | - | Skip to next song || `F9` | Play/Pause |

- System playlists (Cache, Saved, Favorites, History) are protected

- File size tracking for storage management



## 🔧 Dependencies### Example 1: Basic Playback| `prev` | - | Go to previous song |



- **python-vlc** (3.0.21203) - VLC media player bindings (instant seeking & speed control)```

- **yt-dlp** (latest) - YouTube video/audio downloader

- **rapidfuzz** (3.5.2) - Fast fuzzy string matching for searchmplayer> p bohemian rhapsody| `volume <0-100>` | `vol` | Set volume level (e.g., `vol 80`) |## 🎮 Usage

- **prompt_toolkit** (3.0.43) - Interactive CLI with autocomplete

- **sqlite-utils** (3.35.2) - SQLite database utilitiesℹ Searching for: bohemian rhapsody

- **colorama** (0.4.6) - Colored terminal output

- **keyboard** (0.13.5) - Global keyboard hotkey supportℹ Not found locally, searching YouTube...| `speed <0.5-2.0>` | - | Set playback speed (e.g., `speed 1.5` for 1.5x) |



## 🐛 Troubleshootingℹ Searching YouTube for: bohemian rhapsody



### "VLC player not found"✓ Found: Queen - Bohemian Rhapsody (Official Video)| `status` | `st` | Show current playback information |**Note**: These hotkeys work globally, even when the terminal is not in focus!

- Install VLC: `winget install VideoLAN.VLC`

- Restart your terminal after installationℹ Downloading audio...

- Verify installation: `vlc --version`

✓ Downloaded: Queen - Bohemian Rhapsody (Official Video)

### "FFmpeg not found"

```✓ Now playing: Queen - Bohemian Rhapsody (Official Video).mp3

WARNING: ffmpeg not found

```### Library Management### Start the application:

**Solution**: Install FFmpeg and add it to your system PATH

mplayer> vol 80

### No Audio Output

- Check your system volumeℹ Volume set to 80%

- Use the `volume` command to adjust player volume: `vol 80`

- Make sure VLC is working: `vlc --version`

- Verify audio files exist in `cache/` or `saved/` folders

mplayer> speed 1.25| Command | Aliases | Description |## 💻 Terminal Commands

### Download Fails

```✓ Speed applied! Now playing at 1.25x

ERROR: Unable to download video

```(continues playing without restart!)|---------|---------|-------------|

**Solution**: Check your internet connection and try again. Some videos may be region-restricted or age-restricted.



### Database Errors

If you encounter database issues:mplayer> save| `list` | `ls` | List all songs in library with play counts |**Windows (recommended)**:

1. Backup your database: `mplayer.db.backup` is auto-created

2. Delete `mplayer.db` to start fresh (you'll lose playlists but not files)✓ Saved: Queen - Bohemian Rhapsody (Official Video).mp3

3. Restart the application to rebuild the database

```| `search <query>` | - | Fuzzy search your local music library |

### Songs Not Found in Playlist

- Use fuzzy search - exact names not required

- Check playlist contents with `show` command (when in context) or `pl show <name>`

- Songs must be in your library (`ls` to verify)### Example 2: Creating and Using a Playlist| `history` | `hist` | Show recently played songs |### Playback```bash



## ⚙️ Configuration```



### Change Download Qualitymplayer> pl create chill| `save [#]` | `s` | Save current song or song from history by number |

Edit `download.py`:

```python✓ Created playlist: chill

'preferredquality': '320',  # Higher quality MP3

```| `delete <#>` | `del` | Delete song from history by number |- `play <query>` or `p <query>` - Search and play (local first, then YouTube)run.bat



### Change Fuzzy Match Thresholdmplayer> pl add lofi chill

Edit `search.py`:

```pythonℹ Searching for song matching: lofi| `remove <name>` | `rm` | Remove song from library by name |

threshold=70  # Higher = stricter matching (0-100)

```✓ Added "Lofi Hip Hop Beats.mp3" to playlist "chill"



### Change Cache/Saved Directories- `pause` or `pa` - Pause playback# or

Edit paths in code (default: `cache/` and `saved/`)

mplayer> pl add jazz chill

## 💡 Tips & Tricks

✓ Added "Smooth Jazz Mix.mp3" to playlist "chill"### Playlist Management

1. **Save frequently played songs** to avoid re-downloading

2. **Use specific search terms** for better YouTube results

3. **The cache folder** is cleaned on exit - use `save` to keep files permanently

4. **Tab completion** works for all commands - start typing and press Tabmplayer> use chill- `resume` or `res` - Resume playback.\run.ps1

5. **Use arrow keys** to navigate command history

6. **Use command aliases** for faster typing: `p`, `pa`, `res`, `vol`, `st`, `s`, `ls`, `q`, `h`, `pl`mplayer/chill> show

7. **Speed changes are instant** - song continues from same position (0.1s response time!)

8. **Create playlists for different moods** - workout, chill, focus, party, etc.🎵 Playlist: chill| Command | Description |

9. **Use playlist context** (`use <playlist>`) to isolate operations to specific playlists

10. **Global hotkeys** (`Ctrl + ←/→`) respect your current playlist context  1. Lofi Hip Hop Beats.mp3 (12 plays)

11. **Fuzzy search everywhere** - typos are okay! "bohmian rapsodie" will find "Bohemian Rhapsody"

12. **Quick add to current playlist** - `use workout` then `add song` (playlist name not needed)  2. Smooth Jazz Mix.mp3 (5 plays)|---------|-------------|- `stop` - Stop playback```

13. **Navigation keys won't interfere with typing** - `Ctrl + Arrow` combinations are safe to use

14. **Context-aware remove** - In playlist context removes from playlist only; in global context deletes file

15. **Use `ls` in playlist context** - Still shows full library even when focused on a playlist

mplayer/chill> p lofi| `playlist create <name>` | Create a new playlist |

## 🎨 Features Highlights

✓ Found in playlist: Lofi Hip Hop Beats.mp3

### ⚡ Instant Performance

- VLC backend provides instant seeking (0.1s response time)✓ Now playing: Lofi Hip Hop Beats.mp3| `playlist list` | List all your playlists |- `next` - Play next song

- Real-time speed control without re-encoding audio

- Smooth playback at any speed (0.5x - 2.0x)(press Ctrl+→ to go to next song in playlist)

- Speed/seek changes don't interrupt playback

```| `playlist show <name>` | Show songs in a specific playlist |

### 🎯 Smart Search

- Fuzzy matching finds songs even with typos

- Local search first, automatic YouTube fallback

- Search through filenames intelligently### Example 3: Favorites Management| `playlist add <song> <playlist>` | Add a song to a playlist (fuzzy search) |- `prev` - Play previous song**Manual start**:

- Works in playlist context for scoped searches

```

### 📚 Playlist Power

- Unlimited custom playlistsmplayer> favorite bohemian| `playlist remove <song> <playlist>` | Remove a song from a playlist |

- Context-aware commands (prompt shows current playlist)

- Playlist-scoped navigation and playbackℹ Searching for song matching: bohemian

- Protected system playlists (Cache, Saved, Favorites, History)

- Fuzzy search for adding/removing songs✓ Added "Queen - Bohemian Rhapsody (Official Video).mp3" to Favorites| `playlist delete <name>` | Delete a playlist (cannot delete system playlists) |```bash

- Smart remove: playlist-only vs complete deletion



### 🎨 User-Friendly

- Colorful output with status icons (✓, ℹ, ✗, ⚠)mplayer> use Favorites| `playlist play <name>` | Play all songs from a playlist |

- Interactive command history (arrow keys)

- Tab completion for all commandsmplayer/Favorites> show

- Global hotkeys for hands-free control (won't interfere with typing!)

- Dynamic prompt shows current context🎵 Playlist: Favorites| `pl` | Short alias for `playlist` command |### Library Managementpython main.py

- Context-aware commands adapt to your workflow

  1. Queen - Bohemian Rhapsody (Official Video).mp3 (42 plays)

## 📜 License

  2. Eminem - Lose Yourself.mp3 (28 plays)

MIT License - feel free to use this project however you like!

  3. Linkin Park - Numb.mp3 (35 plays)

## 🙏 Acknowledgments

### Playlist Context- `list` or `ls` - List all downloaded songs```

- VLC Media Player team for amazing media framework

- yt-dlp developers for YouTube downloading capabilitiesmplayer/Favorites> pl play Favorites

- All the awesome Python library maintainers

✓ Playing playlist: Favorites (3 songs)

---

```

**Enjoy your music!** 🎵

| Command | Aliases | Description |- `search <query>` - Search local library

Made with ❤️ for music lovers and terminal enthusiasts!

### Example 4: Library Management

```|---------|---------|-------------|

mplayer> ls

📁 Cache Files:| `use <playlist>` | - | Switch to a playlist context (changes prompt) |- `history` or `hist` - Show play history### Available Commands:

  1. Song1.mp3 (1.2 MB) - 1 plays

  2. Song2.mp3 (3.4 MB) - 0 plays| `use` | - | Exit current playlist context (back to global) |



📁 Saved Files:| `add <song> [<playlist>]` | - | Quick add: uses current playlist if not specified |- `save [#]` or `s [#]` - Save current song or by history number

  1. Favorite1.mp3 (4.5 MB) - 15 plays

  2. Favorite2.mp3 (3.8 MB) - 8 plays| `show` | - | Show songs in current playlist (when in context) |



mplayer> history- `delete <#>` or `del <#>` - Delete song from history| Command | Description |

Recent Play History:

  1. Queen - Bohemian Rhapsody (Official Video).mp3### Favorites (Quick Access)

  2. Eminem - Lose Yourself.mp3

  3. Linkin Park - Numb.mp3- `remove <name>` or `rm <name>` - Remove song from library|---------|-------------|



mplayer> save 2| Command | Description |

✓ Saved: Eminem - Lose Yourself.mp3

|---------|-------------|| `play <query>` | Search and play media (checks local first, then YouTube) |

mplayer> delete 3

✓ Deleted from history: Linkin Park - Numb.mp3| `favorite <song>` | Add a song to Favorites playlist (fuzzy search) |

```

| `unfavorite <song>` | Remove a song from Favorites playlist |### Playback Control| `save` | Save current media to permanent storage |

## 📁 Project Structure



```

music player/### System Commands- `volume <0-100>` or `vol <0-100>` - Set volume| `list` | List all downloaded media files |

├── main.py           # Entry point

├── cli.py            # Interactive CLI with playlist context

├── player.py         # VLC media player wrapper

├── search.py         # Local fuzzy search engine| Command | Aliases | Description |- `speed <0.5-2.0>` - Set playback speed (1.0 = normal)| `search <query>` | Search for media in local storage |

├── download.py       # YouTube downloader (yt-dlp)

├── storage.py        # SQLite database manager|---------|---------|-------------|

├── utils.py          # Utility functions

├── mediakeys.py      # Global keyboard handler| `help` | `h` | Show help menu with all commands |- `status` or `st` - Show current playback info| `pause` or `pa` | Pause current playback |

├── requirements.txt  # Python dependencies

├── run.bat          # Windows launcher| `clear` | - | Clear the screen |

├── mplayer.db       # SQLite database (auto-created)

├── cache/           # Temporary downloads (auto-cleaned)| `exit` | `quit`, `q` | Exit the application || `resume` or `res` | Resume paused playback |

└── saved/           # Permanent storage

```



## 🗄️ Database Schema## 🎯 Playlist System Explained### Other| `stop` | Stop current playback |



```sql

-- Songs table

CREATE TABLE songs (### System Playlists (Auto-created)- `clear` - Clear screen| `status` or `st` | Show current playback status |

    song_id INTEGER PRIMARY KEY AUTOINCREMENT,

    title TEXT NOT NULL,- **Cache**: Temporarily downloaded songs (auto-cleaned on exit)

    filename TEXT NOT NULL UNIQUE,

    folder TEXT NOT NULL,- **Saved**: Permanently saved favorite songs- `help` or `h` - Show help| `volume <0-100>` or `vol` | Set volume level |

    file_size INTEGER,

    play_count INTEGER DEFAULT 0,- **Favorites**: Songs you've marked as favorites

    last_played TEXT,

    added_date TEXT DEFAULT CURRENT_TIMESTAMP- **History**: Your recently played songs (last 20)- `exit` or `quit` or `q` - Exit player| `speed <0.5-2.0>` | Set playback speed (1.0 = normal) |

);



-- Playlists table

CREATE TABLE playlists (### Custom Playlists| `clear` | Clear the screen |

    playlist_id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT NOT NULL UNIQUE,Create your own playlists for organizing music by mood, genre, or any category:

    is_system INTEGER DEFAULT 0,

    created_date TEXT DEFAULT CURRENT_TIMESTAMP```## 📁 Project Structure| `help` | Show help menu |

);

mplayer> playlist create workout

-- Playlist songs junction table

CREATE TABLE playlist_songs (✓ Created playlist: workout| `exit` or `quit` | Exit the application |

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    playlist_id INTEGER NOT NULL,

    song_id INTEGER NOT NULL,

    position INTEGER,mplayer> add eye of the tiger workout```

    added_date TEXT DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (playlist_id) REFERENCES playlists(playlist_id) ON DELETE CASCADE,✓ Added "Survivor - Eye Of The Tiger.mp3" to playlist "workout"

    FOREIGN KEY (song_id) REFERENCES songs(song_id) ON DELETE CASCADE,

    UNIQUE(playlist_id, song_id)```music player/### Example Session:

);

```



**Features:**### Playlist Context Mode├── main.py           # Entry point

- Automatic CASCADE deletes (removing a playlist removes all its songs associations)

- Play count tracking per songWhen you "use" a playlist, the prompt changes and commands respect that context:

- Last played timestamp

- System playlists (Cache, Saved, Favorites, History) are protected```├── cli.py            # Interactive CLI```

- File size tracking for storage management

mplayer> use workout

## 🔧 Dependencies

mplayer/workout> show├── player.py         # VLC player wrappermplayer> play bohemian rhapsody

- **python-vlc** (3.0.21203) - VLC media player bindings (instant seeking & speed control)

- **yt-dlp** (latest) - YouTube video/audio downloader🎵 Playlist: workout

- **rapidfuzz** (3.5.2) - Fast fuzzy string matching for search

- **prompt_toolkit** (3.0.43) - Interactive CLI with autocomplete  1. Survivor - Eye Of The Tiger.mp3 (3 plays)├── search.py         # Local search engineℹ Searching for: bohemian rhapsody

- **sqlite-utils** (3.35.2) - SQLite database utilities

- **colorama** (0.4.6) - Colored terminal output  2. Eminem - Lose Yourself.mp3 (8 plays)

- **keyboard** (0.13.5) - Global keyboard hotkey support

├── download.py       # YouTube downloaderℹ Not found locally, searching YouTube...

## 🐛 Troubleshooting

mplayer/workout> p lose

### "VLC player not found"

- Install VLC: `winget install VideoLAN.VLC`✓ Found in playlist: Eminem - Lose Yourself.mp3├── storage.py        # SQLite database managerℹ Searching YouTube for: bohemian rhapsody

- Restart your terminal after installation

- Verify installation: `vlc --version`✓ Now playing: Eminem - Lose Yourself.mp3



### "FFmpeg not found"├── utils.py          # Utility functions✓ Found: Queen - Bohemian Rhapsody (Official Video)

```

WARNING: ffmpeg not foundmplayer/workout> add rocky (automatically adds to "workout" playlist)

```

**Solution**: Install FFmpeg and add it to your system PATH├── mediakeys.py      # Global keyboard handlerℹ Downloading audio...



### No Audio Outputmplayer/workout> use

- Check your system volume

- Use the `volume` command to adjust player volume: `vol 80`mplayer> (back to global context)├── requirements.txt  # Dependencies✓ Downloaded: Queen - Bohemian Rhapsody (Official Video)

- Make sure VLC is working: `vlc --version`

- Verify audio files exist in `cache/` or `saved/` folders```



### Download Fails├── run.bat          # Windows launcher✓ Now playing: Queen - Bohemian Rhapsody (Official Video).mp3

```

ERROR: Unable to download video**In playlist context:**

```

**Solution**: Check your internet connection and try again. Some videos may be region-restricted or age-restricted.- `play <song>` searches ONLY within that playlist├── mplayer.db       # SQLite database



### Database Errors- `show` displays songs in current playlist

If you encounter database issues:

1. Backup your database: `mplayer.db.backup` is auto-created- `add <song>` adds to current playlist automatically├── cache/           # Downloaded songsmplayer> vol 80

2. Delete `mplayer.db` to start fresh (you'll lose playlists but not files)

3. Restart the application to rebuild the database- Global hotkeys (`.` and `,`) navigate within playlist only



### Songs Not Found in Playlist- `ls` still shows full library (for reference)└── saved/           # Saved favorite songsℹ Volume set to 80%

- Use fuzzy search - exact names not required

- Check playlist contents with `show` command (when in context) or `pl show <name>`

- Songs must be in your library (`ls` to verify)

## 📖 Usage Examples```

## ⚙️ Configuration



### Change Download Quality

Edit `download.py`:### Example 1: Basic Playbackmplayer> speed 1.25

```python

'preferredquality': '320',  # Higher quality MP3```

```

mplayer> p bohemian rhapsody## 🔧 Dependencies✓ Speed applied! Now playing at 1.25x

### Change Fuzzy Match Threshold

Edit `search.py`:ℹ Searching for: bohemian rhapsody

```python

threshold=70  # Higher = stricter matching (0-100)ℹ Not found locally, searching YouTube...(continues playing without restart!)

```

ℹ Searching YouTube for: bohemian rhapsody

### Change Cache/Saved Directories

Edit paths in code (default: `cache/` and `saved/`)✓ Found: Queen - Bohemian Rhapsody (Official Video)- **python-vlc** - VLC media player bindings (instant seeking & speed control)



## 💡 Tips & Tricksℹ Downloading audio...



1. **Save frequently played songs** to avoid re-downloading✓ Downloaded: Queen - Bohemian Rhapsody (Official Video)- **yt-dlp** - YouTube video/audio downloadermplayer> save

2. **Use specific search terms** for better YouTube results

3. **The cache folder** is cleaned on exit - use `save` to keep files permanently✓ Now playing: Queen - Bohemian Rhapsody (Official Video).mp3

4. **Tab completion** works for all commands - start typing and press Tab

5. **Use arrow keys** to navigate command history- **rapidfuzz** - Fast fuzzy string matching✓ Saved: Queen - Bohemian Rhapsody (Official Video).mp3

6. **Use command aliases** for faster typing: `p`, `pa`, `res`, `vol`, `st`, `s`, `ls`, `q`, `h`, `pl`

7. **Speed changes are instant** - song continues from same position (0.1s response time!)mplayer> vol 80

8. **Create playlists for different moods** - workout, chill, focus, party, etc.

9. **Use playlist context** (`use <playlist>`) to isolate operations to specific playlistsℹ Volume set to 80%- **prompt_toolkit** - Interactive CLI with autocomplete

10. **Global hotkeys** (`Ctrl + ←/→`) respect your current playlist context

11. **Fuzzy search everywhere** - typos are okay! "bohmian rapsodie" will find "Bohemian Rhapsody"

12. **Quick add to current playlist** - `use workout` then `add song` (playlist name not needed)

13. **Navigation keys won't interfere with typing** - `Ctrl + Arrow` combinations are safe to usemplayer> speed 1.25- **sqlite-utils** - SQLite database utilitiesmplayer> list



## 🎨 Features Highlights✓ Speed applied! Now playing at 1.25x



### ⚡ Instant Performance(continues playing without restart!)- **colorama** - Colored terminal output📁 Saved Files:

- VLC backend provides instant seeking (0.1s response time)

- Real-time speed control without re-encoding audio

- Smooth playback at any speed (0.5x - 2.0x)

- Speed/seek changes don't interrupt playbackmplayer> save- **keyboard** - Global keyboard hotkey support  1. Queen - Bohemian Rhapsody (Official Video).mp3 (7.23 MB)



### 🎯 Smart Search✓ Saved: Queen - Bohemian Rhapsody (Official Video).mp3

- Fuzzy matching finds songs even with typos

- Local search first, automatic YouTube fallback```

- Search through filenames intelligently

- Works in playlist context for scoped searches



### 📚 Playlist Power### Example 2: Creating and Using a Playlist## 🎯 Usage Examplesmplayer> exit

- Unlimited custom playlists

- Context-aware commands (prompt shows current playlist)```

- Playlist-scoped navigation and playback

- Protected system playlists (Cache, Saved, Favorites, History)mplayer> pl create chillℹ Exiting mplayer...

- Fuzzy search for adding/removing songs

✓ Created playlist: chill

### 🎨 User-Friendly

- Colorful output with status icons (✓, ℹ, ✗, ⚠)### Search and Playℹ Cleaning up cache files...

- Interactive command history (arrow keys)

- Tab completion for all commandsmplayer> pl add lofi chill

- Global hotkeys for hands-free control (won't interfere with typing!)

- Dynamic prompt shows current contextℹ Searching for song matching: lofi```✓ Cache cleaned



## 📜 License✓ Added "Lofi Hip Hop Beats.mp3" to playlist "chill"



MIT License - feel free to use this project however you like!mplayer> p lose yourself eminem✓ Goodbye! 👋



## 🙏 Acknowledgmentsmplayer> pl add jazz chill



- VLC Media Player team for amazing media framework✓ Added "Smooth Jazz Mix.mp3" to playlist "chill"ℹ Searching for: lose yourself eminem```

- yt-dlp developers for YouTube downloading capabilities

- All the awesome Python library maintainers



---mplayer> use chill✓ Found locally: Eminem - Lose Yourself.mp3



**Enjoy your music!** 🎵mplayer/chill> show



Made with ❤️ for music lovers and terminal enthusiasts!🎵 Playlist: chill✓ Now playing: Eminem - Lose Yourself.mp3## 📁 Project Structure


  1. Lofi Hip Hop Beats.mp3 (12 plays)

  2. Smooth Jazz Mix.mp3 (5 plays)```



mplayer/chill> p lofi```

✓ Found in playlist: Lofi Hip Hop Beats.mp3

✓ Now playing: Lofi Hip Hop Beats.mp3### Download from YouTubemplayer/

(press . to go to next song in playlist)

``````├── main.py          # Entry point



### Example 3: Favorites Managementmplayer> p bohemian rhapsody├── cli.py           # Interactive CLI interface

```

mplayer> favorite bohemianℹ Searching for: bohemian rhapsody├── search.py        # Local search functionality

ℹ Searching for song matching: bohemian

✓ Added "Queen - Bohemian Rhapsody (Official Video).mp3" to Favoritesℹ Not found locally, searching YouTube...├── download.py      # YouTube download manager



mplayer> use Favoritesℹ Downloading: Queen - Bohemian Rhapsody├── player.py        # VLC media player wrapper

mplayer/Favorites> show

🎵 Playlist: Favorites✓ Download complete!├── storage.py       # SQLite database manager

  1. Queen - Bohemian Rhapsody (Official Video).mp3 (42 plays)

  2. Eminem - Lose Yourself.mp3 (28 plays)✓ Now playing: Queen - Bohemian Rhapsody.mp3├── utils.py         # Utility functions

  3. Linkin Park - Numb.mp3 (35 plays)

```├── requirements.txt # Python dependencies

mplayer/Favorites> pl play Favorites

✓ Playing playlist: Favorites (3 songs)├── cache/          # Temporary downloads (auto-deleted)

```

### Save to Favorites├── saved/          # Permanent storage

### Example 4: Library Management

``````└── mplayer.db      # SQLite database (auto-created)

mplayer> ls

📁 Cache Files:mplayer> save```

  1. Song1.mp3 (1.2 MB) - 1 plays

  2. Song2.mp3 (3.4 MB) - 0 plays✓ Moved to saved: Eminem - Lose Yourself.mp3



📁 Saved Files:```## 🗄️ Database Schema

  1. Favorite1.mp3 (4.5 MB) - 15 plays

  2. Favorite2.mp3 (3.8 MB) - 8 plays



mplayer> history### View History```sql

Recent Play History:

  1. Queen - Bohemian Rhapsody (Official Video).mp3```CREATE TABLE media (

  2. Eminem - Lose Yourself.mp3

  3. Linkin Park - Numb.mp3mplayer> history    id INTEGER PRIMARY KEY AUTOINCREMENT,



mplayer> save 2Recent Play History:    title TEXT NOT NULL,

✓ Saved: Eminem - Lose Yourself.mp3

  1. Eminem - Lose Yourself.mp3    filename TEXT NOT NULL,

mplayer> delete 3

✓ Deleted from history: Linkin Park - Numb.mp3  2. Queen - Bohemian Rhapsody.mp3    saved INTEGER DEFAULT 0,

```

  3. Linkin Park - Numb.mp3    last_played TEXT,

## 📁 Project Structure

```    added_date TEXT DEFAULT CURRENT_TIMESTAMP

```

music player/);

├── main.py           # Entry point

├── cli.py            # Interactive CLI with playlist context### Control Playback Speed```

├── player.py         # VLC media player wrapper

├── search.py         # Local fuzzy search engine```

├── download.py       # YouTube downloader (yt-dlp)

├── storage.py        # SQLite database managermplayer> speed 1.5## 🔧 Troubleshooting

├── utils.py          # Utility functions

├── mediakeys.py      # Global keyboard handler✓ ⚡ Speed: 1.0x → 1.5x

├── requirements.txt  # Python dependencies

├── run.bat          # Windows launcher```### Pygame Audio Issues

├── mplayer.db       # SQLite database (auto-created)

├── cache/           # Temporary downloads (auto-cleaned)```

└── saved/           # Permanent storage

```## ⚙️ Configurationpygame.error: No available audio device



## 🗄️ Database Schema```



```sql### VLC Installation**Solution**: Make sure your audio drivers are working and restart the application

-- Songs table

CREATE TABLE songs (The player requires VLC media player for instant seeking and speed control. Install it using:

    song_id INTEGER PRIMARY KEY AUTOINCREMENT,

    title TEXT NOT NULL,```powershell### FFmpeg Not Found

    filename TEXT NOT NULL UNIQUE,

    folder TEXT NOT NULL,winget install VideoLAN.VLC```

    file_size INTEGER,

    play_count INTEGER DEFAULT 0,```WARNING: ffmpeg not found

    last_played TEXT,

    added_date TEXT DEFAULT CURRENT_TIMESTAMP```

);

### Audio Quality**Solution**: Install FFmpeg and add it to your system PATH

-- Playlists table

CREATE TABLE playlists (By default, songs are downloaded in MP3 format with best audio quality. This is configured in `download.py`.

    playlist_id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT NOT NULL UNIQUE,### Download Fails

    is_system INTEGER DEFAULT 0,

    created_date TEXT DEFAULT CURRENT_TIMESTAMP## 🐛 Troubleshooting```

);

ERROR: Unable to download video

-- Playlist songs junction table

CREATE TABLE playlist_songs (### "VLC player not found"```

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    playlist_id INTEGER NOT NULL,- Install VLC: `winget install VideoLAN.VLC`**Solution**: Check your internet connection and try again. Some videos may be restricted.

    song_id INTEGER NOT NULL,

    position INTEGER,- Restart your terminal after installation

    added_date TEXT DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (playlist_id) REFERENCES playlists(playlist_id) ON DELETE CASCADE,### No Audio Output

    FOREIGN KEY (song_id) REFERENCES songs(song_id) ON DELETE CASCADE,

    UNIQUE(playlist_id, song_id)### "Keyboard module requires admin"- Check your system volume

);

```- Run PowerShell as Administrator- Use the `volume` command to adjust player volume



**Features:**- Or disable global hotkeys (they're optional)- Make sure pygame audio is initialized properly

- Automatic CASCADE deletes (removing a playlist removes all its songs associations)

- Play count tracking per song- Note: pygame only supports MP3, OGG, and WAV formats

- Last played timestamp

- System playlists (Cache, Saved, Favorites, History) are protected### Songs not playing

- File size tracking for storage management

- Check if VLC is installed: `vlc --version`## 🎨 Customization

## 🔧 Dependencies

- Verify audio files exist in `cache/` or `saved/` folders

- **python-vlc** (3.0.21203) - VLC media player bindings (instant seeking & speed control)

- **yt-dlp** (latest) - YouTube video/audio downloader### Change Download Location

- **rapidfuzz** (3.5.2) - Fast fuzzy string matching for search

- **prompt_toolkit** (3.0.43) - Interactive CLI with autocomplete### Keyboard stops workingEdit the directories in `cli.py`:

- **sqlite-utils** (3.35.2) - SQLite database utilities

- **colorama** (0.4.6) - Colored terminal output- This issue has been fixed! The app now uses specific hotkey registration instead of global keyboard hooks```python

- **keyboard** (0.13.5) - Global keyboard hotkey support

- If you still experience issues, restart the application (not your PC)self.cache_dir = "path/to/cache"

## 🐛 Troubleshooting

self.saved_dir = "path/to/saved"

### "VLC player not found"

- Install VLC: `winget install VideoLAN.VLC`## 📝 Notes```

- Restart your terminal after installation

- Verify installation: `vlc --version`



### "FFmpeg not found"- Downloaded songs are stored in `cache/` folder### Change Audio Quality

```

WARNING: ffmpeg not found- Saved favorites are moved to `saved/` folderEdit `download.py`:

```

**Solution**: Install FFmpeg and add it to your system PATH- Database file: `mplayer.db` (SQLite)```python



### No Audio Output- All commands support tab completion'preferredquality': '320',  # Higher quality

- Check your system volume

- Use the `volume` command to adjust player volume: `vol 80`- History is limited to last 20 songs```

- Make sure VLC is working: `vlc --version`

- Verify audio files exist in `cache/` or `saved/` folders- Global hotkeys work even when terminal is minimized



### Download Fails- Hotkeys don't interfere with normal keyboard usage### Change Fuzzy Match Threshold

```

ERROR: Unable to download videoEdit `search.py`:

```

**Solution**: Check your internet connection and try again. Some videos may be region-restricted or age-restricted.## 🎨 Features Highlights```python



### Database Errorsthreshold=70  # Higher = stricter matching

If you encounter database issues:

1. Backup your database: `mplayer.db.backup` is auto-created### Instant Performance```

2. Delete `mplayer.db` to start fresh (you'll lose playlists but not files)

3. Restart the application to rebuild the database- ⚡ VLC backend provides instant seeking (0.1s)



### Songs Not Found in Playlist- ⚡ Real-time speed control without re-encoding## 📝 Dependencies

- Use fuzzy search - exact names not required

- Check playlist contents with `show` command (when in context) or `pl show <name>`- ⚡ Smooth playback at any speed (0.5x - 2.0x)

- Songs must be in your library (`ls` to verify)

- **yt-dlp**: YouTube downloading

## ⚙️ Configuration

### Smart Search- **pygame**: Media playback

### Change Download Quality

Edit `download.py`:- 🔍 Fuzzy matching finds songs even with typos- **pydub**: Real-time speed control (no restart needed!)

```python

'preferredquality': '320',  # Higher quality MP3- 🎯 Local search first, YouTube fallback- **rapidfuzz**: Fuzzy string matching

```

- 📝 Search through filenames intelligently- **prompt_toolkit**: Interactive CLI

### Change Fuzzy Match Threshold

Edit `search.py`:- **sqlite-utils**: Database utilities

```python

threshold=70  # Higher = stricter matching (0-100)### User-Friendly- **colorama**: Colored terminal output

```

- 🎨 Colorful output with status icons (✓, ℹ, ✗, ⚠)

### Change Cache/Saved Directories

Edit paths in code (default: `cache/` and `saved/`)- 📊 Interactive command history## 🤝 Contributing



## 💡 Tips & Tricks- ⌨️ Tab completion for all commands



1. **Save frequently played songs** to avoid re-downloading- 🎹 Global hotkeys for hands-free controlFeel free to fork, modify, and submit pull requests!

2. **Use specific search terms** for better YouTube results

3. **The cache folder** is cleaned on exit - use `save` to keep files permanently

4. **Tab completion** works for all commands - start typing and press Tab

5. **Use arrow keys** to navigate command history## 📜 License## 📄 License

6. **Use command aliases** for faster typing: `p`, `pa`, `res`, `vol`, `st`, `s`, `ls`, `q`, `h`, `pl`

7. **Speed changes are instant** - song continues from same position (0.1s response time!)

8. **Create playlists for different moods** - workout, chill, focus, party, etc.

9. **Use playlist context** (`use <playlist>`) to isolate operations to specific playlistsThis project is open source and available for personal use.MIT License - feel free to use this project however you like!

10. **Global hotkeys** (`.` and `,`) respect your current playlist context

11. **Fuzzy search everywhere** - typos are okay! "bohmian rapsodie" will find "Bohemian Rhapsody"

12. **Quick add to current playlist** - `use workout` then `add song` (playlist name not needed)

---## 🙏 Acknowledgments

## 🎨 Features Highlights



### ⚡ Instant Performance

- VLC backend provides instant seeking (0.1s response time)**Enjoy your music!** 🎵- VLC Media Player team

- Real-time speed control without re-encoding audio

- Smooth playback at any speed (0.5x - 2.0x)- yt-dlp developers

- Speed/seek changes don't interrupt playback- All the awesome Python library maintainers



### 🎯 Smart Search## 💡 Tips

- Fuzzy matching finds songs even with typos

- Local search first, automatic YouTube fallback1. **Save frequently played songs** to avoid re-downloading

- Search through filenames intelligently2. **Use specific search terms** for better YouTube results

- Works in playlist context for scoped searches3. **The cache folder** is cleaned on exit - use `save` to keep files

4. **Tab completion** works for all commands

### 📚 Playlist Power5. **Use arrow keys** to navigate command history

- Unlimited custom playlists6. **Use command aliases** for faster typing: `p`, `pa`, `res`, `vol`, `st`, `s`, `ls`, `q`, `h`

- Context-aware commands (prompt shows current playlist)7. **Adjust playback speed** with `speed 1.5` - changes apply IMMEDIATELY without restart!

- Playlist-scoped navigation and playback8. **Speed changes seamlessly** - song continues from same position

- Protected system playlists (Cache, Saved, Favorites, History)9. **Run with run.bat** on Windows for better display

- Fuzzy search for adding/removing songs

---

### 🎨 User-Friendly

- Colorful output with status icons (✓, ℹ, ✗, ⚠)Made with ❤️ for music lovers and terminal enthusiasts!

- Interactive command history (arrow keys)
- Tab completion for all commands
- Global hotkeys for hands-free control
- Dynamic prompt shows current context

## 📜 License

MIT License - feel free to use this project however you like!

## 🙏 Acknowledgments

- VLC Media Player team for amazing media framework
- yt-dlp developers for YouTube downloading capabilities
- All the awesome Python library maintainers

---

**Enjoy your music!** 🎵

Made with ❤️ for music lovers and terminal enthusiasts!

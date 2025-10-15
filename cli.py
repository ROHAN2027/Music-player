"""
Command-line interface for mplayer
Handles user input, command parsing, and interactive shell
"""

import os
import shutil
from prompt_toolkit import PromptSession
from prompt_toolkit.completion import WordCompleter
from prompt_toolkit.history import InMemoryHistory
from prompt_toolkit.styles import Style
from colorama import Fore, Style as ColoramaStyle

from utils import (
    print_success, print_error, print_info, print_warning, 
    print_header, format_size, clear_screen
)
from search import SearchManager
from download import DownloadManager
from player import MediaPlayer
from storage import StorageManager
from mediakeys import MediaKeyHandler


class MPlayerCLI:
    """Interactive command-line interface for mplayer"""
    
    def __init__(self):
        self.search_manager = SearchManager()
        self.download_manager = DownloadManager()
        self.player = MediaPlayer()
        self.storage = StorageManager()
        
        # Cleanup and sync on startup
        self.storage.cleanup_missing_files()
        self.storage.sync_filesystem_to_db()
        
        self.cache_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cache')
        self.saved_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'saved')
        
        self.current_file = None
        self.current_title = None
        self.current_playlist = None  # Current active playlist context
        
        # Setup command completion with aliases
        self.commands = ['play', 'save', 'list', 'search', 'pause', 'resume', 
                        'stop', 'status', 'volume', 'vol', 'speed', 'delete', 'remove',
                        'history', 'next', 'prev', 'help', 'clear', 'exit', 'quit',
                        'playlist', 'favorite', 'unfavorite', 'use', 'stats']
        self.completer = WordCompleter(self.commands, ignore_case=True)
        
        # Play history for quick save/delete
        self.play_history = []  # List of (filepath, title) tuples
        
        # Media key handler
        self.media_keys = MediaKeyHandler(self)
        
        # Command aliases
        self.aliases = {
            'vol': 'volume',
            'p': 'play',
            'pa': 'pause',
            'res': 'resume',
            's': 'save',
            'ls': 'list',
            'q': 'quit',
            'add': 'playlist_add',  # Quick add to playlist
            'pl': 'playlist',       # Short alias for playlist
            'h': 'help',
            'st': 'status',
            'del': 'delete',
            'rm': 'delete',
            'hist': 'history',
        }
        
        # Setup prompt session
        self.history = InMemoryHistory()
        self.session = PromptSession(
            completer=self.completer,
            history=self.history,
        )
    
    def show_banner(self):
        """Display welcome banner"""
        print_header("🎵 MPlayer - Terminal Media Player 🎵")
        print(f"{Fore.CYAN}Type 'help' for available commands{ColoramaStyle.RESET_ALL}\n")
    
    def show_help(self):
        """Display help menu"""
        print_header("Available Commands")
        
        print(f"  {Fore.YELLOW}Playback:{ColoramaStyle.RESET_ALL}")
        playback_cmds = [
            ("play <query>", "Search and play media (local first, then YouTube) [alias: p]"),
            ("pause", "Pause current playback [alias: pa]"),
            ("resume", "Resume paused playback [alias: res]"),
            ("stop", "Stop current playback"),
            ("next", "Play next song from library"),
            ("prev", "Play previous song from library"),
            ("status", "Show current playback status [alias: st]"),
            ("volume <0-100>", "Set volume level [alias: vol]"),
            ("speed <0.5-2.0>", "Set playback speed (1.0 = normal)"),
        ]
        for cmd, desc in playback_cmds:
            print(f"    {Fore.GREEN}{cmd:22s}{ColoramaStyle.RESET_ALL} - {desc}")
        
        print(f"\n  {Fore.YELLOW}Library:{ColoramaStyle.RESET_ALL}")
        library_cmds = [
            ("list", "List all downloaded media files [alias: ls]"),
            ("search <query>", "Search for media in local storage"),
            ("history", "Show recently played songs [alias: hist]"),
            ("save [#]", "Save current or cache file by list number [alias: s]"),
            ("delete <#>", "Delete song from history by number [alias: del, rm]"),
            ("remove <name>", "Context-aware: In playlist=remove from playlist, Global=delete file"),
        ]
        for cmd, desc in library_cmds:
            print(f"    {Fore.GREEN}{cmd:22s}{ColoramaStyle.RESET_ALL} - {desc}")
        
        print(f"\n  {Fore.YELLOW}Playlists:{ColoramaStyle.RESET_ALL}")
        playlist_cmds = [
            ("playlist", "List all playlists [alias: pl]"),
            ("playlist create <n>", "Create new playlist"),
            ("playlist show <n>", "Show songs in playlist"),
            ("show", "Show current playlist songs (in context)"),
            ("playlist play <n>", "Play entire playlist"),
            ("add <song> <pl>", "Add song to playlist (fuzzy search)"),
            ("favorite [song]", "Add song to Favorites"),
            ("unfavorite <song>", "Remove song from Favorites"),
            ("use <playlist>", "Switch to playlist context"),
            ("stats", "Show play statistics"),
        ]
        for cmd, desc in playlist_cmds:
            print(f"    {Fore.GREEN}{cmd:22s}{ColoramaStyle.RESET_ALL} - {desc}")
        
        print(f"\n  {Fore.YELLOW}System:{ColoramaStyle.RESET_ALL}")
        system_cmds = [
            ("clear", "Clear the screen"),
            ("help", "Show this help menu [alias: h]"),
            ("exit/quit", "Exit the application [alias: q]"),
        ]
        for cmd, desc in system_cmds:
            print(f"    {Fore.GREEN}{cmd:22s}{ColoramaStyle.RESET_ALL} - {desc}")
        print()
    
    def handle_play(self, query):
        """Handle play command"""
        if not query:
            print_error("Usage: play <song/video name or query>")
            return
        
        # If in playlist context, search only within that playlist
        if self.current_playlist:
            print_info(f"Searching in playlist '{self.current_playlist}': {query}")
            
            # Get songs from current playlist
            songs = self.storage.get_playlist_songs(self.current_playlist)
            if not songs:
                print_warning(f"Playlist '{self.current_playlist}' is empty")
                return
            
            # Create searchable list of filenames
            from rapidfuzz import fuzz, process
            playlist_files = [(filename, os.path.join(os.path.dirname(os.path.abspath(__file__)), folder, filename)) 
                            for _, _, filename, folder, _, _ in songs]
            
            # Fuzzy search within playlist
            matches = process.extract(
                query,
                [f[0] for f in playlist_files],
                scorer=fuzz.partial_ratio,
                score_cutoff=60,
                limit=1
            )
            
            if not matches:
                print_error(f"'{query}' not found in playlist '{self.current_playlist}'")
                print_info(f"Tip: Use 'show' to see songs in this playlist, or 'use' to exit playlist context")
                return
            
            # Get the matched file
            matched_filename = matches[0][0]
            for fname, fpath in playlist_files:
                if fname == matched_filename:
                    filename = fname
                    filepath = fpath
                    break
            
            print_success(f"Found in playlist: {filename}")
        else:
            # Global search
            print_info(f"Searching for: {query}")
            
            # First, search locally
            local_match = self.search_manager.get_best_match(query)
            
            if not local_match:
                # Not found locally, download from YouTube
                print_info("Not found locally, searching YouTube...")
                success, filepath, title = self.download_manager.download_audio(query)
                
                if success:
                    # Add to database
                    filename = os.path.basename(filepath)
                    folder = 'cache' if 'cache' in filepath else 'saved'
                    self.storage.add_song(title, filename, folder)
                    
                    # Play the file
                    if self.player.play(filepath):
                        self.current_file = filepath
                        self.current_title = title
                        self.storage.update_last_played(filename)
                        
                        # Add to play history
                        self.play_history.append((filepath, title))
                        if len(self.play_history) > 20:
                            self.play_history.pop(0)
                return
            
            filename, filepath = local_match
            print_success(f"Found locally: {filename}")
        
        # Play the file
        if self.player.play(filepath):
            self.current_file = filepath
            self.current_title = filename.rsplit('.', 1)[0]
            self.storage.update_last_played(filename)
            
            # Add to play history
            self.play_history.append((filepath, self.current_title))
            if len(self.play_history) > 20:
                self.play_history.pop(0)
    
    def handle_save(self, args=""):
        """Handle save command - save current, by list number (list:#), or by history number"""
        if not args:
            # Save current file
            if not self.current_file:
                print_error("No media currently loaded. Play something first!")
                return
            
            filepath = self.current_file
            title = self.current_title
        else:
            # Check if it's a list number (list:# or just # for cache)
            if args.startswith('list:') or args.isdigit():
                try:
                    # Get list number
                    if args.startswith('list:'):
                        list_num = int(args.split(':')[1]) - 1
                    else:
                        list_num = int(args) - 1
                    
                    # Get all cache files
                    files = self.search_manager.list_all_files()
                    cache_files = files['cache']
                    
                    if list_num < 0 or list_num >= len(cache_files):
                        print_error(f"Invalid cache file number. Use 'ls' to see files.")
                        print_info(f"💡 Tip: Use 'save list:{list_num+1}' to save from cache list")
                        return
                    
                    filename, filepath, size = cache_files[list_num]
                    title = filename.rsplit('.', 1)[0]
                    
                except (ValueError, IndexError):
                    print_error("Usage: save [list:#] - save current or by cache list number")
                    print_info("💡 Example: 'save list:1' or 'save 1' to save first cache file")
                    return
            else:
                print_error("Usage: save [list:#] - save current or by cache list number")
                print_info("💡 Example: 'save' (current) or 'save 1' (first in cache)")
                return
        
        # Check if file is already in saved directory
        if 'saved' in filepath:
            print_warning("This file is already saved!")
            return
        
        # Copy file from cache to saved
        filename = os.path.basename(filepath)
        saved_path = os.path.join(self.saved_dir, filename)
        
        try:
            # If this is the currently playing file, we need to handle it carefully
            was_playing = self.current_file == filepath
            is_playing = self.player.is_playing
            current_position = None
            current_speed = 1.0
            
            if was_playing and is_playing:
                # Save playback state
                try:
                    current_position = self.player.vlc_player.get_time() / 1000.0  # Convert to seconds
                    current_speed = self.player.get_speed()
                except:
                    pass
                # Stop playback to release file lock
                self.player.stop()
            
            # Copy file to saved directory
            shutil.copy2(filepath, saved_path)
            self.storage.mark_as_saved(filename)
            
            # Delete the cache file
            if os.path.exists(filepath) and 'cache' in filepath:
                try:
                    os.remove(filepath)
                except PermissionError:
                    # File might still be locked, wait a moment and retry
                    import time
                    time.sleep(0.5)
                    try:
                        os.remove(filepath)
                    except:
                        print_warning(f"⚠ Could not delete cache file immediately. Will be cleaned on exit.")
            
            # Update current file path
            if was_playing:
                self.current_file = saved_path
                
                # Resume playback from saved location
                if is_playing:
                    if self.player.play(saved_path):
                        if current_position:
                            # Seek to previous position
                            try:
                                self.player.vlc_player.set_time(int(current_position * 1000))
                                self.player.set_speed(current_speed)
                            except:
                                pass
            
            print_success(f"Saved: {title}")
        except Exception as e:
            print_error(f"Failed to save file: {e}")
    
    def handle_history(self):
        """Show play history"""
        if not self.play_history:
            print_warning("No songs in history. Play something first!")
            return
        
        print_header("Play History (Recent Songs)")
        for i, (filepath, title) in enumerate(reversed(self.play_history), 1):
            location = "saved" if "saved" in filepath else "cache"
            location_color = Fore.GREEN if location == "saved" else Fore.YELLOW
            marker = "▶" if filepath == self.current_file else " "
            print(f"  {marker} {i}. {title}")
            print(f"     {location_color}[{location}]{ColoramaStyle.RESET_ALL}")
        print()
        print_info("Tip: Use 'save <#>' to save a specific song or 'delete <#>' to remove it")
    
    def handle_delete(self, args):
        """Handle delete command - remove by history number"""
        if not args:
            print_error("Usage: delete <#> (history number)")
            return
        
        try:
            index = int(args) - 1
            # Reverse index since history is shown reversed
            actual_index = len(self.play_history) - 1 - index
            
            if actual_index < 0 or actual_index >= len(self.play_history):
                print_error(f"Invalid history number. Use 'history' to see available songs.")
                return
            
            filepath, title = self.play_history[actual_index]
            
            # Don't delete currently playing file
            if filepath == self.current_file:
                print_error("Cannot delete currently playing song. Stop it first!")
                return
            
            # Delete the file
            if os.path.exists(filepath):
                os.remove(filepath)
                print_success(f"Deleted: {title}")
                
                # Remove from database
                filename = os.path.basename(filepath)
                self.storage.delete_song(filename)
                
                # Remove from history
                self.play_history.pop(actual_index)
            else:
                print_error("File not found")
                
        except ValueError:
            print_error("Usage: delete <#> (history number)")
    
    def handle_remove(self, name):
        """Handle remove command - context-aware deletion
        - In playlist context: Remove song from that playlist only
        - In global context: Delete song file and from all playlists
        """
        if not name:
            if self.current_playlist:
                print_error("Usage: remove <song name> (removes from current playlist)")
            else:
                print_error("Usage: remove <song name> (deletes file from everywhere)")
            return
        
        # If in playlist context, only remove from that playlist
        if self.current_playlist:
            from rapidfuzz import fuzz
            
            # Get songs in current playlist
            songs = self.storage.get_playlist_songs(self.current_playlist)
            
            if not songs:
                print_error(f"Playlist '{self.current_playlist}' is empty")
                return
            
            # Fuzzy search within playlist
            best_match = None
            best_score = 0
            
            for song_id, title, filename, folder, size, play_count in songs:
                score = fuzz.partial_ratio(name.lower(), filename.lower())
                if score > best_score:
                    best_score = score
                    best_match = (song_id, title, filename, folder)
            
            if best_score < 50:
                print_error(f"'{name}' not found in playlist '{self.current_playlist}'")
                return
            
            song_id, title, filename, folder = best_match
            
            # Remove from playlist
            if self.storage.remove_song_from_playlist(filename, self.current_playlist):
                print_success(f"✓ Removed '{filename}' from playlist '{self.current_playlist}'")
                print_info(f"ℹ File still exists in library. Use global 'remove' to delete completely.")
            else:
                print_error(f"Failed to remove from playlist")
            return
        
        # Global context: Delete file completely from everywhere
        # Check if it's a selection from previous multiple matches (remove:# format)
        if name.startswith('remove:') or (name.isdigit() and hasattr(self, '_last_remove_matches')):
            try:
                if name.startswith('remove:'):
                    index = int(name.split(':')[1]) - 1
                else:
                    index = int(name) - 1
                
                if not hasattr(self, '_last_remove_matches') or not self._last_remove_matches:
                    print_error("No previous search results. Use 'remove <song name>' first")
                    return
                
                if index < 0 or index >= len(self._last_remove_matches):
                    print_error(f"Invalid selection. Choose 1-{len(self._last_remove_matches)}")
                    return
                
                filename, score, filepath = self._last_remove_matches[index]
                # Clear cache after use
                self._last_remove_matches = None
            except (ValueError, IndexError):
                print_error("Invalid selection number")
                return
        else:
            # Search for the file with higher threshold
            results = self.search_manager.search_local(name, threshold=70)
            
            if not results:
                print_error(f"No songs found matching: {name}")
                print_info("💡 Tip: Try using more specific keywords from the song name")
                return
            
            if len(results) > 1:
                print_warning("Multiple matches found:")
                for i, (filename, score, filepath) in enumerate(results[:5], 1):
                    location = "saved" if "saved" in filepath else "cache"
                    print(f"  {i}. {filename} [{location}]")
                print_info("💡 Use 'remove <#>' to select, or be more specific")
                # Store matches for selection
                self._last_remove_matches = results[:5]
                return
            
            # Single match found
            filename, score, filepath = results[0]
            # Clear any previous matches
            self._last_remove_matches = None
        
        # Don't delete currently playing file
        if filepath == self.current_file:
            print_error("Cannot delete currently playing song. Stop it first!")
            return
        
        # Confirm and delete file + database entry (CASCADE removes from all playlists)
        if os.path.exists(filepath):
            os.remove(filepath)
            print_success(f"🗑 Deleted: {filename}")
            
            # Remove from database (CASCADE deletes from all playlists automatically)
            self.storage.delete_song(filename)
            print_info(f"ℹ Removed from all playlists and database")
            
            # Remove from history if present
            self.play_history = [(p, t) for p, t in self.play_history if p != filepath]
        else:
            print_error("File not found")
    
    def handle_list(self):
        """Handle list command"""
        files = self.search_manager.list_all_files()
        
        if not files['cache'] and not files['saved']:
            print_warning("No media files found")
            return
        
        print_header("Media Library")
        
        if files['saved']:
            print(f"\n{Fore.GREEN}📁 Saved Files:{ColoramaStyle.RESET_ALL}")
            for i, (filename, filepath, size) in enumerate(files['saved'], 1):
                print(f"  {i}. {filename} ({format_size(size)})")
        
        if files['cache']:
            print(f"\n{Fore.YELLOW}📁 Cache Files:{ColoramaStyle.RESET_ALL}")
            for i, (filename, filepath, size) in enumerate(files['cache'], 1):
                print(f"  {i}. {filename} ({format_size(size)})")
        print()
    
    def handle_search(self, query):
        """Handle search command"""
        if not query:
            print_error("Usage: search <query>")
            return
        
        results = self.search_manager.search_local(query, threshold=50)
        
        if not results:
            print_warning(f"No results found for: {query}")
            return
        
        print_header(f"Search Results for '{query}'")
        
        for i, (filename, score, filepath) in enumerate(results, 1):
            location = "saved" if "saved" in filepath else "cache"
            location_color = Fore.GREEN if location == "saved" else Fore.YELLOW
            print(f"  {i}. {filename}")
            print(f"     {location_color}[{location}]{ColoramaStyle.RESET_ALL} - Match: {score}%")
        print()
    
    def handle_status(self):
        """Handle status command"""
        status = self.player.get_status()
        volume = self.player.get_volume()
        
        print_info(f"Status: {status}")
        print_info(f"Volume: {volume}%")
        
        if self.current_title:
            print_info(f"Current: {self.current_title}")
    
    def handle_volume(self, level):
        """Handle volume command"""
        if not level:
            volume = self.player.get_volume()
            print_info(f"Current volume: {volume}%")
            return
        
        try:
            volume = int(level)
            self.player.set_volume(volume)
        except ValueError:
            print_error("Volume must be a number between 0 and 100")
    
    def handle_speed(self, speed):
        """Handle speed command"""
        if not speed:
            speed_val = self.player.get_speed()
            print_info(f"Current speed: {speed_val}x")
            return
        
        try:
            speed_val = float(speed)
            if speed_val < 0.5 or speed_val > 2.0:
                print_error("Speed must be between 0.5 and 2.0")
                return
            self.player.set_speed(speed_val)
        except ValueError:
            print_error("Speed must be a number between 0.5 and 2.0")
    
    def cleanup_cache(self):
        """Clean up cache files that weren't saved"""
        try:
            if os.path.exists(self.cache_dir):
                cache_files = os.listdir(self.cache_dir)
                if cache_files:
                    print_info("Cleaning up cache files...")
                    for filename in cache_files:
                        filepath = os.path.join(self.cache_dir, filename)
                        try:
                            os.remove(filepath)
                        except Exception:
                            pass
                    print_success("Cache cleaned")
        except Exception as e:
            print_error(f"Failed to clean cache: {e}")
    
    # ============ PLAYLIST HANDLERS ============
    
    def handle_playlist(self, args):
        """Handle playlist commands"""
        if not args:
            # List all playlists
            playlists = self.storage.get_all_playlists()
            if not playlists:
                print_info("No playlists found")
                return
            
            print_header("📚 Playlists")
            for pid, name, is_system, created, song_count in playlists:
                system_tag = " [System]" if is_system else ""
                print(f"  • {Fore.CYAN}{name}{ColoramaStyle.RESET_ALL}{system_tag} ({song_count} songs)")
            return
        
        parts = args.split(maxsplit=1)
        subcmd = parts[0].lower()
        subargs = parts[1] if len(parts) > 1 else ""
        
        if subcmd == 'create':
            if not subargs:
                print_error("Usage: playlist create <name>")
                return
            playlist_id = self.storage.create_playlist(subargs)
            if playlist_id:
                print_success(f"Created playlist: {subargs}")
        
        elif subcmd == 'list':
            playlists = self.storage.get_all_playlists()
            print_header("📚 Playlists")
            for pid, name, is_system, created, song_count in playlists:
                system_tag = " [System]" if is_system else ""
                print(f"  • {Fore.CYAN}{name}{ColoramaStyle.RESET_ALL}{system_tag} ({song_count} songs)")
        
        elif subcmd == 'show':
            if not subargs:
                print_error("Usage: playlist show <name>")
                return
            
            # Check if playlist exists
            actual_name = self.storage.get_playlist_name_case_insensitive(subargs)
            if not actual_name:
                print_error(f"Playlist not found: {subargs}")
                print_info("Use 'playlist' or 'pl' to see all playlists")
                return
            
            songs = self.storage.get_playlist_songs(actual_name)
            if not songs:
                print_info(f"Playlist '{actual_name}' is empty")
                return
            print_header(f"🎵 Playlist: {actual_name}")
            for i, (song_id, title, filename, folder, size, play_count) in enumerate(songs, 1):
                print(f"  {i}. {Fore.GREEN}{title}{ColoramaStyle.RESET_ALL} ({play_count} plays)")
        
        elif subcmd == 'add':
            # playlist add <song> <playlist>
            if not subargs:
                print_error("Usage: playlist add <song_title> <playlist_name>")
                return
            parts = subargs.rsplit(' ', 1)
            if len(parts) < 2:
                print_error("Usage: playlist add <song_title> <playlist_name>")
                return
            song_query, playlist_name = parts
            
            # Use fuzzy search for song
            results = self.search_manager.search(song_query)
            if not results:
                print_error(f"Song not found: {song_query}")
                return
            
            # Get best match
            filename, filepath, size = results[0]
            title = filename.rsplit('.', 1)[0]
            
            # Check if song exists in database, if not add it
            song = self.storage.get_song_by_filename(filename)
            if not song:
                folder = 'cache' if 'cache' in filepath else 'saved'
                self.storage.add_song(title, filename, folder, size)
            
            # Add to playlist
            if self.storage.add_song_to_playlist(filename, playlist_name):
                print_success(f"✓ Added '{title}' to playlist '{playlist_name}'")
        
        elif subcmd == 'remove':
            # playlist remove <song> <playlist>
            if not subargs:
                print_error("Usage: playlist remove <song_title> <playlist_name>")
                return
            parts = subargs.rsplit(' ', 1)
            if len(parts) < 2:
                print_error("Usage: playlist remove <song_title> <playlist_name>")
                return
            song_query, playlist_name = parts
            
            # Use fuzzy search
            results = self.search_manager.search(song_query)
            if not results:
                print_error(f"Song not found: {song_query}")
                return
            
            filename, filepath, size = results[0]
            title = filename.rsplit('.', 1)[0]
            
            if self.storage.remove_song_from_playlist(filename, playlist_name):
                print_success(f"✓ Removed '{title}' from playlist '{playlist_name}'")
        
        elif subcmd == 'delete':
            if not subargs:
                print_error("Usage: playlist delete <name>")
                return
            if self.storage.delete_playlist(subargs):
                print_success(f"Deleted playlist: {subargs}")
                if self.current_playlist == subargs:
                    self.current_playlist = None
        
        elif subcmd == 'play':
            if not subargs:
                print_error("Usage: playlist play <name>")
                return
            songs = self.storage.get_playlist_songs(subargs)
            if not songs:
                print_error(f"Playlist '{subargs}' is empty or doesn't exist")
                return
            # Play first song
            song_id, title, filename, folder, size, play_count = songs[0]
            filepath = os.path.join(os.path.dirname(os.path.abspath(__file__)), folder, filename)
            if self.player.play(filepath):
                self.current_file = filepath
                self.current_title = title
                self.storage.update_last_played(filename)
                print_success(f"Playing playlist: {subargs}")
                print_info(f"Now playing: {title}")
        
        else:
            print_error(f"Unknown playlist command: {subcmd}")
            print_info("Available: create, list, show, add, remove, delete, play")
    
    def handle_quick_add(self, args):
        """Quick add song to playlist: add <song> [<playlist>]"""
        if not args:
            print_error("Usage: add <song_title> [<playlist_name>]")
            if self.current_playlist:
                print_info(f"Tip: Currently in '{self.current_playlist}', you can just use: add <song>")
            return
        
        # If in playlist context and only song name provided, use current playlist
        parts = args.rsplit(' ', 1)
        if len(parts) == 1 and self.current_playlist:
            song_query = args
            playlist_name = self.current_playlist
        elif len(parts) >= 2:
            song_query, playlist_name = parts
        else:
            print_error("Usage: add <song_title> <playlist_name>")
            print_info("Or use 'use <playlist>' to set context, then: add <song>")
            return
        
        # Use fuzzy search for song
        results = self.search_manager.search(song_query)
        if not results:
            print_error(f"Song not found: {song_query}")
            return
        
        # Get best match
        filename, filepath, size = results[0]
        title = filename.rsplit('.', 1)[0]
        
        # Check if song exists in database, if not add it
        song = self.storage.get_song_by_filename(filename)
        if not song:
            folder = 'cache' if 'cache' in filepath else 'saved'
            self.storage.add_song(title, filename, folder, size)
        
        # Add to playlist
        if self.storage.add_song_to_playlist(filename, playlist_name):
            print_success(f"✓ Added '{title}' to playlist '{playlist_name}'")
    
    def handle_favorite(self, args):
        """Add current or specified song to Favorites playlist"""
        if not args:
            # Add current song
            if not self.current_file:
                print_error("No song is currently playing")
                return
            filename = os.path.basename(self.current_file)
            title = self.current_title
        else:
            # Use fuzzy search for song
            results = self.search_manager.search(args)
            if not results:
                print_error(f"Song not found: {args}")
                return
            filename, filepath, size = results[0]
            title = filename.rsplit('.', 1)[0]
            
            # Check if song exists in database, if not add it
            song = self.storage.get_song_by_filename(filename)
            if not song:
                folder = 'cache' if 'cache' in filepath else 'saved'
                self.storage.add_song(title, filename, folder, size)
        
        if self.storage.add_song_to_playlist(filename, 'Favorites'):
            print_success(f"❤️  Added to Favorites: {title}")
    
    def handle_unfavorite(self, args):
        """Remove song from Favorites playlist"""
        if not args:
            print_error("Usage: unfavorite <song_title>")
            return
        
        # Use fuzzy search for song
        results = self.search_manager.search(args)
        if not results:
            print_error(f"Song not found: {args}")
            return
        
        filename, filepath, size = results[0]
        title = filename.rsplit('.', 1)[0]
        
        if self.storage.remove_song_from_playlist(filename, 'Favorites'):
            print_success(f"💔 Removed from Favorites: {title}")
    
    def handle_show(self):
        """Show songs in current playlist (shortcut)"""
        if not self.current_playlist:
            print_error("No active playlist. Use 'use <playlist>' first")
            print_info("Or use: playlist show <name>")
            return
        
        songs = self.storage.get_playlist_songs(self.current_playlist)
        if not songs:
            print_info(f"Playlist '{self.current_playlist}' is empty")
            return
        
        print_header(f"🎵 Playlist: {self.current_playlist}")
        for i, (song_id, title, filename, folder, size, play_count) in enumerate(songs, 1):
            print(f"  {i}. {Fore.GREEN}{title}{ColoramaStyle.RESET_ALL} ({play_count} plays)")
    
    def handle_use_playlist(self, args):
        """Set current playlist context (case-insensitive)"""
        if not args:
            if self.current_playlist:
                print_info(f"Current playlist: {self.current_playlist}")
                self.current_playlist = None
                print_info("Cleared playlist context")
            else:
                print_info("No active playlist. Use: use <playlist_name>")
            return
        
        # Verify playlist exists (case-insensitive)
        actual_name = self.storage.get_playlist_name_case_insensitive(args)
        if not actual_name:
            print_error(f"Playlist not found: {args}")
            return
        
        self.current_playlist = actual_name
        print_success(f"Switched to playlist: {actual_name}")
    
    def handle_stats(self):
        """Show statistics"""
        songs = self.storage.get_all_songs()
        playlists = self.storage.get_all_playlists()
        
        total_songs = len(songs)
        total_size = sum(s[4] or 0 for s in songs)
        total_plays = sum(s[5] for s in songs)
        
        print_header("📊 Statistics")
        print(f"  Total Songs: {Fore.CYAN}{total_songs}{ColoramaStyle.RESET_ALL}")
        print(f"  Total Size: {Fore.CYAN}{format_size(total_size)}{ColoramaStyle.RESET_ALL}")
        print(f"  Total Plays: {Fore.CYAN}{total_plays}{ColoramaStyle.RESET_ALL}")
        print(f"  Playlists: {Fore.CYAN}{len(playlists)}{ColoramaStyle.RESET_ALL}")
        
        # Most played
        if songs:
            most_played = sorted(songs, key=lambda x: x[5], reverse=True)[:5]
            print(f"\n  {Fore.YELLOW}🔥 Most Played:{ColoramaStyle.RESET_ALL}")
            for i, (sid, title, fname, folder, size, plays, last) in enumerate(most_played, 1):
                if plays > 0:
                    print(f"    {i}. {title} ({plays} plays)")
    
    def run(self):
        """Main CLI loop"""
        self.show_banner()
        
        # Start media key listener
        self.media_keys.start()
        
        try:
            while True:
                try:
                    # Dynamic prompt based on current playlist context
                    if self.current_playlist:
                        prompt_text = f"mplayer/{self.current_playlist}> "
                    else:
                        prompt_text = "mplayer> "
                    
                    # Get user input
                    user_input = self.session.prompt(prompt_text).strip()
                    
                    if not user_input:
                        continue
                    
                    # Parse command
                    parts = user_input.split(maxsplit=1)
                    command = parts[0].lower()
                    args = parts[1] if len(parts) > 1 else ""
                    
                    # Handle command aliases
                    if command in self.aliases:
                        command = self.aliases[command]
                    
                    # Execute command
                    if command in ['exit', 'quit']:
                        print_info("Exiting mplayer...")
                        break
                    
                    elif command == 'help':
                        self.show_help()
                    
                    elif command == 'clear':
                        clear_screen()
                        self.show_banner()
                    
                    elif command == 'play':
                        self.handle_play(args)
                    
                    elif command == 'save':
                        self.handle_save(args)
                    
                    elif command in ['delete', 'del', 'rm']:
                        self.handle_delete(args)
                    
                    elif command == 'remove':
                        self.handle_remove(args)
                    
                    elif command in ['history', 'hist']:
                        self.handle_history()
                    
                    elif command == 'list':
                        self.handle_list()
                    
                    elif command == 'search':
                        self.handle_search(args)
                    
                    elif command == 'pause':
                        self.player.pause()
                    
                    elif command == 'resume':
                        self.player.resume()
                    
                    elif command == 'stop':
                        self.player.stop()
                        self.current_file = None
                        self.current_title = None
                    
                    elif command == 'status':
                        self.handle_status()
                    
                    elif command == 'volume':
                        self.handle_volume(args)
                    
                    elif command == 'speed':
                        self.handle_speed(args)
                    
                    elif command == 'next':
                        self.media_keys._handle_next_song()
                    
                    elif command == 'prev':
                        self.media_keys._handle_previous_song()
                    
                    elif command == 'playlist':
                        self.handle_playlist(args)
                    
                    elif command == 'favorite':
                        self.handle_favorite(args)
                    
                    elif command == 'unfavorite':
                        self.handle_unfavorite(args)
                    
                    elif command == 'use':
                        self.handle_use_playlist(args)
                    
                    elif command == 'stats':
                        self.handle_stats()
                    
                    elif command == 'playlist_add':
                        # Quick add: add <song> <playlist>
                        self.handle_quick_add(args)
                    
                    elif command == 'show':
                        # Quick show: show songs in current playlist
                        self.handle_show()
                    
                    else:
                        print_error(f"Unknown command: {command}")
                        print_info("Type 'help' for available commands")
                
                except KeyboardInterrupt:
                    print("\n")
                    print_warning("Press Ctrl+C again or type 'exit' to quit")
                    continue
                
                except EOFError:
                    break
        
        finally:
            # Cleanup
            self.media_keys.stop()
            self.player.cleanup()
            self.cleanup_cache()
            print_success("Goodbye! 👋")

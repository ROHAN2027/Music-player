"""
Global media key support for mplayer
Handles keyboard media keys for playback control
"""

import keyboard as kb_module
from utils import print_info, print_success, print_warning


class MediaKeyHandler:
    """Handles global media key events using keyboard module"""
    
    def __init__(self, cli_instance):
        self.cli = cli_instance
        self.running = False
    
    def start(self):
        """Start listening for media keys"""
        try:
            self.running = True
            self._start_keyboard_module()
            print_success("Media key support enabled! Use Shift/Ctrl/Alt + keys for control")
        except Exception as e:
            print_warning(f"Could not enable media keys: {e}")
    
    def _start_keyboard_module(self):
        """Start using keyboard module with hotkey registration"""
        print_info("🔧 Using keyboard module for hotkeys")
        
        # Track last action time to prevent spam
        import time
        self.last_action_time = {}
        self.cooldown = 0.3  # 300ms cooldown between actions
        
        def can_execute(action_name):
            """Check if enough time has passed since last action"""
            current_time = time.time()
            last_time = self.last_action_time.get(action_name, 0)
            if current_time - last_time >= self.cooldown:
                self.last_action_time[action_name] = current_time
                return True
            return False
        
        # Register specific hotkeys (doesn't block keyboard!)
        try:
            # Navigation with Ctrl+Arrows
            kb_module.add_hotkey('ctrl+right', lambda: can_execute('next') and self._handle_next_song())
            kb_module.add_hotkey('ctrl+left', lambda: can_execute('prev') and self._handle_previous_song())
            
            # Seeking with Shift
            kb_module.add_hotkey('shift+right', lambda: can_execute('seek_fwd') and self._handle_seek_forward())
            kb_module.add_hotkey('shift+left', lambda: can_execute('seek_back') and self._handle_seek_backward())
            
            # Speed control with Ctrl+Up/Down
            kb_module.add_hotkey('ctrl+up', lambda: can_execute('speed_up') and self._handle_speed_up())
            kb_module.add_hotkey('ctrl+down', lambda: can_execute('speed_down') and self._handle_speed_down())
            
            # Play/pause with F9
            kb_module.add_hotkey('f9', lambda: can_execute('play_pause') and self._handle_play_pause())
            
            print_info("✓ Keyboard listener active")
            print_info("✓ Controls: Ctrl+Left/Right (prev/next), Shift+Left/Right (seek), Ctrl+Up/Down (speed), F9 (play/pause)")
        except Exception as e:
            print_warning(f"Failed to register hotkeys: {e}")
    
    def stop(self):
        """Stop listening for media keys"""
        self.running = False
        try:
            kb_module.unhook_all()
            kb_module.unhook_all_hotkeys()
        except:
            pass
    
    def _handle_play_pause(self):
        """Toggle play/pause"""
        if self.cli.player.is_playing:
            if self.cli.player.is_paused:
                self.cli.player.resume()
            else:
                self.cli.player.pause()
    
    def _handle_next_song(self):
        """Play next song from current playlist or library"""
        import os
        
        # If in playlist context, get songs from that playlist
        if self.cli.current_playlist:
            songs = self.cli.storage.get_playlist_songs(self.cli.current_playlist)
            if not songs:
                print_warning(f"⚠ Playlist '{self.cli.current_playlist}' is empty")
                return
            
            # Convert to (filename, filepath, size) format
            base_dir = os.path.dirname(os.path.abspath(__file__))
            combined = []
            for song_id, title, filename, folder, size, play_count in songs:
                filepath = os.path.join(base_dir, folder, filename)
                combined.append((filename, filepath, size or 0))
        else:
            # Get all files from cache and saved
            all_files = self.cli.search_manager.list_all_files()
            combined = all_files['cache'] + all_files['saved']
        
        if not combined:
            print_warning("⚠ No songs available")
            return
        
        # If no current file, play first song
        if not self.cli.current_file:
            filename, filepath, size = combined[0]
            title = filename.rsplit('.', 1)[0]
            if self.cli.player.play(filepath):
                self.cli.current_file = filepath
                self.cli.current_title = title
                self.cli.play_history.append((filepath, title))
                self.cli.storage.update_last_played(filename)
                context = f" [{self.cli.current_playlist}]" if self.cli.current_playlist else ""
                print_success(f"⏭ Playing{context}: {title}")
            return
        
        # Find current file in the list
        current_index = -1
        for i, (filename, filepath, size) in enumerate(combined):
            if filepath == self.cli.current_file:
                current_index = i
                break
        
        # Get next file (circular)
        next_index = (current_index + 1) % len(combined)
        filename, filepath, size = combined[next_index]
        title = filename.rsplit('.', 1)[0]
        
        # Play it
        if self.cli.player.play(filepath):
            self.cli.current_file = filepath
            self.cli.current_title = title
            self.cli.play_history.append((filepath, title))
            if len(self.cli.play_history) > 20:
                self.cli.play_history.pop(0)
            self.cli.storage.update_last_played(filename)
            context = f" [{self.cli.current_playlist}]" if self.cli.current_playlist else ""
            print_success(f"⏭ Next{context}: {title}")
    
    def _handle_previous_song(self):
        """Play previous song from current playlist or library"""
        import os
        
        # If in playlist context, get songs from that playlist
        if self.cli.current_playlist:
            songs = self.cli.storage.get_playlist_songs(self.cli.current_playlist)
            if not songs:
                print_warning(f"⚠ Playlist '{self.cli.current_playlist}' is empty")
                return
            
            # Convert to (filename, filepath, size) format
            base_dir = os.path.dirname(os.path.abspath(__file__))
            combined = []
            for song_id, title, filename, folder, size, play_count in songs:
                filepath = os.path.join(base_dir, folder, filename)
                combined.append((filename, filepath, size or 0))
        else:
            # Get all files from cache and saved
            all_files = self.cli.search_manager.list_all_files()
            combined = all_files['cache'] + all_files['saved']
        
        if not combined:
            print_warning("⚠ No songs available")
            return
        
        # If no current file, play last song
        if not self.cli.current_file:
            filename, filepath, size = combined[-1]
            title = filename.rsplit('.', 1)[0]
            if self.cli.player.play(filepath):
                self.cli.current_file = filepath
                self.cli.current_title = title
                self.cli.play_history.append((filepath, title))
                self.cli.storage.update_last_played(filename)
                context = f" [{self.cli.current_playlist}]" if self.cli.current_playlist else ""
                print_success(f"⏮ Playing{context}: {title}")
            return
        
        # Find current file in the list
        current_index = -1
        for i, (filename, filepath, size) in enumerate(combined):
            if filepath == self.cli.current_file:
                current_index = i
                break
        
        # Get previous file (circular)
        prev_index = (current_index - 1) % len(combined)
        filename, filepath, size = combined[prev_index]
        title = filename.rsplit('.', 1)[0]
        
        # Play it
        if self.cli.player.play(filepath):
            self.cli.current_file = filepath
            self.cli.current_title = title
            self.cli.play_history.append((filepath, title))
            if len(self.cli.play_history) > 20:
                self.cli.play_history.pop(0)
            self.cli.storage.update_last_played(filename)
            context = f" [{self.cli.current_playlist}]" if self.cli.current_playlist else ""
            print_success(f"⏮ Previous{context}: {title}")
    
    def _handle_seek_forward(self):
        """Seek forward 10 seconds"""
        if self.cli.player.is_playing:
            self.cli.player.seek_forward(10)
    
    def _handle_seek_backward(self):
        """Seek backward 10 seconds"""
        if self.cli.player.is_playing:
            self.cli.player.seek_backward(10)
    
    def _handle_speed_up(self):
        """Increase playback speed"""
        if self.cli.player.is_playing:
            current_speed = self.cli.player.get_speed()
            new_speed = min(2.0, current_speed + 0.25)
            self.cli.player.set_speed(new_speed)
    
    def _handle_speed_down(self):
        """Decrease playback speed"""
        if self.cli.player.is_playing:
            current_speed = self.cli.player.get_speed()
            new_speed = max(0.5, current_speed - 0.25)
            self.cli.player.set_speed(new_speed)

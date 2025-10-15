"""
Media player functionality for mplayer
Handles playing audio/video files using python-vlc for fast seeking and speed control
"""

import os
import time
from threading import Thread

try:
    import vlc
    HAS_VLC = True
except ImportError:
    HAS_VLC = False

from utils import print_info, print_error, print_success, print_warning


class MediaPlayer:
    """Manages media playback using VLC for fast seeking and speed control"""
    
    def __init__(self):
        self.current_file = None
        self.is_playing = False
        self.is_paused = False
        self.volume_level = 70
        self.playback_speed = 1.0
        self.player = None
        self.instance = None
        
        if HAS_VLC:
            try:
                # Create VLC instance
                self.instance = vlc.Instance('--no-video')
                self.player = self.instance.media_player_new()
                self.player.audio_set_volume(self.volume_level)
                print_success("✓ Using VLC player (instant seeking & speed control!)")
            except Exception as e:
                print_error(f"Failed to initialize VLC: {e}")
                print_warning("Download VLC from: https://www.videolan.org/vlc/")
                self.player = None
        else:
            print_error("VLC not found!")
            print_warning("")
            print_warning("=" * 70)
            print_warning("VLC INSTALLATION REQUIRED")
            print_warning("=" * 70)
            print_warning("")
            print_warning("DOWNLOAD VLC:")
            print_warning("1. Go to: https://www.videolan.org/vlc/")
            print_warning("2. Click 'Download VLC'")
            print_warning("3. Run installer (it will add VLC to PATH automatically)")
            print_warning("4. Restart MPlayer")
            print_warning("")
            print_warning("=" * 70)
    
    def play(self, filepath):
        """Play a media file instantly"""
        try:
            if not self.player:
                print_error("VLC player not initialized")
                return False
            
            if not os.path.exists(filepath):
                print_error(f"File not found: {filepath}")
                return False
            
            # Stop current playback if any
            if self.is_playing:
                self.stop()
            
            # Load and play
            media = self.instance.media_new(filepath)
            self.player.set_media(media)
            self.player.play()
            
            # Wait for player to start
            time.sleep(0.1)
            
            # Set speed
            self.player.set_rate(self.playback_speed)
            
            self.current_file = filepath
            self.is_playing = True
            self.is_paused = False
            
            filename = os.path.basename(filepath)
            print_success(f"Now playing: {filename}")
            
            if self.playback_speed != 1.0:
                print_info(f"Speed: {self.playback_speed}x")
            
            return True
            
        except Exception as e:
            print_error(f"Playback failed: {e}")
            return False
    
    def pause(self):
        """Pause playback"""
        if self.player and self.is_playing and not self.is_paused:
            self.player.pause()
            self.is_paused = True
            print_info("Playback paused")
            return True
        return False
    
    def resume(self):
        """Resume playback"""
        if self.player and self.is_playing and self.is_paused:
            self.player.pause()  # VLC pause toggles
            self.is_paused = False
            print_info("Playback resumed")
            return True
        return False
    
    def stop(self):
        """Stop playback"""
        if self.player and self.is_playing:
            self.player.stop()
            self.is_playing = False
            self.is_paused = False
            print_info("Playback stopped")
            return True
        return False
    
    def get_state(self):
        """Get current player state"""
        if not self.is_playing:
            return "Stopped"
        elif self.is_paused:
            return "Paused"
        elif self.player and self.player.is_playing():
            return "Playing"
        else:
            return "Ended"
    
    def is_active(self):
        """Check if player is currently playing"""
        return self.is_playing and (self.player.is_playing() or self.is_paused)
    
    def get_position(self):
        """Get current playback position in seconds"""
        if self.player and self.is_playing:
            try:
                # VLC returns position in milliseconds
                pos_ms = self.player.get_time()
                return pos_ms / 1000.0 if pos_ms > 0 else 0
            except:
                return 0
        return 0
    
    def get_length(self):
        """Get total media length in seconds"""
        if self.player and self.is_playing:
            try:
                length_ms = self.player.get_length()
                return length_ms / 1000.0 if length_ms > 0 else 0
            except:
                return 0
        return 0
    
    def seek_forward(self, seconds):
        """Seek forward by seconds - INSTANT with VLC!"""
        if not self.player or not self.is_playing:
            print_warning("No song playing")
            return
        
        try:
            # Get current position
            current_ms = self.player.get_time()
            if current_ms < 0:
                current_ms = 0
            
            # Calculate new position
            new_ms = current_ms + (seconds * 1000)
            
            # Set new position
            self.player.set_time(int(new_ms))
            
            # Show position
            pos_sec = new_ms / 1000.0
            print_success(f"⏩ Seeked to {int(pos_sec//60)}:{int(pos_sec%60):02d}")
        except Exception as e:
            print_error(f"Seek failed: {e}")
    
    def seek_backward(self, seconds):
        """Seek backward by seconds - INSTANT with VLC!"""
        if not self.player or not self.is_playing:
            print_warning("No song playing")
            return
        
        try:
            # Get current position
            current_ms = self.player.get_time()
            if current_ms < 0:
                current_ms = 0
            
            # Calculate new position
            new_ms = max(0, current_ms - (seconds * 1000))
            
            # Set new position
            self.player.set_time(int(new_ms))
            
            # Show position
            pos_sec = new_ms / 1000.0
            print_success(f"⏪ Seeked to {int(pos_sec//60)}:{int(pos_sec%60):02d}")
        except Exception as e:
            print_error(f"Seek failed: {e}")
    
    def get_volume(self):
        """Get current volume (0-100)"""
        return self.volume_level
    
    def set_volume(self, volume):
        """Set volume (0-100)"""
        volume = max(0, min(100, volume))
        self.volume_level = volume
        if self.player:
            self.player.audio_set_volume(volume)
        print_info(f"Volume: {volume}%")
    
    def volume_up(self, step=10):
        """Increase volume"""
        self.set_volume(self.volume_level + step)
    
    def volume_down(self, step=10):
        """Decrease volume"""
        self.set_volume(self.volume_level - step)
    
    def get_speed(self):
        """Get current playback speed"""
        return self.playback_speed
    
    def set_speed(self, speed):
        """Set playback speed (0.5 to 2.0) - INSTANT with VLC!"""
        speed = max(0.5, min(2.0, speed))
        old_speed = self.playback_speed
        self.playback_speed = speed
        
        if not self.player or not self.is_playing:
            print_info(f"Speed set to {speed}x (will apply to next playback)")
            return
        
        try:
            # VLC changes speed instantly!
            self.player.set_rate(speed)
            print_success(f"⚡ Speed: {old_speed}x → {speed}x")
        except Exception as e:
            print_error(f"Failed to change speed: {e}")
    
    def speed_up(self, step=0.25):
        """Increase playback speed"""
        current = self.get_speed()
        new_speed = min(2.0, current + step)
        self.set_speed(new_speed)
    
    def speed_down(self, step=0.25):
        """Decrease playback speed"""
        current = self.get_speed()
        new_speed = max(0.5, current - step)
        self.set_speed(new_speed)
    
    def cleanup(self):
        """Cleanup resources"""
        if self.player:
            try:
                self.player.stop()
                self.player.release()
            except:
                pass
        if self.instance:
            try:
                self.instance.release()
            except:
                pass

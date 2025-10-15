"""
Database storage manager for mplayer
Handles SQLite database operations for tracking media files and playlists
"""

import sqlite3
import os
from datetime import datetime
from utils import get_base_dir, print_error, print_success, print_info


class StorageManager:
    """Manages SQLite database for media tracking with playlist support"""
    
    def __init__(self):
        self.db_path = os.path.join(get_base_dir(), 'mplayer.db')
        self._init_database()
        self._create_system_playlists()
    
    def _init_database(self):
        """Initialize the database and create tables if they don't exist"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.execute("PRAGMA foreign_keys = ON")  # Enable foreign keys
            cursor = conn.cursor()
            
            # Songs table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS songs (
                    song_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    filename TEXT NOT NULL,
                    folder TEXT NOT NULL,
                    file_size INTEGER,
                    play_count INTEGER DEFAULT 0,
                    last_played TIMESTAMP,
                    added_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Playlists table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS playlists (
                    playlist_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT UNIQUE NOT NULL,
                    is_system INTEGER DEFAULT 0,
                    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Playlist-Songs mapping table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS playlist_songs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    playlist_id INTEGER NOT NULL,
                    song_id INTEGER NOT NULL,
                    position INTEGER,
                    added_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (playlist_id) REFERENCES playlists(playlist_id) ON DELETE CASCADE,
                    FOREIGN KEY (song_id) REFERENCES songs(song_id) ON DELETE CASCADE,
                    UNIQUE(playlist_id, song_id)
                )
            ''')
            
            # Create indexes for better performance
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_songs_folder ON songs(folder)')
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_songs_title ON songs(title)')
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_playlist_songs_playlist ON playlist_songs(playlist_id)')
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_playlist_songs_song ON playlist_songs(song_id)')
            
            conn.commit()
            conn.close()
        except Exception as e:
            print_error(f"Failed to initialize database: {e}")
    
    def _create_system_playlists(self):
        """Create system playlists if they don't exist"""
        system_playlists = [
            ('Cache', 1),
            ('Saved', 1),
            ('Favorites', 1),
            ('History', 1)
        ]
        
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            for name, is_system in system_playlists:
                cursor.execute('''
                    INSERT OR IGNORE INTO playlists (name, is_system)
                    VALUES (?, ?)
                ''', (name, is_system))
            
            conn.commit()
            conn.close()
        except Exception as e:
            print_error(f"Failed to create system playlists: {e}")
    
    # ============ SONG OPERATIONS ============
    
    def add_song(self, title, filename, folder, file_size=None):
        """Add a new song to the database"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.execute("PRAGMA foreign_keys = ON")
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO songs (title, filename, folder, file_size, last_played)
                VALUES (?, ?, ?, ?, ?)
            ''', (title, filename, folder, file_size, datetime.now().isoformat()))
            
            song_id = cursor.lastrowid
            
            # Auto-add to Cache or Saved playlist
            playlist_name = 'Cache' if folder == 'cache' else 'Saved'
            cursor.execute('SELECT playlist_id FROM playlists WHERE name = ?', (playlist_name,))
            playlist = cursor.fetchone()
            
            if playlist:
                cursor.execute('''
                    INSERT OR IGNORE INTO playlist_songs (playlist_id, song_id)
                    VALUES (?, ?)
                ''', (playlist[0], song_id))
            
            conn.commit()
            conn.close()
            return song_id
        except Exception as e:
            print_error(f"Failed to add song to database: {e}")
            return None
    
    def update_last_played(self, filename):
        """Update the last played timestamp and play count"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                UPDATE songs 
                SET last_played = ?, play_count = play_count + 1
                WHERE filename = ?
            ''', (datetime.now().isoformat(), filename))
            
            # Add to History playlist (keep last 20)
            cursor.execute('SELECT song_id FROM songs WHERE filename = ?', (filename,))
            song = cursor.fetchone()
            
            if song:
                song_id = song[0]
                cursor.execute('SELECT playlist_id FROM playlists WHERE name = ?', ('History',))
                history = cursor.fetchone()
                
                if history:
                    playlist_id = history[0]
                    
                    # Remove if already exists (to update position)
                    cursor.execute('''
                        DELETE FROM playlist_songs 
                        WHERE playlist_id = ? AND song_id = ?
                    ''', (playlist_id, song_id))
                    
                    # Add to top
                    cursor.execute('''
                        INSERT INTO playlist_songs (playlist_id, song_id, position)
                        VALUES (?, ?, 0)
                    ''', (playlist_id, song_id))
                    
                    # Keep only last 20 in history
                    cursor.execute('''
                        DELETE FROM playlist_songs
                        WHERE id IN (
                            SELECT id FROM playlist_songs
                            WHERE playlist_id = ?
                            ORDER BY added_date DESC
                            LIMIT -1 OFFSET 20
                        )
                    ''', (playlist_id,))
            
            conn.commit()
            conn.close()
        except Exception as e:
            print_error(f"Failed to update last played: {e}")
    
    def move_to_saved(self, filename):
        """Move song from cache to saved folder"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.execute("PRAGMA foreign_keys = ON")
            cursor = conn.cursor()
            
            # Update folder
            cursor.execute('''
                UPDATE songs SET folder = 'saved' WHERE filename = ?
            ''', (filename,))
            
            # Get song_id
            cursor.execute('SELECT song_id FROM songs WHERE filename = ?', (filename,))
            song = cursor.fetchone()
            
            if song:
                song_id = song[0]
                
                # Remove from Cache playlist
                cursor.execute('''
                    DELETE FROM playlist_songs 
                    WHERE song_id = ? AND playlist_id = (
                        SELECT playlist_id FROM playlists WHERE name = 'Cache'
                    )
                ''', (song_id,))
                
                # Add to Saved playlist
                cursor.execute('''
                    INSERT OR IGNORE INTO playlist_songs (playlist_id, song_id)
                    SELECT playlist_id, ? FROM playlists WHERE name = 'Saved'
                ''', (song_id,))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print_error(f"Failed to mark as saved: {e}")
            return False
    
    def get_all_songs(self):
        """Get all songs from the database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT song_id, title, filename, folder, file_size, play_count, last_played
                FROM songs
                ORDER BY last_played DESC
            ''')
            
            results = cursor.fetchall()
            conn.close()
            return results
        except Exception as e:
            print_error(f"Failed to retrieve songs: {e}")
            return []
    
    def get_song_by_filename(self, filename):
        """Get song entry by filename"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT song_id, title, filename, folder, file_size, play_count, last_played
                FROM songs
                WHERE filename = ?
            ''', (filename,))
            
            result = cursor.fetchone()
            conn.close()
            return result
        except Exception as e:
            print_error(f"Failed to retrieve song: {e}")
            return None
    
    def delete_song(self, filename):
        """Delete a song from the database (CASCADE deletes playlist entries)"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.execute("PRAGMA foreign_keys = ON")
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM songs WHERE filename = ?', (filename,))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print_error(f"Failed to delete song: {e}")
            return False
    
    def mark_as_saved(self, filename):
        """Mark a song as saved (move from Cache to Saved playlist)"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.execute("PRAGMA foreign_keys = ON")
            cursor = conn.cursor()
            
            # Update the folder field to 'saved'
            cursor.execute('''
                UPDATE songs
                SET folder = 'saved'
                WHERE filename = ?
            ''', (filename,))
            
            # Get song_id
            cursor.execute('SELECT song_id FROM songs WHERE filename = ?', (filename,))
            song = cursor.fetchone()
            
            if song:
                song_id = song[0]
                
                # Get Cache and Saved playlist IDs
                cursor.execute('SELECT playlist_id FROM playlists WHERE name = ?', ('Cache',))
                cache_pl = cursor.fetchone()
                cursor.execute('SELECT playlist_id FROM playlists WHERE name = ?', ('Saved',))
                saved_pl = cursor.fetchone()
                
                if cache_pl and saved_pl:
                    # Remove from Cache playlist
                    cursor.execute('''
                        DELETE FROM playlist_songs
                        WHERE playlist_id = ? AND song_id = ?
                    ''', (cache_pl[0], song_id))
                    
                    # Add to Saved playlist
                    cursor.execute('''
                        INSERT OR IGNORE INTO playlist_songs (playlist_id, song_id)
                        VALUES (?, ?)
                    ''', (saved_pl[0], song_id))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print_error(f"Failed to mark song as saved: {e}")
            return False
    
    # ============ PLAYLIST OPERATIONS ============
    
    def get_playlist_name_case_insensitive(self, name):
        """Get the actual playlist name (case-insensitive lookup)"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('SELECT name FROM playlists WHERE LOWER(name) = LOWER(?)', (name,))
            result = cursor.fetchone()
            conn.close()
            
            return result[0] if result else None
        except Exception as e:
            print_error(f"Failed to lookup playlist: {e}")
            return None
    
    def create_playlist(self, name):
        """Create a new user playlist"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO playlists (name, is_system)
                VALUES (?, 0)
            ''', (name,))
            
            playlist_id = cursor.lastrowid
            conn.commit()
            conn.close()
            return playlist_id
        except sqlite3.IntegrityError:
            print_error(f"Playlist '{name}' already exists")
            return None
        except Exception as e:
            print_error(f"Failed to create playlist: {e}")
            return None
    
    def get_all_playlists(self):
        """Get all playlists"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT playlist_id, name, is_system, created_date,
                       (SELECT COUNT(*) FROM playlist_songs WHERE playlist_id = playlists.playlist_id) as song_count
                FROM playlists
                ORDER BY is_system DESC, name ASC
            ''')
            
            results = cursor.fetchall()
            conn.close()
            return results
        except Exception as e:
            print_error(f"Failed to retrieve playlists: {e}")
            return []
    
    def get_playlist_by_name(self, name):
        """Get playlist by name"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT playlist_id, name, is_system FROM playlists WHERE name = ?
            ''', (name,))
            
            result = cursor.fetchone()
            conn.close()
            return result
        except Exception as e:
            print_error(f"Failed to retrieve playlist: {e}")
            return None
    
    def get_playlist_songs(self, playlist_name):
        """Get all songs in a playlist (case-insensitive)"""
        try:
            # Get actual playlist name
            actual_name = self.get_playlist_name_case_insensitive(playlist_name)
            if not actual_name:
                return []
            
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT s.song_id, s.title, s.filename, s.folder, s.file_size, s.play_count
                FROM songs s
                JOIN playlist_songs ps ON s.song_id = ps.song_id
                JOIN playlists p ON ps.playlist_id = p.playlist_id
                WHERE p.name = ?
                ORDER BY ps.added_date DESC
            ''', (actual_name,))
            
            results = cursor.fetchall()
            conn.close()
            return results
        except Exception as e:
            print_error(f"Failed to retrieve playlist songs: {e}")
            return []
    
    def add_song_to_playlist(self, filename, playlist_name):
        """Add a song to a playlist (case-insensitive)"""
        try:
            # Get actual playlist name
            actual_name = self.get_playlist_name_case_insensitive(playlist_name)
            if not actual_name:
                print_error(f"Playlist not found: {playlist_name}")
                return False
            
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Get song_id
            cursor.execute('SELECT song_id FROM songs WHERE filename = ?', (filename,))
            song = cursor.fetchone()
            
            if not song:
                print_error(f"Song not found: {filename}")
                return False
            
            # Get playlist_id
            cursor.execute('SELECT playlist_id FROM playlists WHERE name = ?', (actual_name,))
            playlist = cursor.fetchone()
            
            if not playlist:
                print_error(f"Playlist not found: {actual_name}")
                return False
            
            # Add to playlist
            cursor.execute('''
                INSERT OR IGNORE INTO playlist_songs (playlist_id, song_id)
                VALUES (?, ?)
            ''', (playlist[0], song[0]))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print_error(f"Failed to add song to playlist: {e}")
            return False
    
    def remove_song_from_playlist(self, filename, playlist_name):
        """Remove a song from a playlist (case-insensitive)"""
        try:
            # Get actual playlist name
            actual_name = self.get_playlist_name_case_insensitive(playlist_name)
            if not actual_name:
                print_error(f"Playlist not found: {playlist_name}")
                return False
            
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                DELETE FROM playlist_songs
                WHERE song_id = (SELECT song_id FROM songs WHERE filename = ?)
                AND playlist_id = (SELECT playlist_id FROM playlists WHERE name = ?)
            ''', (filename, actual_name))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print_error(f"Failed to remove song from playlist: {e}")
            return False
    
    def delete_playlist(self, name):
        """Delete a playlist (CASCADE deletes entries, case-insensitive)"""
        try:
            # Get actual playlist name
            actual_name = self.get_playlist_name_case_insensitive(name)
            if not actual_name:
                print_error(f"Playlist not found: {name}")
                return False
            
            conn = sqlite3.connect(self.db_path)
            conn.execute("PRAGMA foreign_keys = ON")
            cursor = conn.cursor()
            
            # Check if system playlist
            cursor.execute('SELECT is_system FROM playlists WHERE name = ?', (actual_name,))
            playlist = cursor.fetchone()
            
            if not playlist:
                print_error(f"Playlist not found: {actual_name}")
                return False
            
            if playlist[0] == 1:
                print_error(f"Cannot delete system playlist: {actual_name}")
                return False
            
            cursor.execute('DELETE FROM playlists WHERE name = ?', (actual_name,))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print_error(f"Failed to delete playlist: {e}")
            return False
    
    # ============ UTILITY OPERATIONS ============
    
    def cleanup_missing_files(self):
        """Remove songs from database if their files don't exist"""
        try:
            base_dir = get_base_dir()
            conn = sqlite3.connect(self.db_path)
            conn.execute("PRAGMA foreign_keys = ON")
            cursor = conn.cursor()
            
            cursor.execute('SELECT song_id, filename, folder FROM songs')
            songs = cursor.fetchall()
            
            removed_count = 0
            for song_id, filename, folder in songs:
                file_path = os.path.join(base_dir, folder, filename)
                if not os.path.exists(file_path):
                    cursor.execute('DELETE FROM songs WHERE song_id = ?', (song_id,))
                    removed_count += 1
                    print_info(f"Removed missing file: {filename}")
            
            conn.commit()
            conn.close()
            
            if removed_count > 0:
                print_success(f"Cleaned up {removed_count} missing files from database")
            
            return removed_count
        except Exception as e:
            print_error(f"Failed to cleanup missing files: {e}")
            return 0
    
    def sync_filesystem_to_db(self):
        """Sync cache/ and saved/ folders to database"""
        try:
            base_dir = get_base_dir()
            conn = sqlite3.connect(self.db_path)
            conn.execute("PRAGMA foreign_keys = ON")
            cursor = conn.cursor()
            
            added_count = 0
            
            for folder in ['cache', 'saved']:
                folder_path = os.path.join(base_dir, folder)
                if not os.path.exists(folder_path):
                    continue
                
                for filename in os.listdir(folder_path):
                    if filename.endswith('.mp3'):
                        # Check if already in database
                        cursor.execute('SELECT song_id FROM songs WHERE filename = ?', (filename,))
                        if not cursor.fetchone():
                            # Add to database
                            title = filename.rsplit('.', 1)[0]
                            file_path = os.path.join(folder_path, filename)
                            file_size = os.path.getsize(file_path)
                            
                            cursor.execute('''
                                INSERT INTO songs (title, filename, folder, file_size)
                                VALUES (?, ?, ?, ?)
                            ''', (title, filename, folder, file_size))
                            
                            song_id = cursor.lastrowid
                            added_count += 1
                            
                            # Add to appropriate playlist
                            playlist_name = 'Cache' if folder == 'cache' else 'Saved'
                            cursor.execute('''
                                INSERT OR IGNORE INTO playlist_songs (playlist_id, song_id)
                                SELECT playlist_id, ? FROM playlists WHERE name = ?
                            ''', (song_id, playlist_name))
            
            conn.commit()
            conn.close()
            
            if added_count > 0:
                print_success(f"Synced {added_count} new files to database")
            
            return added_count
        except Exception as e:
            print_error(f"Failed to sync filesystem: {e}")
            return 0

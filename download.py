"""
Download functionality for mplayer
Handles YouTube search and media downloading using yt-dlp
"""

import os
import yt_dlp
from utils import print_info, print_error, print_success, get_base_dir


class DownloadManager:
    """Manages downloading media from YouTube"""
    
    def __init__(self):
        self.cache_dir = os.path.join(get_base_dir(), 'cache')
        os.makedirs(self.cache_dir, exist_ok=True)
    
    def download_audio(self, query):
        """
        Download audio from YouTube using search query
        
        Args:
            query: Search query string
        
        Returns:
            Tuple (success, filepath, title) or (False, None, None)
        """
        try:
            print_info(f"Searching YouTube for: {query}")
            
            # Configure yt-dlp options for audio download
            ydl_opts = {
                'format': 'bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
                'outtmpl': os.path.join(self.cache_dir, '%(title)s.%(ext)s'),
                'quiet': False,
                'no_warnings': False,
                'default_search': 'ytsearch1',
                'noplaylist': True,
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                # Search and extract info
                print_info("Extracting video information...")
                info = ydl.extract_info(f"ytsearch1:{query}", download=False)
                
                if 'entries' in info:
                    video = info['entries'][0]
                else:
                    video = info
                
                title = video.get('title', 'Unknown')
                print_success(f"Found: {title}")
                
                # Download the audio
                print_info("Downloading audio...")
                ydl.download([video['webpage_url']])
                
                # Construct the expected filename
                # yt-dlp may sanitize the title, so we need to find the actual file
                expected_filename = f"{title}.mp3"
                filepath = os.path.join(self.cache_dir, expected_filename)
                
                # If exact match doesn't exist, find the most recent mp3 file
                if not os.path.exists(filepath):
                    mp3_files = [f for f in os.listdir(self.cache_dir) if f.endswith('.mp3')]
                    if mp3_files:
                        # Get the most recently modified file
                        mp3_files.sort(key=lambda x: os.path.getmtime(os.path.join(self.cache_dir, x)), reverse=True)
                        filepath = os.path.join(self.cache_dir, mp3_files[0])
                        title = mp3_files[0].replace('.mp3', '')
                
                print_success(f"Downloaded: {title}")
                return True, filepath, title
                
        except Exception as e:
            print_error(f"Download failed: {e}")
            return False, None, None
    
    def download_video(self, query):
        """
        Download video from YouTube using search query
        
        Args:
            query: Search query string
        
        Returns:
            Tuple (success, filepath, title) or (False, None, None)
        """
        try:
            print_info(f"Searching YouTube for: {query}")
            
            # Configure yt-dlp options for video download
            ydl_opts = {
                'format': 'best[ext=mp4]/best',
                'outtmpl': os.path.join(self.cache_dir, '%(title)s.%(ext)s'),
                'quiet': False,
                'no_warnings': False,
                'default_search': 'ytsearch1',
                'noplaylist': True,
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                # Search and extract info
                print_info("Extracting video information...")
                info = ydl.extract_info(f"ytsearch1:{query}", download=False)
                
                if 'entries' in info:
                    video = info['entries'][0]
                else:
                    video = info
                
                title = video.get('title', 'Unknown')
                print_success(f"Found: {title}")
                
                # Download the video
                print_info("Downloading video...")
                ydl.download([video['webpage_url']])
                
                # Find the downloaded file
                video_files = [f for f in os.listdir(self.cache_dir) 
                             if f.endswith(('.mp4', '.webm', '.mkv'))]
                if video_files:
                    video_files.sort(key=lambda x: os.path.getmtime(os.path.join(self.cache_dir, x)), reverse=True)
                    filepath = os.path.join(self.cache_dir, video_files[0])
                    title = video_files[0].rsplit('.', 1)[0]
                    
                    print_success(f"Downloaded: {title}")
                    return True, filepath, title
                else:
                    raise Exception("Downloaded file not found")
                
        except Exception as e:
            print_error(f"Download failed: {e}")
            return False, None, None
    
    def get_video_info(self, query):
        """
        Get information about a video without downloading
        
        Args:
            query: Search query string
        
        Returns:
            Dictionary with video info or None
        """
        try:
            ydl_opts = {
                'quiet': True,
                'no_warnings': True,
                'default_search': 'ytsearch1',
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(f"ytsearch1:{query}", download=False)
                
                if 'entries' in info:
                    video = info['entries'][0]
                else:
                    video = info
                
                return {
                    'title': video.get('title', 'Unknown'),
                    'duration': video.get('duration', 0),
                    'uploader': video.get('uploader', 'Unknown'),
                    'view_count': video.get('view_count', 0),
                }
        except Exception as e:
            print_error(f"Failed to get video info: {e}")
            return None

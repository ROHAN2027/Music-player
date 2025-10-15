"""
Search functionality for mplayer
Handles local fuzzy search and metadata retrieval
"""

import os
from rapidfuzz import fuzz, process
from utils import print_info, print_error, get_base_dir


class SearchManager:
    """Manages searching for media files locally"""
    
    def __init__(self):
        self.cache_dir = os.path.join(get_base_dir(), 'cache')
        self.saved_dir = os.path.join(get_base_dir(), 'saved')
    
    def search_local(self, query, threshold=60):
        """
        Search for media files locally using fuzzy matching
        
        Args:
            query: Search query string
            threshold: Minimum fuzzy match score (0-100)
        
        Returns:
            List of tuples (filename, score, full_path)
        """
        all_files = []
        
        # Search in cache directory
        if os.path.exists(self.cache_dir):
            for filename in os.listdir(self.cache_dir):
                if filename.endswith(('.mp3', '.mp4', '.m4a', '.webm', '.opus')):
                    full_path = os.path.join(self.cache_dir, filename)
                    all_files.append((filename, full_path))
        
        # Search in saved directory
        if os.path.exists(self.saved_dir):
            for filename in os.listdir(self.saved_dir):
                if filename.endswith(('.mp3', '.mp4', '.m4a', '.webm', '.opus')):
                    full_path = os.path.join(self.saved_dir, filename)
                    all_files.append((filename, full_path))
        
        if not all_files:
            return []
        
        # Perform fuzzy matching
        filenames = [f[0] for f in all_files]
        matches = process.extract(
            query, 
            filenames, 
            scorer=fuzz.partial_ratio,
            score_cutoff=threshold,
            limit=10
        )
        
        # Match back to full paths
        results = []
        for match in matches:
            matched_filename = match[0]
            score = match[1]
            
            for filename, full_path in all_files:
                if filename == matched_filename:
                    results.append((filename, score, full_path))
                    break
        
        return results
    
    def search(self, query, threshold=60):
        """
        Search for files and return in format: [(filename, filepath, size), ...]
        This is an alias for search_local with proper format
        """
        results = self.search_local(query, threshold)
        
        if not results:
            return []
        
        # Convert to expected format: (filename, filepath, size)
        formatted = []
        for filename, score, full_path in results:
            size = os.path.getsize(full_path) if os.path.exists(full_path) else 0
            formatted.append((filename, full_path, size))
        
        return formatted
    
    def get_best_match(self, query, threshold=70):
        """
        Get the best matching local file
        
        Returns:
            Tuple (filename, full_path) or None
        """
        results = self.search_local(query, threshold)
        
        if results:
            # Return the best match (highest score)
            best_match = results[0]
            return (best_match[0], best_match[2])
        
        return None
    
    def list_all_files(self):
        """List all media files in cache and saved directories"""
        files = {'cache': [], 'saved': []}
        
        # List cache files
        if os.path.exists(self.cache_dir):
            for filename in os.listdir(self.cache_dir):
                if filename.endswith(('.mp3', '.mp4', '.m4a', '.webm', '.opus')):
                    full_path = os.path.join(self.cache_dir, filename)
                    size = os.path.getsize(full_path)
                    files['cache'].append((filename, full_path, size))
        
        # List saved files
        if os.path.exists(self.saved_dir):
            for filename in os.listdir(self.saved_dir):
                if filename.endswith(('.mp3', '.mp4', '.m4a', '.webm', '.opus')):
                    full_path = os.path.join(self.saved_dir, filename)
                    size = os.path.getsize(full_path)
                    files['saved'].append((filename, full_path, size))
        
        return files
    
    def get_file_info(self, filepath):
        """Get information about a media file"""
        if not os.path.exists(filepath):
            return None
        
        filename = os.path.basename(filepath)
        size = os.path.getsize(filepath)
        location = 'saved' if 'saved' in filepath else 'cache'
        
        return {
            'filename': filename,
            'filepath': filepath,
            'size': size,
            'location': location
        }

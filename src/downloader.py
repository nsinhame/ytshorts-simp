"""
Main YouTube Shorts downloader class
"""

import os
import time
import json
import logging
import subprocess
from datetime import datetime
from .colors import colored_print, Colors

class YouTubeShortsDownloader:
    def __init__(self, download_dir="downloads"):
        self.logger = logging.getLogger('YTSimp')
        self.download_dir = download_dir
        self.delay_seconds = 3  # Fixed delay of 3 seconds between downloads
        
        # Create cache directory if it doesn't exist
        self.cache_dir = "cache"
        if not os.path.exists(self.cache_dir):
            os.makedirs(self.cache_dir)
            self.logger.info(f"Created cache directory: {os.path.abspath(self.cache_dir)}")
        
        self.tracker_file = os.path.join(self.cache_dir, "downloadTracker.txt")
        
        self.logger.info(f"Initializing YouTubeShortsDownloader with download_dir: {download_dir}")
        self.logger.info(f"Cache directory: {os.path.abspath(self.cache_dir)}")
        self.logger.info(f"Tracker file: {os.path.abspath(self.tracker_file)}")
        
        # Create download directory structure
        if not os.path.exists(self.download_dir):
            os.makedirs(self.download_dir)
            self.logger.info(f"Created download directory: {os.path.abspath(self.download_dir)}")
        else:
            self.logger.info(f"Using existing download directory: {os.path.abspath(self.download_dir)}")
        
        # Create subdirectories for shorts and titles
        self.shorts_dir = os.path.join(self.download_dir, "shorts")
        self.titles_dir = os.path.join(self.download_dir, "titles")
        
        for subdir in [self.shorts_dir, self.titles_dir]:
            if not os.path.exists(subdir):
                os.makedirs(subdir)
                self.logger.info(f"Created subdirectory: {os.path.abspath(subdir)}")
        
        # Load previously downloaded video IDs
        self.downloaded_ids = self.load_downloaded_ids()
    
    def load_downloaded_ids(self):
        """Load previously downloaded video IDs from tracker file"""
        downloaded_ids = set()
        if os.path.exists(self.tracker_file):
            try:
                with open(self.tracker_file, 'r', encoding='utf-8') as f:
                    downloaded_ids = set(line.strip() for line in f if line.strip())
                
                self.logger.info(f"📋 Loaded {len(downloaded_ids)} previously downloaded video IDs from {self.tracker_file}")
                colored_print(f"📋 Loaded {len(downloaded_ids)} previously downloaded video IDs", Colors.BLUE)
            except Exception as e:
                self.logger.error(f"Could not read tracker file {self.tracker_file}: {e}")
                colored_print(f"⚠️  Warning: Could not read tracker file: {e}", Colors.YELLOW)
        else:
            self.logger.info(f"No tracker file found at {self.tracker_file}, starting fresh")
            colored_print("📋 No previous download history found", Colors.BLUE)
        return downloaded_ids
    
    def save_downloaded_id(self, video_id):
        """Save a downloaded video ID to the tracker file"""
        try:
            with open(self.tracker_file, 'a', encoding='utf-8') as f:
                f.write(f"{video_id}\n")
            self.downloaded_ids.add(video_id)
            self.logger.debug(f"Saved video ID to tracker: {video_id}")
        except Exception as e:
            self.logger.error(f"Could not save video ID {video_id} to tracker file: {e}")
            colored_print(f"⚠️  Warning: Could not save to tracker file: {e}", Colors.YELLOW)
    
    def save_title_file(self, video_id, video_title, channel_name):
        """Save video title and channel info to a text file"""
        try:
            title_file_path = os.path.join(self.titles_dir, f"{video_id}.txt")
            with open(title_file_path, 'w', encoding='utf-8') as f:
                f.write(f"Title: {video_title}\n")
                f.write(f"Channel: {channel_name}\n")
                f.write(f"Video ID: {video_id}\n")
                f.write(f"Downloaded: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            
            self.logger.debug(f"Saved title file: {title_file_path}")
            return True
        except Exception as e:
            self.logger.error(f"Could not save title file for {video_id}: {e}")
            colored_print(f"⚠️  Warning: Could not save title file: {e}", Colors.YELLOW)
            return False

    def get_downloaded_files_before(self):
        """Get a snapshot of files in download directory before download attempt"""
        try:
            files_before = set()
            # Check shorts directory
            if os.path.exists(self.shorts_dir):
                for file in os.listdir(self.shorts_dir):
                    files_before.add(('shorts', file))
            
            # Check titles directory
            if os.path.exists(self.titles_dir):
                for file in os.listdir(self.titles_dir):
                    files_before.add(('titles', file))
            
            return files_before
        except Exception as e:
            self.logger.error(f"Error getting file list before download: {e}")
            return set()

    def cleanup_new_files_on_failure(self, files_before, video_id):
        """Remove any new files that appeared during a failed download"""
        try:
            files_after = set()
            # Check shorts directory
            if os.path.exists(self.shorts_dir):
                for file in os.listdir(self.shorts_dir):
                    files_after.add(('shorts', file))
            
            # Check titles directory
            if os.path.exists(self.titles_dir):
                for file in os.listdir(self.titles_dir):
                    files_after.add(('titles', file))
            
            # Find new files that appeared during download
            new_files = files_after - files_before
            
            files_deleted = []
            for dir_type, new_file in new_files:
                if dir_type == 'shorts':
                    file_path = os.path.join(self.shorts_dir, new_file)
                elif dir_type == 'titles':
                    file_path = os.path.join(self.titles_dir, new_file)
                else:
                    continue
                
                try:
                    os.remove(file_path)
                    files_deleted.append(new_file)
                    self.logger.debug(f"Cleaned up failed download file: {file_path}")
                except Exception as e:
                    self.logger.error(f"Could not clean up file {file_path}: {e}")
            
            if files_deleted:
                self.logger.info(f"Cleaned up {len(files_deleted)} failed download files for {video_id}")
                colored_print(f"🧹 Cleaned up {len(files_deleted)} failed download files", Colors.YELLOW)
            
        except Exception as e:
            self.logger.error(f"Error during new files cleanup for {video_id}: {e}")

    def is_already_downloaded(self, video_id):
        """Check if a video ID has already been downloaded"""
        return video_id in self.downloaded_ids
    
    def search_with_ytdlp(self, keywords, max_results=50):
        """Search YouTube for shorts using yt-dlp, specifically targeting recent shorts URLs (max 1 week old)"""
        self.logger.info(f"Starting search for '{keywords}' with max_results={max_results}")
        colored_print(f"🔍 Searching YouTube for recent '{keywords}' shorts (max 1 week old) using yt-dlp...", Colors.CYAN)
        
        # Search with multiple strategies to find recent shorts
        search_strategies = [
            f"ytsearch{max_results * 3}:{keywords} shorts",
            f"ytsearch{max_results * 2}:{keywords} #shorts",
            f"ytsearch{max_results * 2}:{keywords} youtube shorts"
        ]
        
        self.logger.debug(f"Search strategies: {search_strategies}")
        all_shorts = []
        
        for strategy_num, strategy in enumerate(search_strategies, 1):
            if len(all_shorts) >= max_results:
                self.logger.info(f"Reached max_results ({max_results}), stopping search")
                break
                
            self.logger.info(f"Executing search strategy {strategy_num}/3: {strategy}")
            colored_print(f"🎯 Trying search strategy: {strategy.split(':')[1]}", Colors.MAGENTA)
            
            try:
                # Get video info without downloading, filter for videos from last week
                cmd = [
                    'yt-dlp',
                    '--dump-json',
                    '--no-download',
                    '--ignore-errors',
                    '--flat-playlist',
                    '--dateafter', 'now-1week',
                    strategy
                ]
                
                self.logger.debug(f"Running command: {' '.join(cmd)}")
                start_time = time.time()
                result = subprocess.run(cmd, capture_output=True, text=True, check=True)
                search_time = time.time() - start_time
                
                if not result.stdout.strip():
                    self.logger.warning(f"No results from search strategy {strategy_num}")
                    colored_print(f"❌ No results from this search strategy", Colors.YELLOW)
                    continue
                
                self.logger.info(f"Search completed in {search_time:.2f}s, processing results...")
                
                videos = []
                processed_lines = 0
                shorts_found = 0
                
                for line in result.stdout.strip().split('\n'):
                    processed_lines += 1
                    try:
                        video_data = json.loads(line)
                        video_url = video_data.get('webpage_url', '')
                        
                        # Check if it's actually a YouTube short
                        if '/shorts/' in video_url and video_data.get('id'):
                            videos.append({
                                'video_id': video_data['id'],
                                'title': video_data.get('title', 'Unknown Title'),
                                'url': video_url,
                                'channel': video_data.get('uploader', 'Unknown Channel')
                            })
                            shorts_found += 1
                    except json.JSONDecodeError:
                        continue
                
                self.logger.info(f"Processed {processed_lines} results, found {shorts_found} recent shorts from strategy {strategy_num}")
                colored_print(f"✨ Found {len(videos)} recent shorts from this search!", Colors.GREEN)
                all_shorts.extend(videos)
                
                # Remove duplicates based on video_id
                seen_ids = set()
                unique_shorts = []
                duplicates_removed = 0
                
                for short in all_shorts:
                    if short['video_id'] not in seen_ids:
                        seen_ids.add(short['video_id'])
                        unique_shorts.append(short)
                    else:
                        duplicates_removed += 1
                
                all_shorts = unique_shorts
                if duplicates_removed > 0:
                    self.logger.debug(f"Removed {duplicates_removed} duplicate shorts")
                
            except subprocess.CalledProcessError as e:
                self.logger.error(f"yt-dlp search failed for strategy {strategy_num}: {e}")
                colored_print(f"❌ Search strategy failed: {e}", Colors.RED)
                continue
            except Exception as e:
                self.logger.error(f"Unexpected error in search strategy {strategy_num}: {e}")
                colored_print(f"❌ Unexpected search error: {e}", Colors.RED)
                continue
        
        final_results = all_shorts[:max_results]
        self.logger.info(f"Search completed. Total unique recent shorts found: {len(all_shorts)}, returning: {len(final_results)}")
        return final_results
    
    def filter_shorts(self, videos, max_shorts=30):
        """Filter out already downloaded videos and limit to max_shorts"""
        self.logger.info(f"Filtering {len(videos)} videos for recent shorts, max_shorts={max_shorts}")
        
        # Filter out already downloaded videos
        new_videos = []
        skipped_count = 0
        
        for video in videos:
            if not self.is_already_downloaded(video['video_id']):
                new_videos.append(video)
            else:
                skipped_count += 1
                self.logger.debug(f"Skipping already downloaded video: {video['video_id']}")
        
        if skipped_count > 0:
            self.logger.info(f"Skipped {skipped_count} already downloaded shorts")
            colored_print(f"⏭️  Skipped {skipped_count} already downloaded shorts", Colors.YELLOW)
        
        final_videos = new_videos[:max_shorts]
        self.logger.info(f"Filtered to {len(final_videos)} new recent videos to download")
        return final_videos
    
    def download_video(self, video_url, video_title="", video_id="", channel_name=""):
        """Download a single video using yt-dlp with custom naming using video ID"""
        self.logger.info(f"Starting download: {video_id} - {video_title}")
        self.logger.debug(f"Video URL: {video_url}")
        self.logger.debug(f"Channel: {channel_name}")
        
        # Get snapshot of files before download
        files_before = self.get_downloaded_files_before()
        
        # Use video ID as filename with custom output template
        output_template = os.path.join(self.shorts_dir, f"{video_id}.%(ext)s")
        
        # yt-dlp command with custom output template
        cmd = ['yt-dlp', '-o', output_template, video_url]
        self.logger.debug(f"Download command: {' '.join(cmd)}")
        
        try:
            colored_print(f"⬇️ Downloading: {video_id} - {video_title[:30]}...", Colors.CYAN)
            start_time = time.time()
            result = subprocess.run(cmd, capture_output=True, text=True)
            download_time = time.time() - start_time
            
            if result.returncode == 0:
                # Save title file and tracker entry
                self.save_title_file(video_id, video_title, channel_name)
                self.save_downloaded_id(video_id)
                
                self.logger.info(f"✓ Successfully downloaded {video_id} in {download_time:.2f}s")
                colored_print(f"✅ Downloaded: {video_title[:40]}...", Colors.GREEN)
                return True
            else:
                self.logger.error(f"✗ Download failed for {video_id}: {result.stderr}")
                
                # Clean up any partial files created during failed download
                self.cleanup_new_files_on_failure(files_before, video_id)
                
                colored_print(f"❌ Failed: {video_title[:40]}...", Colors.RED)
                return False
                
        except Exception as e:
            self.logger.error(f"✗ Exception during download of {video_id}: {e}")
            
            # Clean up any partial files created during failed download
            self.cleanup_new_files_on_failure(files_before, video_id)
            
            colored_print(f"❌ Error downloading {video_id}: {e}", Colors.RED)
            return False
    
    def download_shorts(self, keywords, max_shorts=30):
        """Main method to search and download YouTube shorts"""
        self.logger.info("="*60)
        self.logger.info(f"Starting download session for keywords: '{keywords}'")
        self.logger.info(f"Maximum shorts to download: {max_shorts}")
        self.logger.info(f"Download directory: {os.path.abspath(self.download_dir)}")
        self.logger.info(f"Tracker file: {os.path.abspath(self.tracker_file)}")
        self.logger.info("="*60)
        
        colored_print(f"🎯 Searching for recent YouTube Shorts with keywords: '{keywords}' (max 1 week old)", Colors.BOLD + Colors.CYAN)
        colored_print(f"📊 Maximum shorts to download: {max_shorts}", Colors.BLUE)
        colored_print(f"📁 Download directory: {self.download_dir}", Colors.BLUE)
        colored_print(f"🎬 Videos will be saved to: {self.shorts_dir}", Colors.BLUE)
        colored_print(f"📝 Titles will be saved to: {self.titles_dir}", Colors.BLUE)
        colored_print(f"🗂️ Cache directory: {self.cache_dir}", Colors.BLUE)
        colored_print("-" * 50, Colors.WHITE)
        
        # Search for videos
        search_start_time = time.time()
        videos = self.search_with_ytdlp(keywords, max_results=max_shorts)
        search_time = time.time() - search_start_time
        
        self.logger.info(f"Search completed in {search_time:.2f}s, found {len(videos)} videos")
        
        if not videos:
            self.logger.warning("No recent shorts found in search results")
            colored_print("❌ No recent shorts found! (Try different keywords or check back later)", Colors.RED)
            return
        
        shorts = self.filter_shorts(videos, max_shorts)
        
        if not shorts:
            self.logger.warning("No new recent shorts to download after filtering")
            colored_print("ℹ️ No new recent shorts to download!", Colors.YELLOW)
            return
        
        self.logger.info(f"Proceeding to download {len(shorts)} shorts")
        colored_print(f"📋 Found {len(shorts)} shorts to download:", Colors.GREEN + Colors.BOLD)
        for i, short in enumerate(shorts, 1):
            url_type = "📱 SHORTS" if "/shorts/" in short['url'] else "📺 VIDEO"
            display_title = short['title'][:50] + "..." if len(short['title']) > 50 else short['title']
            colored_print(f"{i:2d}. {url_type} {display_title} - {short['channel']}", Colors.WHITE)
            self.logger.debug(f"Queue {i}: {short['video_id']} - {short['title']} - {short['channel']}")
        
        colored_print("-" * 50, Colors.WHITE)
        
        # Download each short
        successful_downloads = 0
        failed_downloads = 0
        download_start_time = time.time()
        
        for i, short in enumerate(shorts, 1):
            self.logger.info(f"Processing download {i}/{len(shorts)}: {short['video_id']}")
            print(f"{Colors.BOLD}{Colors.BLUE}\n[{i}/{len(shorts)}] {Colors.RESET}", end="")
            
            download_success = self.download_video(
                short['url'], 
                short['title'], 
                short['video_id'],
                short.get('channel', 'Unknown')
            )
            
            if download_success:
                successful_downloads += 1
            else:
                failed_downloads += 1
            
            # Add delay between downloads to avoid rate limiting
            if i < len(shorts):
                colored_print(f"⏳ Waiting {self.delay_seconds} seconds before next download...", Colors.YELLOW)
                time.sleep(self.delay_seconds)
        
        total_download_time = time.time() - download_start_time
        
        self.logger.info("="*60)
        self.logger.info("DOWNLOAD SESSION SUMMARY")
        self.logger.info(f"Keywords: '{keywords}'")
        self.logger.info(f"Search time: {search_time:.2f}s")
        self.logger.info(f"Total download time: {total_download_time:.2f}s")
        self.logger.info(f"Successful downloads: {successful_downloads}")
        self.logger.info(f"Failed downloads: {failed_downloads}")
        self.logger.info(f"Success rate: {(successful_downloads/(successful_downloads+failed_downloads)*100):.1f}%" if (successful_downloads+failed_downloads) > 0 else "N/A")
        self.logger.info(f"Downloads saved to: {os.path.abspath(self.download_dir)}")
        self.logger.info(f"Total tracked downloads: {len(self.downloaded_ids)}")
        self.logger.info("="*60)
        
        colored_print("\n" + "=" * 50, Colors.WHITE)
        colored_print("📊 Download Summary:", Colors.BOLD + Colors.CYAN)
        colored_print(f"✅ Successful: {successful_downloads}", Colors.GREEN)
        colored_print(f"❌ Failed: {failed_downloads}", Colors.RED)
        colored_print(f"📁 Videos saved to: {os.path.abspath(self.shorts_dir)}", Colors.BLUE)
        colored_print(f"📝 Titles saved to: {os.path.abspath(self.titles_dir)}", Colors.BLUE)

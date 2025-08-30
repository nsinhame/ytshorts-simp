#!/usr/bin/env python3
"""
YT SIMP - YouTube Shorts Intelligent Media Procurer
Main entry point for the application.

Usage:
    python simp.py                              # Interactive mode
    python simp.py "keywords" 30 "downloads"    # Command line mode
    python simp.py -k "keywords" -m 30 -d "downloads"  # Named arguments
"""

import sys
from src.banner import show_banner, get_description
from src.logger import setup_logging
from src.dependencies import check_dependencies
from src.cli import get_parameters_from_args
from src.interactive import get_user_input
from src.downloader import YouTubeShortsDownloader
from src.colors import colored_print, Colors

def main():
    """Main entry point for YT SIMP"""
    # Show ASCII banner first
    show_banner()
    
    # Setup logging
    logger = setup_logging()
    
    # Show welcome message
    colored_print(get_description(), Colors.WHITE)
    colored_print("=" * 60, Colors.CYAN)
    
    logger.info("YT SIMP started")
    
    # Check dependencies first
    check_dependencies()
    
    # Get parameters from command line or interactive input
    try:
        keywords, max_shorts, download_dir = get_parameters_from_args(get_user_input)
        
        if keywords is None:  # User cancelled or no arguments provided
            logger.info("User cancelled the operation or no valid arguments provided")
            return
        
        logger.info(f"Parameters - Keywords: '{keywords}', Max shorts: {max_shorts}, Download dir: '{download_dir}'")
        
        # Create downloader instance and start downloading
        downloader = YouTubeShortsDownloader(download_dir=download_dir)
        downloader.download_shorts(keywords, max_shorts)
        logger.info("Program completed successfully")
        colored_print("\n🎉 SIMP session completed successfully!", Colors.GREEN + Colors.BOLD)
        
    except KeyboardInterrupt:
        logger.warning("Program interrupted by user (Ctrl+C)")
        colored_print("\n⚠️  Download interrupted by user", Colors.YELLOW)
    except Exception as e:
        logger.critical(f"Unexpected error in main: {e}", exc_info=True)
        colored_print(f"\n❌ Unexpected error: {e}", Colors.RED)
        raise

if __name__ == "__main__":
    main()

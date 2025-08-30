"""
Logging configuration for YT SIMP
"""

import os
import logging
from datetime import datetime
from .colors import Colors

def setup_logging():
    """Setup detailed logging with timestamps - single log file"""
    # Create cache directory if it doesn't exist
    cache_dir = "cache"
    if not os.path.exists(cache_dir):
        os.makedirs(cache_dir)
    
    log_filename = os.path.join(cache_dir, "yt_simp.log")
    
    # Create logger
    logger = logging.getLogger('YTSimp')
    logger.setLevel(logging.DEBUG)
    
    # Clear any existing handlers to avoid duplicates
    logger.handlers.clear()
    
    # Create file handler with append mode
    file_handler = logging.FileHandler(log_filename, mode='a', encoding='utf-8')
    file_handler.setLevel(logging.DEBUG)
    
    # Create console handler for errors only (we'll handle user output separately)
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.ERROR)
    
    # Create detailed formatter for file
    file_formatter = logging.Formatter(
        '%(asctime)s | %(levelname)-8s | %(funcName)-20s | %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Create simple formatter for console errors
    console_formatter = logging.Formatter(f'{Colors.RED}ERROR: %(message)s{Colors.RESET}')
    
    # Add formatters to handlers
    file_handler.setFormatter(file_formatter)
    console_handler.setFormatter(console_formatter)
    
    # Add handlers to logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    # Log startup information with session separator
    logger.info("="*80)
    logger.info(f"NEW SESSION STARTED - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info("YT SIMP - YouTube Shorts Intelligent Media Procurer Started")
    logger.info(f"Log file: {log_filename}")
    logger.info(f"Working directory: {os.getcwd()}")
    logger.info("="*80)
    
    return logger

"""
Dependency checking utilities
"""

import sys
import logging
import subprocess
from .colors import colored_print, Colors

def check_dependencies():
    """Check if required dependencies are installed"""
    logger = logging.getLogger('YTSimp')
    logger.info("Checking dependencies...")
    
    colored_print("🔍 Checking dependencies...", Colors.CYAN)
    
    missing_deps = []
    
    # Check yt-dlp
    try:
        result = subprocess.run(['yt-dlp', '--version'], capture_output=True, check=True, text=True)
        version = result.stdout.strip().split('\n')[0] if result.stdout else "Unknown version"
        logger.info(f"✓ yt-dlp is available: {version}")
        colored_print("✓ yt-dlp is available", Colors.GREEN)
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        missing_deps.append("yt-dlp")
        logger.error(f"✗ yt-dlp not found: {e}")
        colored_print("✗ yt-dlp not found", Colors.RED)
    
    # Check ffmpeg
    try:
        result = subprocess.run(['ffmpeg', '-version'], capture_output=True, check=True, text=True)
        version_line = result.stdout.split('\n')[0] if result.stdout else "Unknown version"
        logger.info(f"✓ ffmpeg is available: {version_line}")
        colored_print("✓ ffmpeg is available", Colors.GREEN)
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        missing_deps.append("ffmpeg")
        logger.error(f"✗ ffmpeg not found: {e}")
        colored_print("✗ ffmpeg not found", Colors.RED)
    
    if missing_deps:
        logger.warning(f"Missing dependencies: {missing_deps}")
        colored_print("\n⚠️ Missing dependencies:", Colors.YELLOW)
        for dep in missing_deps:
            if dep == "yt-dlp":
                colored_print(f"  - {dep}: Install with 'pip install yt-dlp'", Colors.YELLOW)
            elif dep == "ffmpeg":
                colored_print(f"  - {dep}: Download from https://ffmpeg.org/download.html", Colors.YELLOW)
        
        if "yt-dlp" in missing_deps:
            logger.critical("yt-dlp is required but not found. Exiting.")
            colored_print("\n❌ yt-dlp is required but not found. Exiting.", Colors.RED)
            sys.exit(1)  # yt-dlp is critical
        else:
            logger.warning("Some features may not work without ffmpeg")
            colored_print("\n⚠️ Warning: Some features may not work without ffmpeg", Colors.YELLOW)
    
    logger.info("Dependencies check completed successfully")
    colored_print("✅ Dependencies check completed.\n", Colors.GREEN)

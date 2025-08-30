"""
Command line interface and argument parsing
"""

import argparse
from .colors import colored_print, Colors

def parse_arguments():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(
        description="YT SIMP - YouTube Shorts Intelligent Media Procurer",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    Interactive mode:
        python simp.py
    
    Command line mode:
        python simp.py "funny cats" 15 "my_videos"
        python simp.py --keywords "funny cats" --max-shorts 15 --download-dir "my_videos"
        """
    )
    
    # Positional arguments
    parser.add_argument('keywords', nargs='?', help='Search keywords for YouTube Shorts')
    parser.add_argument('max_shorts', nargs='?', type=int, help='Maximum number of shorts to download (default: 30)')
    parser.add_argument('download_dir', nargs='?', help='Download directory (default: downloads)')
    
    # Named arguments
    parser.add_argument('-k', '--keywords', dest='keywords_named', help='Search keywords for YouTube Shorts')
    parser.add_argument('-m', '--max-shorts', dest='max_shorts_named', type=int, help='Maximum number of shorts to download (default: 30)')
    parser.add_argument('-d', '--download-dir', dest='download_dir_named', help='Download directory (default: downloads)')
    
    # Optional flags
    parser.add_argument('--no-interactive', action='store_true', help='Disable interactive mode (exit if no arguments provided)')
    parser.add_argument('--version', action='version', version='YT SIMP v1.0')
    
    return parser.parse_args()

def get_parameters_from_args(interactive_handler):
    """Get parameters from command line arguments or interactive input"""
    args = parse_arguments()
    
    keywords = args.keywords or args.keywords_named
    max_shorts = args.max_shorts or args.max_shorts_named
    download_dir = args.download_dir or args.download_dir_named
    
    # If we have keywords from command line, use command line mode
    if keywords:
        max_shorts = max_shorts or 30
        download_dir = download_dir or "downloads"
        
        colored_print(f"🎯 Command Line Mode", Colors.BOLD + Colors.GREEN)
        colored_print(f"🔍 Keywords: '{keywords}'", Colors.WHITE)
        colored_print(f"📊 Max shorts: {max_shorts}", Colors.WHITE)
        colored_print(f"📁 Download to: {download_dir}", Colors.WHITE)
        
        return keywords, max_shorts, download_dir
    
    elif args.no_interactive:
        colored_print("❌ No keywords provided and interactive mode disabled.", Colors.RED)
        colored_print("Use --help for usage information.", Colors.YELLOW)
        return None, None, None
    
    else:
        colored_print(f"🎯 Interactive Mode", Colors.BOLD + Colors.CYAN)
        return interactive_handler()

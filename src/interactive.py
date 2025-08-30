"""
Interactive user interface for YT SIMP
"""

from .colors import colored_print, Colors

def get_user_input():
    """Get user input for search keywords and download parameters"""
    colored_print("\n🎬 YT SIMP - YouTube Shorts Intelligent Media Procurer", Colors.BOLD + Colors.CYAN)
    colored_print("=" * 60, Colors.WHITE)
    
    # Get search keywords
    while True:
        keywords = input(f"{Colors.YELLOW}🔍 Enter search keywords: {Colors.RESET}").strip()
        if keywords:
            break
        colored_print("❌ Please enter some keywords to search for!", Colors.RED)
    
    # Get number of shorts to download
    while True:
        try:
            max_shorts_input = input(f"{Colors.YELLOW}📊 How many shorts to download? (default: 30): {Colors.RESET}").strip()
            if not max_shorts_input:
                max_shorts = 30
                break
            max_shorts = int(max_shorts_input)
            if max_shorts > 0:
                break
            else:
                colored_print("❌ Please enter a positive number!", Colors.RED)
        except ValueError:
            colored_print("❌ Please enter a valid number!", Colors.RED)
    
    # Get download directory (optional)
    download_dir_input = input(f"{Colors.YELLOW}📁 Download directory (default: downloads): {Colors.RESET}").strip()
    download_dir = download_dir_input if download_dir_input else "downloads"
    
    # Show summary
    colored_print("\n📋 Summary:", Colors.BOLD + Colors.GREEN)
    colored_print(f"🔍 Keywords: '{keywords}'", Colors.WHITE)
    colored_print(f"📊 Max shorts: {max_shorts}", Colors.WHITE)
    colored_print(f"📁 Download to: {download_dir}", Colors.WHITE)
    
    # Confirm
    while True:
        confirm = input(f"\n{Colors.YELLOW}✅ Start downloading? (Y/n): {Colors.RESET}").strip().lower()
        if confirm in ['', 'y', 'yes']:
            return keywords, max_shorts, download_dir
        elif confirm in ['n', 'no']:
            colored_print("❌ Download cancelled by user.", Colors.YELLOW)
            return None, None, None
        else:
            colored_print("❌ Please enter 'y' for yes or 'n' for no.", Colors.RED)

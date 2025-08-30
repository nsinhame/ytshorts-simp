"""
Banner and branding utilities for YT SIMP
"""

def show_banner():
    """Display the YT SIMP ASCII art banner"""
    banner = """
██╗   ██╗████████╗    ███████╗██╗███╗   ███╗██████╗ 
╚██╗ ██╔╝╚══██╔══╝    ██╔════╝██║████╗ ████║██╔══██╗
 ╚████╔╝    ██║       ███████╗██║██╔████╔██║██████╔╝
  ╚██╔╝     ██║       ╚════██║██║██║╚██╔╝██║██╔═══╝ 
   ██║      ██║       ███████║██║██║ ╚═╝ ██║██║     
   ╚═╝      ╚═╝       ╚══════╝╚═╝╚═╝     ╚═╝╚═╝     
                                                     
    YouTube Shorts Intelligent Media Procurer 📱
         Simping for the best content since 2025
    """
    print(banner)

def get_version():
    """Get version information"""
    return "YT SIMP v1.0"

def get_description():
    """Get application description"""
    return "Downloads recent YouTube Shorts based on keyword search (max 1 week old)"

# YT SIMP - YouTube Shorts Intelligent Media Procurer

A powerful, modular Python application that downloads recent YouTube Shorts based on keyword search, with support for both interactive and command-line usage.

```
██╗   ██╗████████╗    ███████╗██╗███╗   ███╗██████╗ 
╚██╗ ██╔╝╚══██╔══╝    ██╔════╝██║████╗ ████║██╔══██╗
 ╚████╔╝    ██║       ███████╗██║██╔████╔██║██████╔╝
  ╚██╔╝     ██║       ╚════██║██║██║╚██╔╝██║██╔═══╝ 
   ██║      ██║       ███████║██║██║ ╚═╝ ██║██║     
   ╚═╝      ╚═╝       ╚══════╝╚═╝╚═╝     ╚═╝╚═╝     
                                                     
    YouTube Shorts Intelligent Media Procurer 📱
         Simping for the best content since 2025
```

## Features

- 🎯 **Recent Content Only**: Downloads only YouTube Shorts uploaded within the last week
- 🔄 **Duplicate Prevention**: Tracks downloaded videos to avoid duplicates
- 📁 **Organized Storage**: Automatically organizes videos and metadata in separate directories
- 🏗️ **Modular Architecture**: Clean, maintainable code structure with separate modules
- 🎬 **Unique ID Naming**: Names files using YouTube video IDs for easy identification
- 📝 **Metadata Preservation**: Saves video titles, channel names, and download timestamps
- 🎨 **Interactive Interface**: User-friendly prompts with colored terminal output
- ⚡ **Command Line Support**: Automation-friendly with CLI arguments
- 📊 **Comprehensive Logging**: Detailed session logs for troubleshooting
- 🧹 **Automatic Cleanup**: Removes partial downloads on failure

## Quick Start

### Prerequisites

- Python 3.7+
- yt-dlp: `pip install yt-dlp`
- ffmpeg (optional but recommended)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/nsinhame/ytshorts-simp.git
cd ytshorts-simp
```

2. Install dependencies:
```bash
pip install yt-dlp
```

3. Install ffmpeg (optional):
   - **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html)
   - **macOS**: `brew install ffmpeg`
   - **Linux**: `sudo apt install ffmpeg`

## Usage

### Interactive Mode
Simply run the script and follow the prompts:
```bash
python simp.py
```

### Command Line Mode

**Positional arguments:**
```bash
python simp.py "funny cats" 15 "my_videos"
```

**Named arguments:**
```bash
python simp.py --keywords "funny cats" --max-shorts 15 --download-dir "my_videos"
python simp.py -k "tech reviews" -m 20
```

**For automation (no interactive fallback):**
```bash
python simp.py --keywords "gaming" --no-interactive
```

## Directory Structure

After installation, the project has the following structure:

```
yt-simp/
├── simp.py                 # Main entry point (~100 lines)
├── src/                    # Modular source code
│   ├── __init__.py         # Package initialization
│   ├── banner.py           # ASCII art and branding
│   ├── colors.py           # Terminal color utilities
│   ├── logger.py           # Logging configuration
│   ├── dependencies.py     # Dependency checking
│   ├── downloader.py       # Core downloading logic
│   ├── cli.py              # Command line interface
│   └── interactive.py      # Interactive user interface
├── cache/
│   ├── downloadTracker.txt # Tracks downloaded video IDs
│   └── yt_simp.log         # Detailed session logs
└── downloads/
    ├── shorts/             # Video files named with YouTube IDs
    │   ├── abc123xyz.mp4
    │   ├── def456uvw.webm
    │   └── ...
    └── titles/             # Metadata files with same IDs
        ├── abc123xyz.txt
        ├── def456uvw.txt
        └── ...
```

### Example Title File Content:
```
Title: Amazing Cat Compilation
Channel: FunnyCatsChannel
Video ID: abc123xyz
Downloaded: 2025-08-30 14:30:45
```

## Configuration

### Command Line Options

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `--keywords` | `-k` | Search keywords | Required |
| `--max-shorts` | `-m` | Maximum shorts to download | 30 |
| `--download-dir` | `-d` | Download directory | downloads |
| `--no-interactive` | | Disable interactive mode | False |
| `--version` | | Show version | |
| `--help` | `-h` | Show help | |

### Search Behavior

The script uses multiple search strategies to find recent YouTube Shorts:
1. `{keywords} shorts`
2. `{keywords} #shorts`
3. `{keywords} youtube shorts`

Only videos with `/shorts/` in their URL and uploaded within the last week are downloaded.

## Examples

### Download Gaming Shorts
```bash
# Interactive mode
python simp.py

# Command line - download 10 gaming shorts to "gaming" folder
python simp.py "gaming highlights" 10 "gaming"

# Using named arguments
python simp.py --keywords "minecraft shorts" --max-shorts 25 --download-dir "minecraft_videos"
```

### Automation Script
```bash
#!/bin/bash
# Download different categories daily
python simp.py "tech news" 5 "daily_tech" --no-interactive
python simp.py "cooking tips" 5 "daily_cooking" --no-interactive
python simp.py "fitness shorts" 5 "daily_fitness" --no-interactive
```

## Technical Details

### Modular Architecture
YT SIMP uses a clean modular architecture:
- **`simp.py`**: Main entry point and orchestration
- **`src/banner.py`**: ASCII art and branding utilities
- **`src/colors.py`**: Terminal color management
- **`src/logger.py`**: Comprehensive logging system
- **`src/dependencies.py`**: Dependency verification
- **`src/downloader.py`**: Core YouTube Shorts downloading logic
- **`src/cli.py`**: Command line argument parsing
- **`src/interactive.py`**: Interactive user interface

### Dependencies Check
The script automatically checks for required dependencies:
- ✅ **yt-dlp**: Required (script exits if missing)
- ⚠️ **ffmpeg**: Optional (warns if missing)

### Rate Limiting
- 3-second delay between downloads to avoid rate limiting
- Respectful to YouTube's servers

### Error Handling
- Comprehensive logging to `cache/yt_simp.log`
- Automatic cleanup of partial downloads on failure
- Graceful handling of network issues and invalid videos

### File Naming
- Videos: `{youtube_video_id}.{extension}` (e.g., `abc123xyz.mp4`)
- Titles: `{youtube_video_id}.txt` (e.g., `abc123xyz.txt`)

## Troubleshooting

### Common Issues

**"yt-dlp not found"**
```bash
pip install yt-dlp
```

**"No recent shorts found"**
- Try different keywords
- Check your internet connection
- Some topics may have limited recent content

**Downloads failing**
- Check the log file: `cache/yt_simp.log`
- Ensure you have write permissions in the download directory
- Try updating yt-dlp: `pip install --upgrade yt-dlp`

### Debug Mode
Check the detailed log file for troubleshooting:
```bash
tail -f cache/yt_simp.log
```

## Logging

The script maintains detailed logs in `cache/yt_simp.log`:
- Session start/end times
- Search strategies and results
- Download success/failure with timing
- Error messages and stack traces
- File operations and cleanup activities

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -am 'Add feature'`
4. Push to branch: `git push origin feature-name`
5. Submit a pull request

## License

This project is free to use by anyone. You can use, modify, and distribute this software without any restrictions.

## Disclaimer

This tool is for educational and personal use only. Please respect YouTube's Terms of Service and copyright laws. Only download content you have permission to download.

## Acknowledgments

- [yt-dlp](https://github.com/yt-dlp/yt-dlp) - The powerful YouTube downloader this script relies on
- [FFmpeg](https://ffmpeg.org/) - For video processing capabilities

---

**Made with ❤️ for me**

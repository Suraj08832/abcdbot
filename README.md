# 🎵 YouTube Music Downloader Bot

A Telegram bot that downloads and sends YouTube audio files directly to users. The bot uses a custom Heroku API for YouTube audio processing.

## ✨ Features

- **Direct YouTube Link Processing**: Send any YouTube link and get the audio file instantly
- **Smart Search**: Use `/search <song name>` to find and download songs directly
- **Multiple Format Support**: Handles various YouTube URL formats (youtube.com, youtu.be)
- **Automatic Audio Conversion**: Converts to MP3 format for optimal Telegram compatibility

- **Heroku Ready**: Includes all necessary files for easy Heroku deployment

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Telegram Bot Token (get from [@BotFather](https://t.me/botfather))
- Access to the Heroku API: `https://onemoretry-25906a9264a7.herokuapp.com`

### Local Development Setup

1. **Clone and Install Dependencies**
   ```bash
   git clone <your-repo-url>
   cd youtube-music-bot
   pip install -r requirements.txt
   ```

2. **Configure Environment Variables**
   ```bash
   cp config.example .env
   # Edit .env with your bot token and API details
   ```

3. **Run the Bot**
   ```bash
   python telegram_bot.py
   ```

### Heroku Deployment

The bot is ready for Heroku deployment with the included files:

- **`Procfile`**: Specifies worker dyno configuration
- **`runtime.txt`**: Python version specification
- **`app.json`**: Heroku app configuration
- **`requirements.txt`**: Python dependencies including gunicorn

See [Heroku Deployment Guide](heroku_deployment_guide.md) for detailed instructions.

## 📱 Bot Commands

| Command | Description |
|---------|-------------|
| `/start` | Show welcome message and help information |
| `/help` | Display help information |
| `/search <song name>` | Search for songs and download the best match directly |
| `/join` | Get information about joining the official channel |
| `/debug` | Test API connection (admin only) |



## 🔧 API Endpoints

### Download Endpoint
```
POST https://onemoretry-25906a9264a7.herokuapp.com/api/download
```

**Headers:**
```
X-API-Key: zefron@123
Content-Type: application/json
```

**Request Body:**
```json
{
  "track_id": "YOUTUBE_VIDEO_ID",
  "platform": "youtube",
  "media_type": "audio",
  "format": "mp3",
  "quality": "best"
}
```

### Search Endpoint
```
POST https://onemoretry-25906a9264a7.herokuapp.com/api/search
```

**Headers:**
```
X-API-Key: zefron@123
Content-Type: application/json
```

**Request Body:**
```json
{
  "query": "song name or artist",
  "platform": "youtube"
}
```

## 📁 Project Structure

```
youtube-music-bot/
├── telegram_bot.py          # Main bot script
├── requirements.txt         # Python dependencies
├── Procfile                # Heroku worker configuration
├── runtime.txt             # Python version for Heroku
├── app.json                # Heroku app configuration
├── config.example          # Environment variables template
├── heroku_deployment_guide.md  # Deployment instructions
└── README.md               # This file
```

## 🎯 Usage Examples

### 1. Direct YouTube Link
Send any YouTube link to the bot:
```
https://www.youtube.com/watch?v=dQw4w9WgXcQ
```

### 2. Search and Download
Use the search command to find songs:
```
/search tu hai kahan
/search despacito
/search shape of you
```

The bot will automatically:
1. Search for the song
2. Download the best match
3. Send the audio file directly

## 🚨 Error Handling

The bot includes comprehensive error handling for:
- Invalid YouTube URLs
- API failures
- Download errors
- Channel membership verification
- Telegram API errors

## 🔍 Debugging

Use the `/debug` command to test API connectivity:
```
/debug
```

This will verify:
- Bot token validity
- API endpoint accessibility
- Authentication success

## 📋 Requirements

- `pyTelegramBotAPI==4.14.0` - Telegram Bot API wrapper
- `requests==2.31.0` - HTTP library for API calls
- `python-dotenv==1.0.0` - Environment variable management
- `urllib3==2.0.7` - HTTP client library
- `gunicorn==21.2.0` - WSGI server for Heroku

## 🚀 Deployment

### Heroku (Recommended)
1. Use the included `app.json` for one-click deployment
2. Set environment variables in Heroku dashboard
3. Deploy as a worker dyno

### Manual Deployment
1. Create Heroku app
2. Set config vars
3. Deploy using included `Procfile`

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

- **Official Channel**: [@bots_update_all](https://t.me/bots_update_all)
- **Issues**: Report bugs through the channel
- **Features**: Request new features via the channel

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🔄 Recent Updates

- ✅ Added mandatory channel membership requirement
- ✅ Implemented direct audio download from search results
- ✅ Added `/join` command for channel information
- ✅ Prepared for Heroku deployment
- ✅ Enhanced error handling and user feedback
- ✅ Removed unnecessary test files
- ✅ Added comprehensive documentation

---

**Note**: Make sure to join [@bots_update_all](https://t.me/bots_update_all) to use this bot! 🚀

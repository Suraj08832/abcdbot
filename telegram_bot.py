import requests
import telebot
import re
from urllib.parse import urlparse, parse_qs
import os
from dotenv import load_dotenv
import urllib.parse

# Load environment variables
load_dotenv()

# Bot configuration
BOT_TOKEN = os.getenv('BOT_TOKEN','8265524035:AAFKe2RtmizbnBelm2--mgaM3wLFwicZt04')
API_BASE_URL = os.getenv('API_BASE_URL', 'https://onemoretry-25906a9264a7.herokuapp.com')
API_KEY = os.getenv('API_KEY', 'zefron@123')

# Initialize bot
bot = telebot.TeleBot(BOT_TOKEN)



def extract_video_id(url):
    """Extract YouTube video ID from various YouTube URL formats"""
    # Handle different YouTube URL formats
    patterns = [
        r'(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/)([^&\n?#]+)',
        r'youtube\.com\/watch\?.*v=([^&\n?#]+)',
        r'youtu\.be\/([^&\n?#]+)'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    
    return None



def search_youtube_songs(query):
    """Search for YouTube songs by name"""
    api_url = f"{API_BASE_URL}/api/search"
    headers = {
        "X-API-Key": API_KEY,
        "Content-Type": "application/json"
    }
    
    data = {
        "query": query,
        "platform": "youtube",
        "limit": 5  # Limit to 5 results
    }
    
    try:
        response = requests.post(api_url, headers=headers, json=data, timeout=30)
        if response.status_code == 200:
            result = response.json()
            # Check if we have results in the response
            if result.get('results') and len(result.get('results', [])) > 0:
                return {
                    'success': True,
                    'results': result.get('results', [])
                }
            else:
                return {
                    'success': False,
                    'error': 'No search results found'
                }
        else:
            return {
                'success': False,
                'error': f"Search API request failed with status {response.status_code}"
            }
    except requests.exceptions.RequestException as e:
        return {
            'success': False,
            'error': f"Search request failed: {str(e)}"
        }

def search_youtube_web(query):
    """Search for YouTube videos using web scraping approach"""
    try:
        # Use a simple search approach by constructing a YouTube search URL
        search_query = urllib.parse.quote(query)
        search_url = f"https://www.youtube.com/results?search_query={search_query}"
        
        # Send a request to get the search results page
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        response = requests.get(search_url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            # Extract video IDs from the page
            video_pattern = r'"videoId":"([^"]+)"'
            title_pattern = r'"title":{"runs":\[{"text":"([^"]+)"'
            
            video_ids = re.findall(video_pattern, response.text)
            titles = re.findall(title_pattern, response.text)
            
            # Get unique video IDs (first 5)
            unique_video_ids = list(dict.fromkeys(video_ids))[:5]
            
            if unique_video_ids:
                results = []
                for i, video_id in enumerate(unique_video_ids):
                    title = titles[i] if i < len(titles) else f"Video {i+1}"
                    results.append({
                        'id': video_id,
                        'title': title,
                        'artist': 'Unknown Artist',
                        'channel': 'YouTube'
                    })
                
                return {
                    'success': True,
                    'results': results
                }
            else:
                return {
                    'success': False,
                    'error': 'No videos found'
                }
        else:
            return {
                'success': False,
                'error': f'Search request failed with status {response.status_code}'
            }
            
    except Exception as e:
        return {
            'success': False,
            'error': f'Search failed: {str(e)}'
        }

def download_youtube_audio(video_id):
    """Download YouTube audio using the Heroku API"""
    api_url = f"{API_BASE_URL}/api/download"
    headers = {
        "X-API-Key": API_KEY,
        "Content-Type": "application/json"
    }
    
    data = {
        "track_id": video_id,
        "platform": "youtube",
        "media_type": "audio",
        "format": "mp3",
        "quality": "best"
    }
    
    try:
        response = requests.post(api_url, headers=headers, json=data, timeout=30)
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                download_url = result.get('download_url')
                
                # Validate and fix the download URL
                if download_url:
                    # If it's a relative path, make it absolute
                    if download_url.startswith('/'):
                        download_url = f"{API_BASE_URL}{download_url}"
                    # If it doesn't start with http, prepend the base URL
                    elif not download_url.startswith(('http://', 'https://')):
                        download_url = f"{API_BASE_URL}/{download_url.lstrip('/')}"
                    
                    # URL encode the filename to handle special characters
                    try:
                        from urllib.parse import quote
                        if '/api/download/' in download_url:
                            base_url = download_url.split('/api/download/')[0] + '/api/download/'
                            filename = download_url.split('/api/download/')[1]
                            encoded_filename = quote(filename, safe='')
                            download_url = base_url + encoded_filename
                    except:
                        pass  # If encoding fails, use original URL
                
                # Validate the final URL
                if not download_url or not download_url.startswith(('http://', 'https://')):
                    return {
                        'success': False,
                        'error': f"Invalid download URL received: {result.get('download_url')}"
                    }
                

                
                # Debug: Log the final URL
                print(f"🔗 Final download URL: {download_url}")
                print(f"📝 Title: {result.get('title', 'Unknown Title')}")
                print(f"⏱️ Duration: {result.get('duration', 'Unknown Duration')}")
                
                return {
                    'success': True,
                    'download_url': download_url,
                    'title': result.get('title', 'Unknown Title'),
                    'duration': result.get('duration', 'Unknown Duration')
                }
            else:
                return {
                    'success': False,
                    'error': result.get('error', 'Unknown error occurred')
                }
        else:
            return {
                'success': False,
                'error': f"API request failed with status {response.status_code}"
            }
    except requests.exceptions.RequestException as e:
        return {
            'success': False,
            'error': f"Request failed: {str(e)}"
        }

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    """Send welcome message and help information"""
    welcome_text = f"""
🎵 **Welcome to YouTube Music Downloader Bot!** 🎵

**How it works:**
1. Send me a YouTube link
2. I'll download the audio and send it to you
3. Enjoy your music! 🎶

**Search & Download:**
• Use `/search <song name>` to find and download songs instantly
• I'll automatically send you the audio of the best match!
  
**Supported formats:**
• YouTube links (youtube.com, youtu.be)
• Direct video IDs
• Song name searches

**Available Commands:**
/start - Show this help message
/help - Show this help message
/search <song name> - Search for songs and show results
/song <song name> - Directly download the first search result
/debug - Test API connection (admin only)

**Examples:**
• Send me a YouTube link like:
  `https://www.youtube.com/watch?v=dQw4w9WgXcQ`
• Or search and download instantly:
  `/song tu hai kahan`
  `/song despacito`
  `/song shape of you`

**🔗 API Base URL:** {API_BASE_URL}
**🔑 API Key:** {API_KEY}
"""
    bot.reply_to(message, welcome_text, parse_mode='Markdown')



@bot.message_handler(commands=['search'])
def search_songs(message):
    """Search for songs by name and show results"""
    try:
        # Extract search query from command
        query = message.text.replace('/search', '').strip()
        
        if not query:
            bot.reply_to(message, "🔍 **Usage:** `/search <song name>`\n\n**Example:** `/search never gonna give you up`", parse_mode='Markdown')
            return
        
        # Send processing message
        processing_msg = bot.reply_to(message, f"🔍 Searching for: **{query}**...", parse_mode='Markdown')
        
        # Search for songs using web scraping (since API search is broken)
        result = search_youtube_web(query)
        
        if result['success']:
            songs = result['results']
            if songs:
                # Show all results
                results_text = f"🎵 **Search Results for:** {query}\n\n"
                
                for i, song in enumerate(songs[:5], 1):
                    title = song.get('title', 'Unknown Title')
                    video_id = song.get('id', '')
                    results_text += f"{i}. **{title}**\n"
                    results_text += f"   🔗 [Watch](https://youtube.com/watch?v={video_id})\n"
                    results_text += f"   📥 [Download](https://youtube.com/watch?v={video_id})\n\n"
                
                results_text += "💡 **Tip:** Use `/song <song name>` to directly download the first result!"
                
                bot.edit_message_text(
                    results_text,
                    chat_id=message.chat.id,
                    message_id=processing_msg.message_id,
                    parse_mode='Markdown'
                )
            else:
                bot.edit_message_text(
                    f"❌ **No search results found** for: **{query}**\n\n💡 **Try these alternatives:**\n• Use different keywords\n• Check spelling\n• Try the English title\n• Send me a YouTube link directly\n\n**Example:** `https://youtube.com/watch?v=VIDEO_ID`",
                    chat_id=message.chat.id,
                    message_id=processing_msg.message_id,
                    parse_mode='Markdown'
                )
        else:
            bot.edit_message_text(
                f"❌ **Search failed:** {result['error']}\n\n💡 **Try these alternatives:**\n• Use different keywords\n• Check spelling\n• Try the English title\n• Send me a YouTube link directly\n\n**Example:** `https://youtube.com/watch?v=VIDEO_ID`",
                chat_id=message.chat.id,
                message_id=processing_msg.message_id,
                parse_mode='Markdown'
            )
            
    except Exception as e:
        bot.reply_to(message, f"❌ Search error: {str(e)}")

@bot.message_handler(commands=['song'])
def download_song_direct(message):
    """Directly download the first search result for a song name"""
    try:
        # Extract search query from command
        query = message.text.replace('/song', '').strip()
        
        if not query:
            bot.reply_to(message, "🎵 **Usage:** `/song <song name>`\n\n**Example:** `/song tu hai kahan`\n\nThis will directly download the first search result!", parse_mode='Markdown')
            return
        
        # Send processing message
        processing_msg = bot.reply_to(message, f"🔍 Searching for: **{query}**...", parse_mode='Markdown')
        
        # Search for songs using web scraping
        result = search_youtube_web(query)
        
        if result['success']:
            songs = result['results']
            if songs:
                # Get the first (best) result
                first_song = songs[0]
                title = first_song.get('title', 'Unknown Title')
                artist = first_song.get('artist', '')
                channel = first_song.get('channel', '')
                video_id = first_song.get('id', '')
                
                # Update processing message to show we're downloading
                bot.edit_message_text(
                    f"🎵 **Found:** {title}\n👤 Artist: {artist or 'Unknown'}\n📺 Channel: {channel or 'Unknown'}\n\n⏳ **Downloading audio...**",
                    chat_id=message.chat.id,
                    message_id=processing_msg.message_id,
                    parse_mode='Markdown'
                )
                
                # Download the audio directly
                download_result = download_youtube_audio(video_id)
                
                if download_result['success']:
                    download_url = download_result['download_url']
                    
                    # Send the audio file directly
                    try:
                        # Clean the title for Markdown compatibility
                        clean_title = re.sub(r'[^\w\s\-\.]', '', title)[:50]  # Remove special chars and limit length
                        clean_caption = f"🎵 {clean_title}\n👤 Artist: {artist or 'Unknown'}\n📺 Channel: {channel or 'Unknown'}\n🔗 Watch: https://youtube.com/watch?v={video_id}"
                        
                        bot.send_audio(
                            message.chat.id,
                            download_url,
                            title=clean_title,
                            performer=artist or 'Unknown Artist',
                            caption=clean_caption
                        )
                        
                        # Delete the processing message since we sent the audio
                        bot.delete_message(message.chat.id, processing_msg.message_id)
                        
                    except Exception as e:
                        bot.edit_message_text(
                            f"❌ **Failed to send audio:** {str(e)}\n\n💡 **Alternative:** Send me the YouTube link directly: https://youtube.com/watch?v={video_id}",
                            chat_id=message.chat.id,
                            message_id=processing_msg.message_id,
                            parse_mode='Markdown'
                        )
                else:
                    bot.edit_message_text(
                        f"❌ **Download failed:** {download_result['error']}\n\n💡 **Alternative:** Send me the YouTube link directly: https://youtube.com/watch?v={video_id}",
                        chat_id=message.chat.id,
                        message_id=processing_msg.message_id,
                        parse_mode='Markdown'
                    )
            else:
                bot.edit_message_text(
                    f"❌ **No search results found** for: **{query}**\n\n💡 **Try these alternatives:**\n• Use different keywords\n• Check spelling\n• Try the English title\n• Send me a YouTube link directly\n\n**Example:** `https://youtube.com/watch?v=VIDEO_ID`",
                    chat_id=message.chat.id,
                    message_id=processing_msg.message_id,
                    parse_mode='Markdown'
                )
        else:
            bot.edit_message_text(
                f"❌ **Search failed:** {result['error']}\n\n💡 **Try these alternatives:**\n• Use different keywords\n• Check spelling\n• Try the English title\n• Send me a YouTube link directly\n\n**Example:** `https://youtube.com/watch?v=VIDEO_ID`",
                chat_id=message.chat.id,
                message_id=processing_msg.message_id,
                parse_mode='Markdown'
            )
            
    except Exception as e:
        bot.reply_to(message, f"❌ Search error: {str(e)}")

@bot.message_handler(commands=['debug'])
def debug_api(message):
    """Debug API connection (admin only)"""
    # Simple admin check - you can modify this
    if str(message.from_user.id) in ["YOUR_TELEGRAM_USER_ID"]:  # Replace with your Telegram user ID
        try:
            # Test with a sample video ID
            test_video_id = "dQw4w9WgXcQ"
            result = download_youtube_audio(test_video_id)
            
            debug_info = f"""
🔍 **API Debug Information**

**Test Video ID:** {test_video_id}
**API Response:** {result}

**API Base URL:** {API_BASE_URL}
**API Key:** {API_KEY}
"""
            bot.reply_to(message, debug_info, parse_mode='Markdown')
        except Exception as e:
            bot.reply_to(message, f"❌ Debug failed: {str(e)}")
    else:
        bot.reply_to(message, "❌ Admin access required for debug command")

@bot.message_handler(func=lambda message: 'youtube.com' in message.text or 'youtu.be' in message.text)
def handle_youtube_link(message):
    """Handle YouTube links and download audio"""
    try:
        # Extract video ID
        video_id = extract_video_id(message.text)
        
        if not video_id:
            bot.reply_to(message, "❌ Could not extract video ID from the YouTube link. Please check the URL and try again.")
            return
        
        # Send processing message
        processing_msg = bot.reply_to(message, "⏳ Processing your YouTube link... Please wait while I download the audio.")
        
        # Download audio
        result = download_youtube_audio(video_id)
        
        if result['success']:
            # Update processing message
            bot.edit_message_text(
                "✅ Audio downloaded successfully! Sending to you...",
                chat_id=message.chat.id,
                message_id=processing_msg.message_id
            )
            
            try:
                # Debug: Log the download URL
                print(f"🔗 Attempting to send audio with URL: {result['download_url']}")
                
                # Clean the title for better compatibility
                clean_title = re.sub(r'[^\w\s\-\.]', '', result['title'])[:50]
                clean_caption = f"🎵 {clean_title}\n\nDownloaded via YouTube Music Bot"
                
                # Send audio file
                bot.send_audio(
                    message.chat.id,
                    result['download_url'],
                    title=clean_title,
                    duration=result['duration'],
                    caption=clean_caption
                )
                
                # Delete processing message
                bot.delete_message(message.chat.id, processing_msg.message_id)
                
            except Exception as e:
                error_msg = f"❌ Failed to send audio: {str(e)}"
                print(f"🚨 Error sending audio: {e}")
                print(f"🔗 Download URL was: {result['download_url']}")
                bot.edit_message_text(
                    error_msg,
                    chat_id=message.chat.id,
                    message_id=processing_msg.message_id
                )
        else:
            # Update processing message with error
            bot.edit_message_text(
                f"❌ Download failed: {result['error']}",
                chat_id=message.chat.id,
                message_id=processing_msg.message_id
            )
            
    except Exception as e:
        bot.reply_to(message, f"❌ An error occurred: {str(e)}")

@bot.message_handler(func=lambda message: True)
def handle_other_messages(message):
    """Handle other messages"""
    if message.text.startswith('/'):
        return
    
    # Check if it might be a song name
    if len(message.text.strip()) > 3 and not any(char in message.text for char in ['http', 'www', '.com', '.be']):
        bot.reply_to(message, f"🎵 **Did you want to search for:** \"{message.text}\"?\n\nUse: `/search {message.text}` to find and download this song instantly!", parse_mode='Markdown')
    else:
        bot.reply_to(message, "🎵 Send me a YouTube link to download the audio, or use `/search <song name>` to find and download songs directly!")

def main():
    """Main function to run the bot"""
    print("🤖 Starting YouTube Music Downloader Bot...")
    print(f"🔗 API Base URL: {API_BASE_URL}")
    print(f"🔑 API Key: {API_KEY}")
    print("✅ Bot is running! Press Ctrl+C to stop.")
    
    try:
        bot.polling(none_stop=True, timeout=60)
    except KeyboardInterrupt:
        print("\n🛑 Bot stopped by user")
    except Exception as e:
        print(f"❌ Bot error: {e}")

if __name__ == "__main__":
    main()

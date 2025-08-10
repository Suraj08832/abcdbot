# 🚀 Heroku Deployment Guide

## Prerequisites
- Heroku account
- Git installed
- Heroku CLI installed

## Step 1: Prepare Your Bot
1. Make sure you have your Telegram Bot Token
2. The API configuration is already set up in the code

## Step 2: Deploy to Heroku

### Option 1: Using Heroku CLI
```bash
# Login to Heroku
heroku login

# Create a new Heroku app
heroku create your-app-name

# Set environment variables
heroku config:set BOT_TOKEN=your_bot_token_here
heroku config:set API_BASE_URL=https://onemoretry-25906a9264a7.herokuapp.com
heroku config:set API_KEY=zefron@123

# Deploy your code
git add .
git commit -m "Initial deployment"
git push heroku main

# Start the worker dyno
heroku ps:scale worker=1
```

### Option 2: Using Heroku Dashboard
1. Go to [Heroku Dashboard](https://dashboard.heroku.com/)
2. Click "New" → "Create new app"
3. Choose app name and region
4. Connect your GitHub repository
5. Set environment variables in Settings → Config Vars:
   - `BOT_TOKEN`: Your Telegram bot token
   - `API_BASE_URL`: https://onemoretry-25906a9264a7.herokuapp.com
   - `API_KEY`: zefron@123
6. Deploy from GitHub

## Step 3: Verify Deployment
1. Check your bot is running: `heroku logs --tail`
2. Test your bot by sending a message
3. Check dyno status: `heroku ps`

## Important Notes
- **Worker Dyno**: This bot runs as a worker dyno, not a web dyno
- **Environment Variables**: Make sure all required env vars are set
- **Logs**: Use `heroku logs --tail` to monitor bot activity
- **Scaling**: The bot will run on one worker dyno by default

## Troubleshooting
- If the bot doesn't respond, check the logs
- Ensure the worker dyno is running: `heroku ps:scale worker=1`
- Verify environment variables are set correctly
- Check that your bot token is valid

## Support
For issues, check the logs or contact support through the official channel: @bots_update_all

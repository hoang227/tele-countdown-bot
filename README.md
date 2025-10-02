# Telegram Countdown Bot

A Telegram bot that sends daily countdown messages at midnight to a group chat, counting down to a specific target date.

## Features

- ⏰ Daily countdown messages at midnight
- 🌍 Timezone support
- 📊 Detailed countdown (days, hours, minutes, seconds)
- 🔄 Automatic scheduling
- 📝 Comprehensive logging
- 🛡️ Error handling and recovery

## Setup Instructions

### 1. Create a Telegram Bot

1. Open Telegram and search for `@BotFather`
2. Send `/newbot` command
3. Follow the instructions to create your bot
4. Save the bot token you receive

### 2. Get Your Group Chat ID

1. Add `@userinfobot` to your group
2. Send any message in the group
3. The bot will reply with the chat ID (it's a negative number for groups)
4. Save this chat ID

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Set the following environment variables:

```bash
export TELEGRAM_BOT_TOKEN="your_bot_token_here"
export CHAT_ID="your_chat_id_here"
export TARGET_DATE="2024-12-15"  # Your target date in YYYY-MM-DD format
export TIMEZONE="America/New_York"  # Your timezone (optional, defaults to UTC)
```

### 5. Run the Bot

```bash
python countdown_bot.py
```

## Configuration Options

### Environment Variables

- `TELEGRAM_BOT_TOKEN`: Your bot token from @BotFather (required)
- `CHAT_ID`: Your group chat ID (required)
- `TARGET_DATE`: Target date in YYYY-MM-DD format (default: 2024-12-31)
- `TIMEZONE`: Timezone for midnight scheduling (default: UTC)

### Common Timezones

- `UTC`: Coordinated Universal Time
- `America/New_York`: Eastern Time
- `America/Los_Angeles`: Pacific Time
- `Europe/London`: British Time
- `Asia/Tokyo`: Japan Time

## How It Works

1. The bot calculates the time remaining until your target date
2. Every day at midnight (in your specified timezone), it sends a countdown message
3. The message shows days, hours, minutes, and seconds remaining
4. When the target date arrives, it sends a celebration message
5. The bot continues running and will handle errors gracefully

## Example Messages

**Countdown Message:**
```
⏰ Countdown: 45 days, 12 hours, 30 minutes, 15 seconds remaining!
```

**Final Message:**
```
🎉 The countdown is over! The target date has arrived!
```

## Logging

The bot creates a log file `countdown_bot.log` with detailed information about:
- Message sending status
- Scheduling information
- Error messages
- Bot startup and shutdown

## Troubleshooting

### Bot Not Sending Messages
- Check that your bot token is correct
- Ensure the bot is added to your group
- Verify the chat ID is correct (should be negative for groups)

### Wrong Timezone
- Use the correct timezone name from the pytz library
- Common timezone names are listed above

### Bot Stops Working
- Check the log file for error messages
- The bot will automatically retry after errors
- Restart the bot if needed

## 🌐 Cloud Deployment (Recommended)

Deploy your bot to the cloud so it runs 24/7 without keeping your computer on!

### 🚂 Railway (Easiest - Recommended)

Railway is the simplest way to deploy your bot:

1. **Sign up**: Go to [railway.app](https://railway.app) and sign up with GitHub
2. **Deploy**: Click "New Project" → "Deploy from GitHub repo"
3. **Connect**: Select your repository with the bot code
4. **Set Environment Variables**:
   - `TELEGRAM_BOT_TOKEN`: Your bot token
   - `CHAT_ID`: Your chat ID
   - `TARGET_DATE`: Your target date (YYYY-MM-DD)
   - `TIMEZONE`: Your timezone (optional, defaults to UTC)
5. **Deploy**: Railway will automatically deploy your bot!

**Cost**: Free tier available, then $5/month for hobby plan

### 🟣 Heroku

1. **Install Heroku CLI**: Download from [heroku.com](https://devcenter.heroku.com/articles/heroku-cli)
2. **Login**: `heroku login`
3. **Create app**: `heroku create your-bot-name`
4. **Set environment variables**:
   ```bash
   heroku config:set TELEGRAM_BOT_TOKEN="your_token"
   heroku config:set CHAT_ID="your_chat_id"
   heroku config:set TARGET_DATE="2025-12-15"
   heroku config:set TIMEZONE="America/New_York"
   ```
5. **Deploy**: `git push heroku main`

**Cost**: Free tier discontinued, starts at $7/month

### 🐳 Docker Deployment

Deploy to any Docker-compatible platform (DigitalOcean, AWS, Google Cloud, etc.):

1. **Build image**: `docker build -t countdown-bot .`
2. **Run container**:
   ```bash
   docker run -d \
     -e TELEGRAM_BOT_TOKEN="your_token" \
     -e CHAT_ID="your_chat_id" \
     -e TARGET_DATE="2025-12-15" \
     -e TIMEZONE="America/New_York" \
     --name countdown-bot \
     countdown-bot
   ```

### 🔧 Other Cloud Options

- **Render**: Similar to Railway, good free tier
- **DigitalOcean App Platform**: $5/month, very reliable
- **AWS Lambda**: Serverless, pay per execution
- **Google Cloud Run**: Serverless containers
- **Azure Container Instances**: Simple container hosting

## 🏠 Local Production (Advanced)

For running on your own server:

1. **Process Management**: Use `systemd`, `supervisor`, or `pm2` to keep the bot running
2. **Log Rotation**: Set up log rotation for the log file
3. **Monitoring**: Monitor the bot's health and restart if needed
4. **Security**: Keep your bot token secure and never commit it to version control

### Example systemd Service

Create `/etc/systemd/system/countdown-bot.service`:

```ini
[Unit]
Description=Telegram Countdown Bot
After=network.target

[Service]
Type=simple
User=your_username
WorkingDirectory=/path/to/your/bot
Environment=TELEGRAM_BOT_TOKEN=your_token
Environment=CHAT_ID=your_chat_id
Environment=TARGET_DATE=2025-12-15
Environment=TIMEZONE=America/New_York
ExecStart=/usr/bin/python3 countdown_bot.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Then enable and start the service:

```bash
sudo systemctl enable countdown-bot
sudo systemctl start countdown-bot
```
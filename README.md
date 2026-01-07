# Telegram Bot Template

A comprehensive Python template for creating Telegram bots using the `python-telegram-bot` library. This template includes Docker support, GitHub Actions CI/CD, and example handlers to help you get started quickly.

## Features

- Modern Python async/await syntax
- Clean project structure with modular handlers
- Environment-based configuration
- Docker and docker-compose support
- GitHub Actions CI/CD pipeline
- Example command handlers and inline keyboards
- Error handling and logging
- Type hints throughout the codebase

## Prerequisites

- Python 3.11 or higher
- A Telegram Bot Token (get one from [@BotFather](https://t.me/BotFather))
- Docker and docker-compose (optional, for containerized deployment)

## Quick Start

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd bot-telegram-template
```

### 2. Set Up Environment

Create a `.env` file from the example:

```bash
cp .env.example .env
```

Edit `.env` and add your bot token:

```env
BOT_TOKEN=your_bot_token_from_botfather
LOG_LEVEL=INFO
```

### 3. Install Dependencies

#### Using Python Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

#### Using Docker

```bash
docker-compose up -d
```

### 4. Run the Bot

#### Without Docker

```bash
python bot.py
```

#### With Docker

```bash
docker-compose up -d
```

View logs:

```bash
docker-compose logs -f bot
```

## Project Structure

```
bot-telegram-template/
├── .github/
│   └── workflows/
│       └── ci.yml              # GitHub Actions CI/CD pipeline
├── handlers/                   # Command and callback handlers
│   ├── __init__.py
│   ├── start.py               # /start command
│   ├── help_command.py        # /help command
│   ├── echo.py                # Echo message handler
│   ├── button.py              # Inline keyboard example
│   └── handle_button.py       # Button callback handler
├── bot.py                     # Main application entry point
├── config.py                  # Configuration management
├── requirements.txt           # Python dependencies
├── Dockerfile                 # Docker configuration
├── docker-compose.yml         # Docker Compose configuration
├── .env.example              # Example environment variables
├── .gitignore                # Git ignore rules
└── README.md                 # This file
```

## Available Commands

Once your bot is running, you can interact with it using these commands:

- `/start` - Start the bot and get a welcome message
- `/help` - Display help information and available commands
- `/button` - Show an example of inline keyboard buttons

The bot will also echo back any text message you send to it.

## Adding New Commands

To add a new command to your bot:

1. Create a new handler file in the `handlers/` directory:

```python
# handlers/mycommand.py
from telegram import Update
from telegram.ext import ContextTypes

async def mycommand(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handler for /mycommand"""
    await update.message.reply_text("This is my custom command!")
```

2. Import and register the handler in `bot.py`:

```python
from handlers import mycommand

# Add this in the main() function:
application.add_handler(CommandHandler("mycommand", mycommand.mycommand))
```

## Configuration

All configuration is managed through environment variables. See `.env.example` for available options:

- `BOT_TOKEN` - Your Telegram bot token (required)
- `LOG_LEVEL` - Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
- `DATABASE_URL` - Database connection string (if needed)
- `ADMIN_IDS` - Comma-separated list of admin user IDs

## Deployment

### Docker Deployment

The template includes Docker support for easy deployment:

```bash
# Build and run with docker-compose
docker-compose up -d

# View logs
docker-compose logs -f

# Stop the bot
docker-compose down
```

### Manual Deployment

1. Set up Python 3.11+ on your server
2. Clone the repository
3. Create and configure `.env` file
4. Install dependencies: `pip install -r requirements.txt`
5. Run the bot: `python bot.py`

For production, consider using a process manager like `systemd` or `supervisor`.

### GitHub Actions

The template includes a CI/CD pipeline that:

- Runs linting with flake8
- Checks for Python syntax errors
- Builds Docker image
- Optionally deploys to your server (uncomment the deploy job)

To enable automatic deployment, add these secrets to your GitHub repository:

- `SERVER_HOST` - Your server's hostname or IP
- `SERVER_USER` - SSH username
- `SSH_PRIVATE_KEY` - SSH private key for authentication

## Development

### Code Style

The project follows PEP 8 style guidelines. You can check your code with:

```bash
pip install flake8
flake8 .
```

### Testing

To add tests, create a `tests/` directory and use pytest:

```bash
pip install pytest
pytest
```

## Troubleshooting

### Bot doesn't respond

- Check that your bot token is correct in the `.env` file
- Verify the bot is running without errors in the logs
- Make sure you've started a chat with your bot on Telegram

### Import errors

- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check that you're using Python 3.11 or higher

### Docker issues

- Make sure Docker and docker-compose are installed
- Check that port conflicts aren't preventing the container from starting
- View logs with `docker-compose logs -f`

## Contributing

Feel free to fork this template and customize it for your needs. If you find bugs or have suggestions for improvements, please open an issue or submit a pull request.

## License

See the LICENSE file for details.

## Resources

- [python-telegram-bot Documentation](https://docs.python-telegram-bot.org/)
- [Telegram Bot API](https://core.telegram.org/bots/api)
- [BotFather - Create your bot](https://t.me/BotFather)

## Template Checklist

When using this template, remember to:

- [ ] Get a bot token from [@BotFather](https://t.me/BotFather)
- [ ] Create a `.env` file with your bot token
- [ ] Customize the welcome message in `handlers/start.py`
- [ ] Update this README with your project-specific information
- [ ] Add your own command handlers
- [ ] Configure GitHub Actions secrets if using auto-deployment
- [ ] Remove or modify example handlers as needed
- [ ] Update the LICENSE file if needed

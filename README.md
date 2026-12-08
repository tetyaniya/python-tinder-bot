# Python Tinder Bot

A Telegram dating assistant built with Python as part of the JavaRush Python Marathon.

## Features

- Telegram Bot API integration
- Command and text message handling
- Interactive inline buttons
- Callback query handling
- Text templates and image resources
- Secure token management using environment variables

## Tech Stack

- Python
- python-telegram-bot
- python-dotenv
- OpenAI SDK
- uv
- Git

## Installation

Clone the repository:

```bash
git clone https://github.com/tetyaniya/python-tinder-bot.git
cd python-tinder-bot
```

Create a virtual environment and install dependencies:

```bash
uv venv
uv pip install -r requirements.txt
```

Create a `.env` file based on `.env.example` and add your Telegram bot token.

## Run

```bash
uv run python bot.py
```

## Project Status

🚧 In development.

Planned features include OpenAI API integration, AI-generated dating profiles, conversation suggestions, and personalized messages.

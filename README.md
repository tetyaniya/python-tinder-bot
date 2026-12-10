# Python Tinder Bot

A Telegram dating assistant built with Python as part of the JavaRush Python Marathon.

## Features

- AI-powered dating profile generation
- Personalized conversation openers
- Conversation analysis and reply suggestions
- Date invitation generation
- Interactive celebrity dating simulations
- Direct conversations with ChatGPT
- Telegram Bot API and OpenAI API integration
- Interactive commands and inline buttons
- Conversation state management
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

Create a `.env` file based on `.env.example` and add your Telegram Bot and OpenAI API tokens.

## Run

```bash
uv run python bot.py
```

## Project Status

✅ All core features implemented.
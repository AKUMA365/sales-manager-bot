Sales Manager Telegram Bot

An asynchronous Telegram bot designed to serve as an automated workspace for sales managers. This tool streamlines the sales process by allowing users to manage deals, track statuses, and perform CRUD operations directly through Telegram, eliminating the need for complex external CRM systems.
Features

    Deal Lifecycle Management: Track and update active deals with intuitive status transitions (New -> In Progress -> Success/Cancelled).

    FSM-based Data Entry: Seamlessly add new deals using Finite State Machine (FSM) workflows for structured data input.

    Persistent Storage: Utilizes SQLAlchemy with SQLite to ensure data integrity and fast retrieval.

    Interactive UI: Built with Aiogram 3.x and Inline Keyboards for a mobile-first, responsive user experience.

    Asynchronous Architecture: High-performance execution ensuring the bot remains responsive under load.

Tech Stack

    Language: Python 3.10+

    Framework: Aiogram 3.x

    Database: SQLAlchemy (ORM) + Aiosqlite

    Dependencies: python-dotenv, greenlet

Getting Started
Prerequisites

    Python 3.10 or higher.

    A Telegram Bot Token (obtainable via @BotFather).

Installation

    Clone the repository:
    Bash

    git clone https://github.com/AKUMA365/sales-manager-bot.git
    cd sales-manager-bot

    Set up a virtual environment:
    Bash

    python -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate

    Install dependencies:
    Bash

    pip install -r requirements.txt

    Configure environment variables:
    Create a .env file in the project root:
    Plaintext

    BOT_TOKEN=your_telegram_bot_token_here

    Run the bot:
    Bash

    python main.py

Project Structure
Plaintext

├── app/
│   ├── config.py        # Bot configuration and initialization
│   ├── models.py        # Database models (SQLAlchemy) and engine
│   ├── keyboards.py     # Inline keyboard layouts
│   ├── states.py        # FSM states for deal creation
│   └── handlers.py      # Logic, commands, and database queries
├── main.py              # Application entry point
├── requirements.txt     # Dependencies
└── .env                 # Secret environment variables

Database Management

The bot automatically initializes the SQLite database upon the first launch. The schema is defined in app/models.py, ensuring all required tables are created locally without external setup.
License

This project is licensed under the MIT License. See the LICENSE file for details.
# AI Game Bot with Awesome Claude Skills

This project leverages the curated skills from [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills).

## Project Structure

- `skills/`: Contains the full library of Claude Skills and MCP definitions.
- `bot.py`: A template script for a Claude-powered AI bot using Composio skills.
- `requirements.txt`: Python dependencies.

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set Environment Variables**:
   Create a `.env` file or set the following in your environment:
   - `ANTHROPIC_API_KEY`: Your Anthropic API key.
   - `COMPOSIO_API_KEY`: Your Composio API key (get one at [composio.dev](https://app.composio.dev/)).

3. **Initialize Composio**:
   ```bash
   composio login
   ```

4. **Run the Bot**:
   ```bash
   python bot.py
   ```

## Key Skills
You can find hundreds of pre-defined skills in the `skills/composio-skills/` directory. Each folder contains a `SKILL.md` that defines how the bot should use that specific tool.

For "sabse jaruri" (most important) skills, check:
- `skills/composio-skills/github-automation`
- `skills/composio-skills/slack-automation`
- `skills/composio-skills/discord-automation` (Ideal for game bots!)

# Contributing to Nexus

Thanks for your interest in Nexus! Bug reports, ideas, and pull requests are all welcome.

## Reporting a bug

Open an issue and include:

- Your operating system and Python version
- How you ran Nexus (command, with/without `sudo` or Administrator rights)
- What you expected to happen, and what actually happened
- Any error output (please remove your Telegram bot token and any private network details you don't want to share)

## Suggesting a feature

Open an issue describing the problem you're trying to solve first, then the feature you have in mind. Small, focused ideas that keep Nexus lightweight and readable fit the project best.

## Pull requests

1. Fork the repository and create a branch from `main`.
2. Keep changes small and focused — one fix or feature per pull request.
3. Match the existing style: short modules, plain functions, no new dependencies unless they're clearly needed (add them to `requirements.txt` if so).
4. Test your change on your own network: run `sudo python main.py` (Linux/macOS) or run your terminal as Administrator (Windows, with Npcap installed), and confirm a scan completes and the dashboard renders.
5. Never commit secrets or local state: no Telegram bot tokens, and no `known_devices.json` from your own network.
6. Describe what you changed and how you tested it in the pull request.

## A note on responsible use

Nexus is meant for monitoring networks you own or have permission to monitor. Please don't use it — or propose features for using it — to surveil other people's networks.

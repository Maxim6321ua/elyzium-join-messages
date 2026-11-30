# Join Messages — Elyzium

**English** · [Українська](README.uk.md)

Custom join/leave messages with rank prefix and a random phrase, each player in their language.

## Features
- Custom join/leave messages with rank prefix and a random phrase, each player in their language.

## Installation
1. Open **Releases** on the right and download **`endstone_join_messages-1.0.0-py3-none-any.whl`** from the latest release.
2. Copy the `.whl` file into the `plugins/` folder of your [Endstone](https://github.com/EndstoneMC/endstone) server.
3. Restart the server. In the console you should see `Enabling join_messages`.

**Requirements:** Endstone 0.11 or newer, Bedrock Dedicated Server 1.26.60+, Python 3.10+.

### Other Elyzium plugins
- **elyzium-ranks** — optional, enables extra features

## Commands
This plugin has no commands.

## Permissions
This plugin has no permissions of its own.

Grant permissions with any permission plugin (on Elyzium: [elyzium-ranks](https://github.com/Maxim6321ua/elyzium-ranks), `/rank`).

## Configuration
The default config is `src/endstone_join_messages/config.toml`; on first start it is copied to `plugins/join_messages/config.toml` in the server folder (edit it there, then restart). Comments in the file are in Ukrainian. Top-level sections/options: `join_format`, `leave_format`, `join_phrases`, `leave_phrases`.

## Languages
Every text is a lang key `ely.*`: players whose game is in Ukrainian see Ukrainian, everyone else sees English. Server-side texts use the `lang.json` bundled in the wheel. Forms and translatable chat messages are translated by the client, so install the **Elyzium Texts** resource pack from [elyzium-i18n](https://github.com/Maxim6321ua/elyzium-i18n) (without it players see raw keys like `ely.arena.title`).

## Building from source
```bash
pip install build
python -m build --wheel   # the wheel appears in dist/
```

---
Private repository of Timoxa Craft Studio (TCS). Part of the Elyzium Network plugin set.

# Runtime helpers and injected globals

Nighty 2.6.3 injects its scripting API into each script's execution namespace on Python 3.14. Do not install or import `nighty`, `discord.py`, or `discord.py-self`.

Keep standard-library and third-party imports inside the `@nightyScript` function when callbacks depend on them. Nighty can run scripts with separate global and local namespaces.

## Core objects

| Global | Purpose |
| --- | --- |
| `nightyScript` | Decorator that registers script metadata (`name`, `author`, `description`, `usage`). |
| `bot` | Primary Discord selfbot client. Supplies `@bot.command`, `@bot.listen`, `bot.add_listener`, `bot.remove_listener`, `bot.loop`, `bot.user`, and guild or channel caches. |
| `bot_app` | Nighty's application bot instance used for slash commands and interaction delivery. |
| `discord_bot` | Runtime Discord module exposing `Interaction`, `User`, `Member`, `Role`, `Attachment`, `ButtonStyle`, `InteractionResponseType`, and `discord_bot.ui` (Components V2). |
| `app_commands` | Slash command decorator namespace (`describe`, `choices`, `rename`, `Range`, `Choice`, `autocomplete`). |

## Commands and replies

| Global | Signature / usage | Purpose |
| --- | --- | --- |
| `@bot.command(...)` | `@bot.command(name, aliases, usage, description)` | Registers a prefix command using Nighty's configured `<p>` prefix. |
| `@slashCommand(...)` | `@slashCommand(name, description, group=None, group_description=None, nsfw=False)` | Registers a native Discord slash command. Returns an `app_commands.Command`. |
| `slashReply(...)` | `await slashReply(interaction, content, title=None, image=None, thumbnail=None, show_thumbnail=True)` | Sends a themed reply respecting Nighty's Private, Force-private, and Forward settings. Splits text past 4,000 characters. |
| `forwardEmbedMethod(...)` | `await forwardEmbedMethod(channel_id=..., title=..., content=..., image=...)` | Sends a legacy Nighty embed when `discord.Embed` is unavailable. |

Read [Native slash commands](slash-commands.md) and [Discord Components V2](components-v2.md) for full examples.

## Configuration and paths

| Global | Signature | Purpose |
| --- | --- | --- |
| `getConfigData()` | `getConfigData() -> dict` | Returns Nighty's shared config dictionary. |
| `updateConfigData(key, value)` | `updateConfigData(str, Any) -> None` | Saves a scalar value (bool, int, float, str) into Nighty's config store. |
| `getScriptsPath()` | `getScriptsPath() -> str` | Returns the absolute path to Nighty's scripts directory. |

Prefix every config key with your script name so scripts do not overwrite each other:

```python
KEY_ENABLED = "channel_notes_enabled"

if getConfigData().get(KEY_ENABLED) is None:
    updateConfigData(KEY_ENABLED, True)

enabled = bool(getConfigData().get(KEY_ENABLED, True))
```

Store lists, nested dicts, and large records in `Path(getScriptsPath()) / "json" / "<script>.json"` instead of Nighty's config store. See [Reload-safe scripts](reload-safety.md#json-writes-on-windows) for atomic Windows writes.

## Console logging

Nighty extends `print()` with a `type_` keyword argument to color-code console entries:

```python
print("[My Script] Loaded", type_="INFO")
print("[My Script] Saved state", type_="SUCCESS")
print("[My Script] Retrying request", type_="WARNING")
print("[My Script] Request failed", type_="ERROR")
```

Include a `[Script Name]` prefix on each log line. Keep tokens, cookies, and webhook URLs out of logs.

## Native UI and browser helpers

| Global | Purpose |
| --- | --- |
| `Tab` | Creates a custom tab inside Nighty's UI (`Tab(name=..., icon=..., gap=...)`). |
| `UI` | Namespace for native UI elements (`UI.Text`, `UI.Button`, `UI.Input`, `UI.Image`, `UI.Toggle`, `UI.Select`, `UI.Checkbox`, `UI.Table`). |
| `socketio` | Socket.IO server handle used by CUI scripts (`@socketio.on("connect")`) to restore browser state after a refresh. |
| `evaluate_js(code)` | Executes JavaScript inside Nighty's browser page for CUI custom elements and overlays. |

Read [Native UI scripting](ui-scripting.md) and [CUI and custom tabs](cui.md) for component properties and callback rules.

## Runtime boundaries

- Call `asyncio.get_running_loop()` inside async functions. Avoid `asyncio.get_event_loop()` on Python 3.14.
- Call `bot.loop.create_task(coro)` from UI or CUI thread callbacks that run outside the bot event loop.
- Avoid `time.sleep()` inside async handlers. Call `await asyncio.sleep(...)` instead.
- Check `getattr(bot, "_your_script_runtime", None)` to clean up tasks and listeners across script reloads.

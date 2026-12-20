# Events and listeners

Nighty scripts react to Discord gateway events through `bot`. Use `@bot.listen(...)` for short scripts, and use `bot.add_listener()` with `bot.remove_listener()` for scripts you reload during development.

## Python scripts vs Nighty's Custom Features tab

Nighty includes a built-in **Custom Features** tab with a visual pipeline (`Event -> Limits -> Filters -> Conditions -> Actions`) and a built-in **Safe mode** dry run. Read Nighty's [Custom Features Tab quickstart](https://docs.nighty.one/custom-features-tab/quickstart-guide) first.

Pick **Custom Features** when you need:
- Keyword auto-replies, filters, or channel rules without writing Python
- Built-in execution limits and notification logs in Nighty's Overview tab
- Simple slash command responders

Pick a **Python script** when you need:
- External HTTP APIs, webhooks, or file downloads (`aiohttp`)
- Custom JSON storage or multi-step state machines
- Native UI tabs (`Tab` / `UI`), CUI controls, or Discord Components V2

## Register a listener with `@bot.listen`

`@bot.listen` attaches a coroutine to a Discord event name without replacing other listeners:

```python
@bot.listen("on_message")
async def on_greeting(message):
    if message.author.id == bot.user.id:
        return
    if getattr(message.author, "bot", False):
        return
    if "ping" in message.content.lower():
        await message.channel.send("Pong.", silent=True)
```

Guard against your own messages (`message.author.id == bot.user.id`) so a listener does not trigger an infinite reply loop.

## Common Discord events

| Event name | Parameters | Common use |
| --- | --- | --- |
| `on_message` | `(message)` | Keyword triggers, auto-responders, channel monitors |
| `on_message_edit` | `(before, after)` | Edit logging and diff alerts |
| `on_message_delete` | `(message)` | Deleted message logging (cached messages only) |
| `on_reaction_add` | `(reaction, user)` | Reaction-driven actions |
| `on_member_join` | `(member)` | Server join tracking and analytics |
| `on_member_remove` | `(member)` | Server leave tracking |
| `on_member_update` | `(before, after)` | Nickname or role change alerts |

Discord cache state limits `on_message_delete`, `on_message_edit`, and member events. Nighty receives only events for channels and guilds visible to your account.

## Clean up listeners across reloads

Nighty keeps the Python process alive when you reload a script from the **Scripts** tab. A plain `@bot.listen` call can leave the previous handler attached, causing duplicate replies after each reload.

Track handlers on `bot` under a script-specific key and remove old handlers before registering new ones:

```python
RUNTIME_KEY = "_my_event_script_runtime"
previous = getattr(bot, RUNTIME_KEY, None)

if isinstance(previous, dict):
    previous["closed"] = True
    for event_name, handler in previous.get("listeners", []):
        try:
            bot.remove_listener(handler, event_name)
        except Exception:
            pass

runtime = {"closed": False, "listeners": []}
setattr(bot, RUNTIME_KEY, runtime)

async def handle_message(message):
    if runtime["closed"]:
        return
    if message.author.id == bot.user.id:
        return
    # Process the message here.

bot.add_listener(handle_message, "on_message")
runtime["listeners"].append(("on_message", handle_message))
```

Read [Reload-safe scripts](reload-safety.md) for full task, socket, and HTTP client cleanup.

## Filter early to avoid rate limits

A busy account receives hundreds of `on_message` events per minute. Run cheap checks before reading disk files or calling Discord endpoints:

1. Check `runtime["closed"]` and your script's enabled flag first.
2. Skip `bot.user.id` and other bots unless your script targets them.
3. Match guild ID, channel ID, or user ID sets in memory before loading JSON.
4. Keep Discord replies throttled with `asyncio.sleep()` when responding in active channels.

## Examples

- [`event_listener_example.py`](../example-scripts/event_listener_example.py): toggleable keyword listener using Nighty config
- [`event_logger_template.py`](../example-scripts/event_logger_template.py): log deleted messages to a target channel
- [`selective_event_example.py`](../example-scripts/selective_event_example.py): filter events by allowed servers and users stored in JSON
- [`reload_safe_worker.py`](../example-scripts/reload_safe_worker.py): reload-safe listener and background task cleanup

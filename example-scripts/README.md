# Example scripts

Browse all 36 NightyScript examples in this directory. Copy any `.py` file into Nighty's scripts folder (`getScriptsPath()`) and enable it in the **Scripts** tab.

Start a fresh script from [`templates/starter_script.py`](../templates/starter_script.py).

## v5 core examples

| Script | Purpose | Usage | Packages |
| --- | --- | --- | --- |
| [`ui_example.py`](ui_example.py) | Native layouts, forms, validation, tables, callbacks, and toasts | Open the Native UI Example tab | Built-in |
| [`slash_command_example.py`](slash_command_example.py) | Native slash commands, typed options, groups, and autocomplete | `/account id`, `/tools echo`, `/color` | Built-in |
| [`components_v2_example.py`](components_v2_example.py) | Native Components V2 counter with interactive buttons | `/counter` | Built-in |
| [`cui_custom_element_example.py`](cui_custom_element_example.py) | Custom CUI HTML range control with saved state | UI script | Built-in |
| [`reload_safe_worker.py`](reload_safe_worker.py) | Track and clean up a worker task and listener across reloads | `<p>workerstatus` | Built-in |

## Native UI and selectors

| Script | Purpose | Usage | Packages |
| --- | --- | --- | --- |
| [`friendSelect.py`](friendSelect.py) | Pick a friend from a dropdown menu on a custom tab | Custom tab | Built-in |
| [`serverSelect.py`](serverSelect.py) | Pick a server from a dropdown menu on a custom tab | Custom tab | Built-in |
| [`server_channel_selector.py`](server_channel_selector.py) | Select servers and channels inside a native UI tab | Custom tab | Built-in |
| [`logging_test.py`](logging_test.py) | Test Nighty console log types with UI buttons | Custom tab | Built-in |

## Events and automation

| Script | Purpose | Usage | Packages |
| --- | --- | --- | --- |
| [`event_listener_example.py`](event_listener_example.py) | Toggleable keyword listener backed by Nighty config | `<p>event on/off`, `<p>event status` | Built-in |
| [`selective_event_example.py`](selective_event_example.py) | Filter events by allowed servers and users stored in JSON | `<p>selective addserver/adduser/list` | Built-in |
| [`auto_responder_template.py`](auto_responder_template.py) | Minimal greeting auto-responder listener | No commands | Built-in |
| [`event_logger_template.py`](event_logger_template.py) | Log deleted messages to a target channel | No commands | Built-in |
| [`async_example.py`](async_example.py) | Non-blocking HTTP requests and `asyncio.sleep` | `<p>async <url>`, `<p>async sleep <seconds>` | `aiohttp` |

## Storage, config, and webhooks

| Script | Purpose | Usage | Packages |
| --- | --- | --- | --- |
| [`config_example.py`](config_example.py) | Read and write keys with `getConfigData` and `updateConfigData` | `<p>config get/set <key> [value]` | Built-in |
| [`json_storage_example.py`](json_storage_example.py) | Persist lists inside `getScriptsPath()/json/` | `<p>json add/remove/list` | Built-in |
| [`data_manager_template.py`](data_manager_template.py) | Store and manage short notes in JSON | `<p>addnote`, `<p>notes`, `<p>delnote` | Built-in |
| [`webhook_example.py`](webhook_example.py) | Save a webhook URL and send messages to it | `<p>webhook set/send/status` | `requests` |
| [`api_client_template.py`](api_client_template.py) | Fetch JSON from an external REST endpoint | `<p>catfact` | `aiohttp` |

## Commands, embeds, and server tools

| Script | Purpose | Usage | Packages |
| --- | --- | --- | --- |
| [`subcommand_example.py`](subcommand_example.py) | Route subcommands under one prefix command | `<p>todo <subcommand> [args]` | Built-in |
| [`embed_example.py`](embed_example.py) | Send legacy Nighty embeds via `forwardEmbedMethod` | `<p>embed <title> \| <content> [\| <image_url>]` | Built-in |
| [`cleaner.py`](cleaner.py) | Delete your messages sent in the past 3 minutes | `<p>clean` | Built-in |
| [`msg_fetch.py`](msg_fetch.py) | Fetch messages between two message IDs in a channel | `<p>between <start_id> <end_id>` | Built-in |
| [`block_user_script.py`](block_user_script.py) | Block a user by ID or mention | `<p>block <user>` | Built-in |
| [`mass_unban.py`](mass_unban.py) | Unban all banned users in a server with a delay | `<p>massunban` | Built-in |
| [`role_cloner.py`](role_cloner.py) | Clone a role and its icon to another server | `<p>clonerole <role_id> <target_server_id>` | Built-in |
| [`role_icon_grabber.py`](role_icon_grabber.py) | Fetch role icons and send them as images | `<p>roleicon <role_id>`, `<p>roleicons [server_id]` | `aiohttp` |
| [`emoji_script.py`](emoji_script.py) | Send a custom emoji by ID | `<p>emoji <id>` | Built-in |
| [`emoji_transfer.py`](emoji_transfer.py) | Copy emojis between servers with cooldowns and logging | `<p>transferemojis <source_id> <target_id>` | `aiohttp` |
| [`wave_sticker_script.py`](wave_sticker_script.py) | Send the wave sticker | `<p>wave` | Built-in |
| [`server_analytics.py`](server_analytics.py) | Track server member counts and growth trends | Custom tab / commands | Built-in |
| [`power_control.py`](power_control.py) | Reboot, shut down, or lock the host Windows machine | `<p>reboot`, `<p>shutdown`, `<p>lock` | Built-in |

## Voice, screenshots, and web scraping

| Script | Purpose | Usage | Packages |
| --- | --- | --- | --- |
| [`voice_message_downloader.py`](voice_message_downloader.py) | Download voice message audio by message link or ID | `<p>voicedl <message_id_or_link>` | Built-in |
| [`deepgram_voice_transcriber.py`](deepgram_voice_transcriber.py) | Transcribe Discord voice messages with Deepgram | `<p>transcribe <id_or_link>`, `<p>deepgramkey <key>` | `requests` |
| [`website_screenshot.py`](website_screenshot.py) | Capture a website screenshot and send it as an image | `<p>screenshot <url>` | `aiohttp` |
| [`webscrape/github_trending.py`](webscrape/github_trending.py) | Fetch top GitHub trending repositories | `<p>trending` | `requests`, `beautifulsoup4` |
| [`webscrape/puppeteer_screenshot.py`](webscrape/puppeteer_screenshot.py) | Capture screenshots via Node.js Puppeteer ([guide](webscrape/README.md)) | `<p>puppshot <url>` | Node.js, `puppeteer` |

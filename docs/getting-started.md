# Getting started with NightyScript

Install Nighty first using the official [First Launch guide](https://docs.nighty.one/getting-started/first-launch). Nighty runs on Windows 10, Windows 11, and Windows Server 2022, with its data directory at `%appdata%/Nighty Selfbot`.

## 1. Locate the scripts folder

Nighty loads `.py` files from its scripts directory. Retrieve the exact path from inside a script with `getScriptsPath()`, or open the folder from Nighty's **Scripts** tab.

Typical layout inside the scripts directory:

```text
scripts/
├── my_script.py
├── another_script.py
└── json/
    └── my_script.json
```

Store persistent script data inside the `json/` subfolder. Keep tokens, API keys, and webhook URLs out of `.py` source files.

## 2. Create your first script

Save a file named `hello_nighty.py` inside the scripts folder:

```python
@nightyScript(
    name="Hello Nighty",
    author="rico",
    description="Verify that custom scripts load in Nighty",
    usage="<p>hello or /hello"
)
def hello_nighty():
    @bot.command(name="hello", description="Send a prefix reply")
    async def hello_prefix(ctx):
        await ctx.message.delete()
        await ctx.send("Hello from NightyScript.", silent=True)

    @slashCommand(name="hello", description="Send a themed slash reply")
    async def hello_slash(interaction: discord_bot.Interaction):
        await slashReply(interaction, "Hello from NightyScript.", title="Hello")


hello_nighty()
```

Call the decorated function at the bottom of the file. Nighty registers the script once that call runs.

Do not import `nighty` or `discord`. Nighty injects its scripting objects into the script namespace at load time. Read [Runtime helpers](runtime-helpers.md) for the full list of injected objects.

## 3. Enable and reload the script

1. Open Nighty and switch to the **Scripts** tab.
2. Enable `hello_nighty.py` from the list.
3. Check the Nighty console for load messages or Python tracebacks.
4. Press `Ctrl + R` in Discord if a new `@slashCommand` does not appear right away.

Reloading a script in the **Scripts** tab replaces the Python definitions inside the same Nighty process. Read [Reload-safe scripts](reload-safety.md) before adding background tasks or event listeners.

## 4. Check syntax before loading

Validate syntax against Python 3.14 on Windows before reloading in Nighty:

```powershell
py -3.14 -m py_compile hello_nighty.py
```

`py_compile` catches syntax errors prior to load. It does not supply Nighty's injected globals.

## Next steps

- Start from the copy-paste [`templates/starter_script.py`](../templates/starter_script.py) boilerplate.
- Read [Native UI scripting](ui-scripting.md) to add a custom tab in Nighty.
- Read [Native slash commands](slash-commands.md) for typed options, groups, and autocomplete.
- Read [Events and listeners](events.md) to react to Discord events.
- Read [Troubleshooting](troubleshooting.md) when a script fails to load or register commands.

@nightyScript(
    name="Starter Script",
    author="rico",
    description="Reload-safe NightyScript boilerplate with a Tab, config store, and slash command",
    usage="/starterstatus or open the Starter Script tab"
)
def starter_script():
    """
    STARTER SCRIPT

    COMMANDS:
    /starterstatus - Show the current enabled state and message count

    NOTES:
    - Uses Nighty's injected globals on Python 3.14 (do not import nighty or discord)
    - Cleans up tasks and listeners when reloaded in Nighty's Scripts tab
    """
    import asyncio

    SCRIPT_PREFIX = "starter_script"
    ENABLED_KEY = f"{SCRIPT_PREFIX}_enabled"
    RUNTIME_KEY = f"_{SCRIPT_PREFIX}_runtime"

    # 1. Clean up tasks and listeners from a previous load
    previous = getattr(bot, RUNTIME_KEY, None)
    if isinstance(previous, dict):
        previous["closed"] = True
        for task in list(previous.get("tasks", set())):
            try:
                if task and not task.done():
                    task.cancel()
            except Exception:
                pass
        for event_name, handler in previous.get("listeners", []):
            try:
                bot.remove_listener(handler, event_name)
            except Exception:
                pass

    runtime = {
        "closed": False,
        "tasks": set(),
        "listeners": [],
        "messages_seen": 0
    }
    setattr(bot, RUNTIME_KEY, runtime)

    # 2. Initialize Nighty config with a script-prefixed key
    if getConfigData().get(ENABLED_KEY) is None:
        updateConfigData(ENABLED_KEY, True)

    def is_enabled():
        return bool(getConfigData().get(ENABLED_KEY, True))

    def create_tracked_task(coroutine):
        try:
            task = bot.loop.create_task(coroutine)
        except Exception as error:
            try:
                coroutine.close()
            except Exception:
                pass
            print(f"[Starter Script] Task error: {error}", type_="ERROR")
            return None
        runtime["tasks"].add(task)
        task.add_done_callback(runtime["tasks"].discard)
        return task

    # 3. Reload-safe event listener
    async def on_message_handler(message):
        if runtime["closed"] or not is_enabled():
            return
        if message.author.id == bot.user.id:
            return
        runtime["messages_seen"] += 1

    bot.add_listener(on_message_handler, "on_message")
    runtime["listeners"].append(("on_message", on_message_handler))

    # 4. Native slash command
    @slashCommand(
        name="starterstatus",
        description="Show Starter Script status"
    )
    async def starter_status(interaction: discord_bot.Interaction):
        state = "Enabled" if is_enabled() else "Disabled"
        await slashReply(
            interaction,
            f"**State:** {state}\n**Messages seen:** {runtime['messages_seen']}",
            title="Starter Script"
        )

    # 5. Native UI tab
    tab = Tab(name="Starter Script", icon="preferences", gap=4)
    container = tab.create_container(type="rows", width="full", height="auto", gap=4)
    card = container.create_card(width="full", height="auto", gap=3)

    card.create_ui_element(UI.Text, content="Starter Script", size="lg", weight="bold")
    status_text = card.create_ui_element(
        UI.Text,
        content=f"Messages seen: {runtime['messages_seen']}",
        size="sm"
    )
    enabled_toggle = card.create_ui_element(
        UI.Toggle,
        label="Enable listener",
        checked=is_enabled()
    )
    refresh_button = card.create_ui_element(
        UI.Button,
        label="Refresh count",
        color="primary"
    )

    def on_toggle(checked):
        updateConfigData(ENABLED_KEY, bool(checked))
        label = "Enabled" if checked else "Disabled"
        tab.toast("Starter Script", f"Listener {label.lower()}.", "INFO")

    def on_refresh():
        status_text.content = f"Messages seen: {runtime['messages_seen']}"
        tab.toast("Starter Script", "Updated message count.", "SUCCESS")

    enabled_toggle.onChange = on_toggle
    refresh_button.onClick = on_refresh
    tab.render()

    print("[Starter Script] Loaded.", type_="SUCCESS")


starter_script()

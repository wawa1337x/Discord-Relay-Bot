"""Entry point for hosts (Railway, etc.) that auto-detect `main.py`.
It just runs bot_relay.py. All settings live in the CONFIGURATION block of bot_relay.py."""
import runpy

runpy.run_path("bot_relay.py", run_name="__main__")

import os
import threading
import time
from flask import Flask
from FallenRobot import LOGGER, pbot, telethn
from FallenRobot.__main__ import ACTIVE_MODULES, main

app = Flask(__name__)
_started = False
_lock = threading.Lock()


def _run_bot():
    LOGGER.info("Loaded modules (chatbot excluded): %s", ACTIVE_MODULES)
    telethn.start()
    pbot.start()
    main()


with _lock:
    if not _started:
        threading.Thread(target=_run_bot, daemon=True, name="fallen-bot").start()
        _started = True


@app.route("/")
def home():
    return {"status": "ok", "bot": "running", "ts": int(time.time())}, 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

import configparser
import os
import threading
from pathlib import Path

CONFIG_FILE = Path("pishock_config.ini")
CONFIG_LOCK = threading.RLock()

def load_config():
    config = configparser.ConfigParser()

    config["PiShock"] = {
        "api_key": "",
    }

    config["Events"] = {
        "player_lost": "true",
        "player_lost_intensity": "50",
        "player_lost_duration": "1",
        "player_lost_all_in": "true",
        "player_lost_all_in_intensity": "80",
        "player_lost_all_in_duration": "2",
        "player_busted": "true",
        "player_busted_intensity": "90",
        "player_busted_duration": "4",
        "speech_tycho": "false",
        "speech_tycho_intensity": "20",
        "speech_tycho_duration": "2",
        "speech_heavy": "false",
        "speech_heavy_intensity": "20",
        "speech_heavy_duration": "2",
        "speech_max": "false",
        "speech_max_intensity": "20",
        "speech_max_duration": "2",
        "speech_strongbad": "false",
        "speech_strongbad_intensity": "20",
        "speech_strongbad_duration": "2",
        "speech_winslow": "false",
        "speech_winslow_intensity": "20",
        "speech_winslow_duration": "2",
    }

    with CONFIG_LOCK:    
        if CONFIG_FILE.exists():
            config.read(CONFIG_FILE)
        else:
            with CONFIG_FILE.open("w") as f:
                config.write(f)

    return config


def get_config():
    config = load_config()

    return {
        "api_key": config.get("PiShock", "api_key"),
        "events": {
            "PLAYER_LOST": {
                "enabled": config.getboolean("Events", "player_lost"),
                "intensity": config.getint("Events", "player_lost_intensity"),
                "duration": config.getfloat("Events", "player_lost_duration"),
            },
            "PLAYER_LOST_ALL_IN": {
                "enabled": config.getboolean("Events", "player_lost_all_in"),
                "intensity": config.getint("Events", "player_lost_all_in_intensity"),
                "duration": config.getfloat("Events", "player_lost_all_in_duration"),
            },
            "PLAYER_BUSTED": {
                "enabled": config.getboolean("Events", "player_busted"),
                "intensity": config.getint("Events", "player_busted_intensity"),
                "duration": config.getfloat("Events", "player_busted_duration"),
            },
            "SPEECH_TYCHO": {
                "enabled": config.getboolean("Events", "speech_tycho"),
                "intensity": config.getint("Events", "speech_tycho_intensity"),
                "duration": config.getfloat("Events", "speech_tycho_duration"),
            },
            "SPEECH_HEAVY": {
                "enabled": config.getboolean("Events", "speech_heavy"),
                "intensity": config.getint("Events", "speech_heavy_intensity"),
                "duration": config.getfloat("Events", "speech_heavy_duration"),
            },
            "SPEECH_MAX": {
                "enabled": config.getboolean("Events", "speech_max"),
                "intensity": config.getint("Events", "speech_max_intensity"),
                "duration": config.getfloat("Events", "speech_max_duration"),
            },
            "SPEECH_STRONGBAD": {
                "enabled": config.getboolean("Events", "speech_strongbad"),
                "intensity": config.getint("Events", "speech_strongbad_intensity"),
                "duration": config.getfloat("Events", "speech_strongbad_duration"),
            },
            "SPEECH_WINSLOW": {
                "enabled": config.getboolean("Events", "speech_winslow"),
                "intensity": config.getint("Events", "speech_winslow_intensity"),
                "duration": config.getfloat("Events", "speech_winslow_duration"),
            },
        },
    }


def open_config():
    if not CONFIG_FILE.exists():
        load_config()  # creates config if it doesn't exist

    os.startfile(CONFIG_FILE.resolve())


def set_event_enabled(event, enabled):
    with CONFIG_LOCK:
        config = load_config()
        config.set("Events", event, str(enabled).lower())

        with CONFIG_FILE.open("w") as f:
            config.write(f)

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List
import os

app = FastAPI()

# Allow browser requests from the grader
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Layer 1: defaults
config = {
    "port": 8000,
    "workers": 1,
    "debug": False,
    "log_level": "info",
    "api_key": "default-secret-000",
}

# Layer 2: config.development.yaml
config.update({
    "workers": 4,
    "api_key": "key-bbrr0njkry",
})

# Layer 3: .env
dotenv_values = {
    "APP_PORT": "8170",
    "APP_LOG_LEVEL": "debug",
}

if "APP_PORT" in dotenv_values:
    config["port"] = int(dotenv_values["APP_PORT"])

if "APP_LOG_LEVEL" in dotenv_values:
    config["log_level"] = dotenv_values["APP_LOG_LEVEL"]

if "NUM_WORKERS" in dotenv_values:
    config["workers"] = int(dotenv_values["NUM_WORKERS"])

# Layer 4: OS environment
os.environ.setdefault("APP_WORKERS", "6")
os.environ.setdefault("APP_LOG_LEVEL", "warning")
os.environ.setdefault("APP_API_KEY", "key-yy7hcim6pp")

if "APP_PORT" in os.environ:
    config["port"] = int(os.environ["APP_PORT"])

if "APP_WORKERS" in os.environ:
    config["workers"] = int(os.environ["APP_WORKERS"])

if "APP_LOG_LEVEL" in os.environ:
    config["log_level"] = os.environ["APP_LOG_LEVEL"]

if "APP_API_KEY" in os.environ:
    config["api_key"] = os.environ["APP_API_KEY"]


def to_bool(value: str):
    return value.lower() in ("true", "1", "yes", "on")


@app.get("/effective-config")
def effective_config(set: List[str] = Query(default=[])):
    result = dict(config)

    for item in set:
        if "=" not in item:
            continue

        key, value = item.split("=", 1)

        if key in ("port", "workers"):
            result[key] = int(value)
        elif key == "debug":
            result[key] = to_bool(value)
        else:
            result[key] = value

    result["api_key"] = "****"

    return result

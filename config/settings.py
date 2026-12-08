import os
from dotenv import load_dotenv

load_dotenv()

D365_USERNAME = os.getenv("D365_USERNAME")
D365_PASSWORD = os.getenv("D365_PASSWORD")
D365_URL = os.getenv("D365_URL")

APP_ID = "77135abc-a4df-f111-84e8-6045bd03f190"

if not D365_USERNAME:
    raise ValueError("D365_USERNAME is missing from .env")

if not D365_PASSWORD:
    raise ValueError("D365_PASSWORD is missing from .env")

if not D365_URL:
    raise ValueError("D365_URL is missing from .env")
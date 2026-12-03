import os

BASE_URL = os.getenv("BASE_URL", "https://practicesoftwaretesting.com")
HEADLESS = os.getenv("HEADLESS", "0") == "1"
CI = os.getenv("CI", "").lower() in ("1", "true")
TIMEOUT = int(os.getenv("TIMEOUT", "15"))

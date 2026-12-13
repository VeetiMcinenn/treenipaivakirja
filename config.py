import os
import secrets

secret_key = os.environ.get("TREENI_SECRET_KEY") or secrets.token_hex(32)

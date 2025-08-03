from dotenv import load_dotenv
from pathlib import Path
import os

# Load .env from the project root if not already loaded
project_root = Path(__file__).resolve().parent.parent.parent
env_path = project_root / ".env"
load_dotenv(dotenv_path=env_path, override=False)

# Expose API_KEY for import
API_KEY = os.getenv("GOOGLE_API_KEY")

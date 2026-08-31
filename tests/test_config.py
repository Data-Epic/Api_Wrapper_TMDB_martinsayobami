# Import the ConfigManager class from your config.py file
from tmdb.config import ConfigManager

# 1. Initialize the manager
config = ConfigManager()

print("--- TESTING YOUR CONFIG MANAGER ---")

# 2. Check the base URL
print(f"Base URL: {config.base_url}")

# 3. Check the language
print(f"Language: {config.language}")

# 4. Check the max pages value and its data type
print(f"Max Pages: {config.max_pages}")
print(f"Max Pages Data Type: {type(config.max_pages)}")

# 5. Check the secret API key from the environment
print(f"Secret API Key: {config.api_key}")

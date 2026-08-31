import configparser
import os  # This tool lets Python talk to your computer's operating system


class ConfigManager:

    def __init__(self):
        # 1. Create a setup reader
        self.reader = configparser.ConfigParser()

        # 2. Tell it to read your text file
        self.reader.read("pipeline.cfg")

    @property
    def base_url(self):
        # Grabs the text next to base_url
        return self.reader.get("tmdb", "base_url")

    @property
    def language(self):
        # Grabs the text next to language
        return self.reader.get("tmdb", "language")

    @property
    def max_pages(self):
        # .getint() automatically converts the text "3" into the math number 3
        return self.reader.getint("tmdb", "max_pages")

    @property
    def api_key(self):
        # Looks inside your computer's environment for the secret key
        return os.getenv("TMDB_API_KEY")

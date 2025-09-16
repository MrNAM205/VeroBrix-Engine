import os
import json
from modules.logger import system_logger

class CorpusManager:
    def __init__(self, corpus_dir='corpus'):
        # Ensure the path is relative to the application's root, not nested
        self.corpus_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', corpus_dir))
        self.knowledge = {}
        self.load_corpus()

    def load_corpus(self):
        system_logger.info("Loading legal corpus...")
        try:
            for filename in os.listdir(self.corpus_dir):
                path = os.path.join(self.corpus_dir, filename)
                if filename.endswith(".json"):
                    with open(path, 'r') as f:
                        self.knowledge[filename] = json.load(f)
                elif filename.endswith(".txt") or filename.endswith(".md"):
                    with open(path, 'r') as f:
                        self.knowledge[filename] = f.read()
            system_logger.info(f"Corpus loaded. Knowledge sources: {list(self.knowledge.keys())}")
        except Exception as e:
            system_logger.error(f"Failed to load corpus: {e}")

    def get_definition(self, term):
        # Simple search in the dictionary file
        dictionary = self.knowledge.get('black_law_dictionary.json', {})
        return dictionary.get(term.lower())

    def get_corpus_text(self, corpus_name):
        return self.knowledge.get(corpus_name, "")

# Singleton instance
corpus_manager = CorpusManager(corpus_dir='corpus')
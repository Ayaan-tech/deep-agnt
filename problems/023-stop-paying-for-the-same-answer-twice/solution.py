from typing import OrderedDict
class CachedLLM:
    """Wraps a model and serves repeated prompts from memory."""

    def __init__(self, llm, max_entries=128):
        self.llm = llm
        self.max_entries = max_entries
        self.hits = 0
        self._cache = OrderedDict()
    def _key(self,prompt):
        return " ".join(prompt.split()).lower()

    def ask(self, prompt):
        key = self._key(prompt)
        if key in self._cache:
            self.hits += 1
            self._cache.move_to_end(key)
            return self._cache[key]
        answer = self.llm.ask(prompt)
        if self.max_entries > 0:
            self._cache[key] = answer
            while len(self._cache) > self.max_entries:
                self._cache.popitem(last=False)
        return answer

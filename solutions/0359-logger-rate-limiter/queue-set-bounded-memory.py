# Memory bounded by the messages printed in the last 10 seconds.
from collections import deque

class Logger:
    def __init__(self):
        self.window = deque()      # (timestamp, message) printed in the last 10 s, oldest first
        self.recent = set()        # messages currently in window

    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
        # drop everything printed 10 or more seconds ago
        while self.window and timestamp - self.window[0][0] >= 10:
            old = self.window.popleft()
            self.recent.remove(old[1])
        if message in self.recent:
            return False
        self.window.append((timestamp, message))
        self.recent.add(message)
        return True


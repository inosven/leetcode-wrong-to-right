class Logger:

    def __init__(self):
        self.latesttime = defaultdict(int)

    def shouldPrintMessage(timestamp: int, message: str) -> bool：
        if message not in self.cache:
            self.latesttime[message] = timestamp
            return True
        else:
            latesttime = self.latesttime[message]
            if timestamp - latesttime < 10:
                return False
            else:
                self.latesttime[message] = timestamp
                return True

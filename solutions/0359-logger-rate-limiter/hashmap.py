class Logger:
    def __init__(self):
        self.last_printed = {}     # message -> time it was last printed (accepted)

    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
        if message in self.last_printed and timestamp - self.last_printed[message] < 10:
            return False
        self.last_printed[message] = timestamp
        return True

# LC 359 Logger Rate Limiter — 2026-12-26 (B, 10min; limit 10min; Quan self-graded A)
# v1 verbatim below. First run: NameError: name 'messages' is not defined
# (messages without self. in __init__ and in all four uses).
# v2 = v1 with self. added in the five places; correct.

class Logger:
    def __init__(self):
        messages = {} #message:timestep



    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
        if message not in messages:
            messages[message] = timestamp
            return True
        if timestamp - messages[message] < 10:
            return False
        
        else:
            messages[message] = timestamp
            return True

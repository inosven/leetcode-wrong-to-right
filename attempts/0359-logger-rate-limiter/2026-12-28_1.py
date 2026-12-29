class Logger:

    def __init__(self):
        self.log = {} #message:timestamp
    
    def shouldPrintMessage(self,timestamp, message):
        if message not in self.log:
            self.log[message] = timestamp
        time = self.log[message]
        diff = timestamp - time
        if diff < 10:
            return False
        else:
            self.log[message] = timestamp
            return True

import time
import threading

class ReportScheduler:
    def schedule(self, interval, callback, *args):
        def run():
            while True:
                time.sleep(interval)
                callback(*args)

        thread = threading.Thread(target=run, daemon=True)
        thread.start()
        return "Scheduler started"
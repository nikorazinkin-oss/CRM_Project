from threading import Thread
from datetime import datetime

def send_notification(message):
    with open("app.log", "a", encoding="utf-8") as file:
        file.write(
            f"{datetime.now()} | УВЕДОМЛЕНИЕ: {message}\n"
        )

def notify_in_background(message):
    thread = Thread(
        target=send_notification,
        args=(message,),
        daemon=True
    )
    thread.start()
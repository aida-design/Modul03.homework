from abc import ABC, abstractmethod


class Notifier(ABC):
    @abstractmethod
    def send(self, message):
        pass


class EmailSender(Notifier):
    def send(self, message):
        print("Email sent:", message)


class SmsSender(Notifier):
    def send(self, message):
        print("SMS sent:", message)


class NotificationServiceDIP:
    def __init__(self, notifier):
        self.notifier = notifier

    def send_notification(self, message):
        self.notifier.send(message)



notifier = SmsSender()
service = NotificationServiceDIP(notifier)
service.send_notification("Hello DIP")
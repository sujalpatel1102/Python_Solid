from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send_notification(self, recipient, message):
        pass


class EmailNotification(Notification):
    def send_notification(self, recipient, message):
        print(f"Sending email to {recipient}: {message}")

class SMSNotification(Notification):
    def send_notification(self, recipient, message):
        print(f"Sending SMS to {recipient}: {message}")

class WhatsappNotification(Notification):
    def send_notification(self, recipient, message):
        print(f"Sending WhatsApp message to {recipient}: {message}")

class TelegramNotification(Notification):
    def send_notification(self, recipient, message):
        print(f"Sending Telegram message to {recipient}: {message}")

class StackNotification(Notification):
    def send_notification(self, recipient, message):
        print(f"Sending Stack message to {recipient}: {message}")   

class PushNotification(Notification):
    def send_notification(self, recipient, message):
        print(f"Sending Push notification to {recipient}: {message}")        



class NotificationHistory:
    def __init__(self):
        self.history = []

    def add_notification(self, notification_type, recipient, message):
        self.history.append((notification_type, recipient, message))

    def get_history(self):
        return self.history

class NotificationService:
    def __init__(self):
        self.history = NotificationHistory()

    def send(self, notification: Notification, recipient, message):
        notification.send_notification(recipient, message)
        self.history.add_notification(type(notification).__name__, recipient, message)

    def get_notification_history(self):
        return self.history.get_history()


email = EmailNotification()
sms = SMSNotification()
whatsapp = WhatsappNotification()
telegram = TelegramNotification()
stack = StackNotification()
push = PushNotification()

service = NotificationService()

service.send(email, "abc@gmail.com" , "Hello via Email!")
service.send(sms, "+1234567890", "Hello via SMS!")
service.send(whatsapp, "+1234567890", "Hello via WhatsApp!")
service.send(telegram, "@username", "Hello via Telegram!")
service.send(stack, "stack_user", "Hello via Stack!")
service.send(push, "push_user", "Hello via Push Notification!")

history = service.get_notification_history()
print("\nNotification History:")
for notification_type, recipient, message in history:
    print(f"{notification_type} sent to {recipient}: {message}")






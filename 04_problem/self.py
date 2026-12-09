from abc import ABC, abstractmethod


class Notification(ABC):
  @abstractmethod
  def sendNotification(self,recipeient, message):
    pass

class EmailNotification(Notification):
  def sendNotification(self, recipient, message):
    print(f"email notification sent, {recipient}, {message}")

class SmsNotification(Notification):
  def sendNotification(self, recipient, message):
    print(f"sms notification sent, {recipient}, {message}")

class NotificationHistory:
  def __init__(self):
    self.history = []

  def record_history(self,notification,recipient,message):
    self.history.append((type(notification).__name__, recipient,message))

  def get_history(self):
    return self.history

class NotificationService:
  def __init__(self):
    self.history = NotificationHistory()
  
  def send(self, notification, recipient, message):
    notification.sendNotification(recipient,message)
    self.history.record_history(notification,recipient,message)

  def get_history(self):
    return self.history.get_history()

  

email = EmailNotification()
sms = SmsNotification()
service = NotificationService()

service.send(email, "sujal@gmail.com", "hello world")
print(service.get_history())



  
  
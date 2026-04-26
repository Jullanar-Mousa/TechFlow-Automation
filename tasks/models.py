from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver

from .utils import send_telegram_message

class Task(models.Model):
    PRIORITY_CHOICES = [
        ('L', 'Low'),
        ('M', 'Medium'),
        ('H', 'High'),
    ]
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    priority = models.CharField(max_length=1, choices=PRIORITY_CHOICES, default='M')
    created_at = models.DateTimeField(auto_now_add=True)
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title



# أضيفي dispatch_uid لمنع التكرار
@receiver(post_save, sender=Task, dispatch_uid="unique_post_save_flag")
def notify_on_new_task(sender, instance, created, **kwargs):
    if created:
        msg = f"تمت إضافة مهمة جديدة:\n{instance.title}"
        send_telegram_message(msg, priority=instance.priority)
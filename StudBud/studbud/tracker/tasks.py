from celery import shared_task
from celery import shared_task
from django.utils import timezone
from .models import Habit, HabitLog, Notification
from datetime import timedelta
from celery import shared_task
from django.utils import timezone
from .models import Notification


@shared_task
def clear_old_notifications():
    # Визначаємо час: зараз мінус 24 години
    cutoff_date = timezone.now() - timedelta(hours=24)

    # Видаляємо всі сповіщення, створені раніше цього часу
    old_notifications = Notification.objects.filter(created_at__lt=cutoff_date)
    count = old_notifications.count()
    old_notifications.delete()

    return f"Видалено {count} старих сповіщень."

@shared_task
def send_reminder():
    today = timezone.now().date()
    habits = Habit.objects.filter(is_active=True)

    for habit in habits:
        completed = HabitLog.objects.filter(habit=habit, date=today, is_completed=True).exists()

        if not completed:
            # Створюємо реальне сповіщення в базі
            Notification.objects.create(
                user=habit.user,
                message=f"Hi there! Don't forget about: {habit.title} ✨"
            )
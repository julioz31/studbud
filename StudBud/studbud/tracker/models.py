from django.db import models
from django.contrib.auth.models import User

class Habit(models.Model):
    # Список іконок (назви з Bootstrap Icons)
    ICON_CHOICES = [
        ('bi-check-circle', 'Standard'),
        ('bi-book', 'Reading'),
        ('bi-water', 'Water'),
        ('bi-bicycle', 'Sports'),
        ('bi-mortarboard', 'Study'),
        ('bi-moon-stars', 'Sleep'),
        ('bi-cup-hot', 'Coffe/Tee'),
        ('bi-heart', 'Здоровʼя'),
        ('bi-camera', 'Hobby'),
        ('bi-code-slash', 'Programming'),
        ('bi-translate', 'Language'),
        ('bi-briefcase', 'Work'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200, verbose_name="Habit name")
    icon = models.CharField(max_length=50, choices=ICON_CHOICES, default='bi-check-circle')
    color = models.CharField(max_length=7, default='#723AEC')  # HEX-код кольору
    goal_days = models.IntegerField(default=21)
    is_active = models.BooleanField(default=True)
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.user.username})"

class HabitLog(models.Model):
    habit = models.ForeignKey(Habit, on_delete=models.CASCADE, related_name='logs')
    date = models.DateField(auto_now_add=True)
    is_completed = models.BooleanField(default=False)

    class Meta:
        unique_together = ('habit', 'date') # Щоб не можна було відмітити одну звичку двічі за день

class UserAchievement(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField()
    date_earned = models.DateTimeField(auto_now_add=True)
    # Сюди можна буде в майбутньому додати ImageField для твоїх бейджів

class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.CharField(max_length=255)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
from django.db import models
from django.contrib.auth.models import User

class PomodoroCategory(models.Model):
    # Палітра кольорів (HEX-коди)
    COLOR_CHOICES = [
        # Веселка (Rainbow)
        ('#FF0000', 'Red'), ('#FF7F00', 'Orange'), ('#FFFF00', 'Yellow'),
        ('#00FF00', 'Green'), ('#0000FF', 'Blue'), ('#4B0082', 'Indigo'), ('#9400D3', 'Violet'),
        # Пастельні (Pastel)
        ('#FFB7B2', 'Pastel Red'), ('#FFDAC1', 'Pastel Orange'), ('#E2F0CB', 'Pastel Green'),
        ('#B5EAD7', 'Pastel Mint'), ('#C7CEEA', 'Pastel Blue'), ('#F3D1F4', 'Pastel Pink'),
        # Темні (Dark)
        ('#2C3E50', 'Midnight Blue'), ('#1A1A1D', 'Dark Charcoal'), ('#4E4E50', 'Stone Grey'),
        ('#6F2232', 'Deep Crimson'), ('#950740', 'Dark Magenta'), ('#190061', 'Deep Purple'), ('#004D40', 'Deep Teal'),
    ]

    # Список твоїх фонів (назви файлів у папці static/images/backgrounds/)
    BACKGROUND_CHOICES = [
        ('default.jpg', 'Standard'),
        ('mountain_view.jpg', 'Mountain view'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100, verbose_name="Category name")
    color = models.CharField(max_length=7, choices=COLOR_CHOICES, default='#4ECDC4')
    background_image = models.CharField(
        max_length=100,
        choices=BACKGROUND_CHOICES,
        default='default.jpg'
    )

    def __str__(self):
        return self.name

class PomodoroSession(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey(PomodoroCategory, on_delete=models.CASCADE)
    duration_minutes = models.IntegerField(default=25)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.category.name} ({self.duration_minutes} min)"
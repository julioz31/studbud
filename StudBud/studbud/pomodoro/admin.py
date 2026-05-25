from django.contrib import admin
from .models import PomodoroCategory, PomodoroSession

admin.site.register(PomodoroCategory)
admin.site.register(PomodoroSession)

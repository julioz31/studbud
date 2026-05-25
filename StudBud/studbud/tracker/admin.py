from django.contrib import admin
from .models import Habit, HabitLog, UserAchievement

admin.site.register(Habit)
admin.site.register(HabitLog)
admin.site.register(UserAchievement)
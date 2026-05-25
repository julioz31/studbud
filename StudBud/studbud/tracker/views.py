from django.db.models import Count, Q
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Habit, HabitLog, Notification
from datetime import date
from django.http import HttpResponse
from .tasks import send_reminder
from django.db.models.functions import TruncDate
from datetime import timedelta
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt


def get_notifications(request):
    if not request.user.is_authenticated:
        return JsonResponse({"notifications": []})

    notifications = Notification.objects.filter(user=request.user)
    data = []

    for n in notifications:
        data.append({
            "id": n.id,
            "message": n.message
        })

    # Видаляємо всі сповіщення, які ми щойно відправили в JS
    notifications.delete()

    return JsonResponse({"notifications": data})

def test_rabbit(request):

    send_reminder.delay("Drink water")

    return HttpResponse("Reminder task sent to RabbitMQ!")

@csrf_exempt
def mark_notification_read(request, notification_id):
    if request.method == 'POST':
        # Використовуємо .filter().delete(), щоб не вилітало помилки,
        # якщо запис уже видалений основною функцією
        Notification.objects.filter(id=notification_id, user=request.user).delete()
        return JsonResponse({"status": "deleted"})

@login_required
def habit_list(request):
    # Отримуємо звички та рахуємо кількість виконаних днів для кожної
    habits = Habit.objects.filter(user=request.user).annotate(
        completed_count=Count('logs', filter=Q(logs__is_completed=True))
    )

    today = date.today()
    completed_today = HabitLog.objects.filter(
        habit__in=habits,
        date=today,
        is_completed=True
    ).values_list('habit_id', flat=True)

    if request.method == 'POST':
        title = request.POST.get('name')
        icon = request.POST.get('icon')
        color = request.POST.get('color')
        goal = request.POST.get('goal_days', 21)  # Отримуємо ціль з форми
        if title:
            Habit.objects.create(
                user=request.user,
                title=title,
                icon=icon,
                color=color,
                goal_days=goal
            )
            return redirect('habit_list')

    # Додаємо динамічний розрахунок % для кожної звички
    for habit in habits:
        if habit.goal_days > 0:
            habit.progress_percent = min(int((habit.completed_count / habit.goal_days) * 100), 100)
        else:
            habit.progress_percent = 0

    return render(request, 'tracker/habit_list.html', {
        'habits': habits,
        'completed_today': completed_today
    })

@login_required
def delete_habit(request, habit_id):
    habit = Habit.objects.get(id=habit_id, user=request.user)
    habit.delete()
    return redirect('habit_list')

@login_required
def toggle_habit(request, habit_id):
    habit = Habit.objects.get(id=habit_id, user=request.user)
    log, created = HabitLog.objects.get_or_create(habit=habit, date=date.today())

    # Виправляємо 'completed' на 'is_completed'
    log.is_completed = not log.is_completed  # ТУТ ЗМІНА
    log.save()
    return redirect('habit_list')


@login_required
def statistics_view(request):
    # Отримуємо дані за останні 7 днів
    last_week = date.today() - timedelta(days=7)

    # Рахуємо кількість виконаних звичок по днях
    stats_data = HabitLog.objects.filter(
        habit__user=request.user,
        date__gte=last_week,
        is_completed=True
    ).annotate(day=TruncDate('date')) \
        .values('day') \
        .annotate(count=Count('id')) \
        .order_by('day')

    # Форматуємо дані для графіка
    labels = [d['day'].strftime('%d.%m') for d in stats_data]
    values = [d['count'] for d in stats_data]

    # Загальна інформація
    total_habits = Habit.objects.filter(user=request.user).count()
    completed_today = HabitLog.objects.filter(habit__user=request.user, date=date.today(), is_completed=True).count()

    return render(request, 'tracker/statistics.html', {
        'labels': labels,
        'values': values,
        'total_habits': total_habits,
        'completed_today': completed_today,
    })
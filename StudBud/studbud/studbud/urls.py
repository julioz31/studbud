"""
URL configuration for studbud project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from xml.etree.ElementInclude import include

from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from accounts.views import signup_view
from tracker.views import habit_list, toggle_habit, delete_habit, statistics_view, get_notifications, mark_notification_read


urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('accounts/signup/', signup_view, name='signup'), # додай цей рядок
    path('', TemplateView.as_view(template_name='pomodoro/timer.html'), name='home'),
    path('habits/', habit_list, name='habit_list'),
    path('habits/toggle/<int:habit_id>/', toggle_habit, name='toggle_habit'),
    path('habits/delete/<int:habit_id>/', delete_habit, name='delete_habit'),
    path('statistics/', statistics_view, name='statistics'),
    path('api/notifications/', get_notifications, name='get_notifications'),
    path('api/notifications/read/<int:notification_id>/', mark_notification_read, name='mark_read'),
    path('i18n/', include('django.conf.urls.i18n')),
    #path('', include('tracker.urls')),
]

from django.contrib import admin
from django.urls import path
from core.views import home, announcements_list, announcement_detail

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('announcements/', announcements_list, name='announcements_list'),
    path('announcements/<int:id>/', announcement_detail, name='announcement_detail'),
]
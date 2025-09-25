from django.shortcuts import render, get_object_or_404
from .models import Announcement

def home(request):
    return render(request, 'home.html')

def announcements_list(request):
    announcements = Announcement.objects.all()
    return render(request, 'announcements_list.html', {'announcements': announcements})

def announcement_detail(request, id):
    announcement = get_object_or_404(Announcement, pk=id)
    return render(request, 'announcement_detail.html', {'announcement': announcement})
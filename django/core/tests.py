from django.test import TestCase
from django.urls import reverse
from .models import Announcement

class AnnouncementDetailViewTest(TestCase):
    def setUp(self):
        self.announcement = Announcement.objects.create(
            title ="Test Announcement",
            content ="This is a test announcement with enough content to test the JS toggle."
        )

    def test_detail_view_exists(self):
        url = reverse('announcement_detail', args=[self.announcement.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.announcement.title)
        self.assertContains(response, 'Read more')
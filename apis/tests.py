from django.contrib.messages import get_messages
from django.test import TestCase
from django.urls import reverse

from .models import youtube


class DisplayViewTests(TestCase):
    def create_item(self, title):
        return youtube.objects.create(
            title=title,
            audio='',
            video='',
            image='',
        )

    def test_display_adds_success_message(self):
        item = self.create_item('Test media')

        response = self.client.get(reverse('display', args=[item.pk]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '/static/css/body.css')
        self.assertEqual(
            [str(message) for message in get_messages(response.wsgi_request)],
            ['Media item loaded successfully.'],
        )

    def test_display_missing_item_adds_error_message_and_returns_404(self):
        response = self.client.get(reverse('display', args=[999]))

        self.assertEqual(response.status_code, 404)
        self.assertContains(response, '/static/css/body.css', status_code=404)
        self.assertEqual(
            [str(message) for message in get_messages(response.wsgi_request)],
            ['The requested media item was not found.'],
        )

    def test_displaymulti_adds_success_message_when_items_exist(self):
        self.create_item('Test media')

        response = self.client.get(reverse('displaymulti'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '/static/css/body.css')
        self.assertEqual(
            [str(message) for message in get_messages(response.wsgi_request)],
            ['Media items loaded successfully.'],
        )

    def test_displaymulti_adds_error_message_when_empty(self):
        response = self.client.get(reverse('displaymulti'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '/static/css/body.css')
        self.assertEqual(
            [str(message) for message in get_messages(response.wsgi_request)],
            ['No media items were found.'],
        )

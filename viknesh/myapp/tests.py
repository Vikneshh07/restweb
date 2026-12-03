from django.test import TestCase

from .models import ContactMessage


class RestaurantPagesTests(TestCase):
    def test_pages_render_and_navigation_uses_routes(self):
        for path in ('/', '/menu/', '/contact/', '/team/'):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)

        self.assertContains(self.client.get('/'), 'href="/menu/"')
        self.assertContains(self.client.get('/menu/'), 'href="/contact/"')

    def test_contact_form_saves_message_and_redirects(self):
        response = self.client.post(
            '/contact/',
            {
                'name': 'Alex Example',
                'email': 'alex@example.com',
                'message': 'Please let me know your opening hours.',
            },
        )

        self.assertRedirects(response, '/contact/')
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertContains(self.client.get('/contact/'), 'Thanks for your message')

    def test_contact_form_rejects_invalid_email(self):
        response = self.client.post(
            '/contact/',
            {'name': 'Alex Example', 'email': 'not-an-email', 'message': 'Hello'},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 0)
        self.assertContains(response, 'Enter a valid email address')

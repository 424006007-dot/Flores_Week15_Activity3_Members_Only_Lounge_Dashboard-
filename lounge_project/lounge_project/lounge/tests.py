from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class LoungeAuthTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='member1', password='Lounge#2026Pass')

    def test_dashboard_redirects_when_logged_out(self):
        resp = self.client.get(reverse('dashboard'))
        self.assertRedirects(resp, '/login/?next=/')

    def test_login_page_renders(self):
        self.assertEqual(self.client.get(reverse('login')).status_code, 200)

    def test_login_success_lands_on_dashboard(self):
        resp = self.client.post(reverse('login'),
                                {'username': 'member1', 'password': 'Lounge#2026Pass'})
        self.assertRedirects(resp, reverse('dashboard'))
        self.assertIn('_auth_user_id', self.client.session)  # session started

    def test_login_wrong_password_rejected(self):
        resp = self.client.post(reverse('login'),
                                {'username': 'member1', 'password': 'wrong'})
        self.assertEqual(resp.status_code, 200)
        self.assertNotIn('_auth_user_id', self.client.session)
        self.assertContains(resp, 'Invalid username or password.')

    def test_dashboard_visible_when_logged_in(self):
        self.client.login(username='member1', password='Lounge#2026Pass')
        resp = self.client.get(reverse('dashboard'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'member1')

    def test_next_redirect_blocks_external_urls(self):
        resp = self.client.post(reverse('login'),
                                {'username': 'member1', 'password': 'Lounge#2026Pass',
                                 'next': 'https://evil.example.com'})
        self.assertRedirects(resp, reverse('dashboard'))

    def test_logout_ends_session_and_redirects(self):
        self.client.login(username='member1', password='Lounge#2026Pass')
        resp = self.client.post(reverse('logout'))
        self.assertRedirects(resp, reverse('login'))
        self.assertNotIn('_auth_user_id', self.client.session)
        self.assertEqual(self.client.get(reverse('dashboard')).status_code, 302)

    def test_logout_rejects_get(self):
        self.client.login(username='member1', password='Lounge#2026Pass')
        self.assertEqual(self.client.get(reverse('logout')).status_code, 405)

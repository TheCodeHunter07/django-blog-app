
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Post

class BlogHomePageTests(TestCase):

    def test_homepage_status_code(self):

        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)

    def test_homepage_template_and_content(self):

        response = self.client.get(reverse('home'))

        self.assertTemplateUsed(response, 'blog/home.html')

        self.assertContains(response, 'Welcome to My Django Blog!')

    @classmethod
    def setUpTestData(cls):

        cls.user = get_user_model().objects.create_user(
            username='testuser',
            password='testpassword'
        )

        cls.post = Post.objects.create(
            title='Test Blog Post',
            content='This is test content.',
            author=cls.user
        )

    def test_post_detail_view(self):

        response = self.client.get(
            reverse('post_detail', kwargs={'pk': self.post.pk})
        )

        self.assertEqual(response.status_code, 200)

        self.assertContains(response, 'Test Blog Post')

        self.assertTemplateUsed(response, 'blog/post_detail.html')
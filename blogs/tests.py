from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework.authtoken.models import Token
from rest_framework import status
from .models import Blog

class BlogAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='tester', password='password')
        self.token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        self.blog_url_v1 = '/api/v1/blogs/'
        self.blog_url_v2 = '/api/v2/blogs/'

    def test_create_blog_v1(self):
        data = {'title': 'Test Blog', 'content': 'Some content'}
        response = self.client.post(self.blog_url_v1, data)
        print(response.data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertNotIn('category', response.data)

    def test_create_blog_v2(self):
        data = {
            'title': 'Advanced Blog',
            'content': 'More details',
            'category': 'Tech',
            'tags': 'django,api',
            'view_count': 0
        }
        response = self.client.post(self.blog_url_v2, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('category', response.data)

    def test_throttle_limit(self):
        data = {'title': 'Throttle Blog', 'content': 'Testing throttle'}
        for i in range(5):
            response = self.client.post(self.blog_url_v1, data)
            self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        response = self.client.post(self.blog_url_v1, data)
        self.assertEqual(response.status_code, status.HTTP_429_TOO_MANY_REQUESTS)

    def test_get_blogs(self):
        Blog.objects.create(title='Blog1', content='Content1', author=self.user)
        Blog.objects.create(title='Blog2', content='Content2', author=self.user)
        response = self.client.get(self.blog_url_v1)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_delete_blog(self):
        blog = Blog.objects.create(title='Delete Me', content='Content', author=self.user)
        url = self.blog_url_v1 + f"{blog.id}/"
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Post, Comment


class BaseAPITestCase(APITestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(
            username='user1',
            email='user1@example.com',
            password='pass12345'
        )
        self.user2 = User.objects.create_user(
            username='user2',
            email='user2@example.com',
            password='pass12345'
        )
        self.admin = User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='admin12345'
        )

        self.post = Post.objects.create(
            author=self.user1,
            title='Post title',
            body='Post body'
        )

        self.comment = Comment.objects.create(
            post=self.post,
            author=self.user1,
            body='Comment body',
            likes=2
        )

    def authenticate(self, username='user1', password='pass12345'):
        response = self.client.post(
            reverse('token_obtain_pair'),
            {'username': username, 'password': password},
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        token = response.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')


class AuthTests(BaseAPITestCase):
    def test_user_registration(self):
        response = self.client.post(
            reverse('user-list-create'),
            {
                'username': 'new_user',
                'email': 'new_user@example.com',
                'password': 'newpass123'
            },
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username='new_user').exists())

    def test_get_jwt_token(self):
        response = self.client.post(
            reverse('token_obtain_pair'),
            {'username': 'user1', 'password': 'pass12345'},
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)


class UserTests(BaseAPITestCase):
    def test_users_list_requires_auth(self):
        response = self.client.get(reverse('user-list-create'))
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_users_list_authenticated(self):
        self.authenticate()
        response = self.client.get(reverse('user-list-create'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_user_detail_authenticated(self):
        self.authenticate()
        response = self.client.get(reverse('user-detail', args=[self.user1.id]))
        self.assertEqual(response.status_code, status.HTTP_200_OK)


class PostTests(BaseAPITestCase):
    def test_post_list_public(self):
        response = self.client.get(reverse('post-list-create'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_post_create_requires_auth(self):
        response = self.client.post(
            reverse('post-list-create'),
            {'title': 'New post', 'body': 'New body'},
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_post_create_authenticated(self):
        self.authenticate()
        response = self.client.post(
            reverse('post-list-create'),
            {'title': 'New post', 'body': 'New body'},
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['author'], self.user1.id)

    def test_post_detail_public(self):
        response = self.client.get(reverse('post-detail', args=[self.post.id]))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_post_update_only_author(self):
        self.authenticate(username='user2')
        response = self.client.patch(
            reverse('post-detail', args=[self.post.id]),
            {'title': 'Hacked title'},
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_post_update_author(self):
        self.authenticate(username='user1')
        response = self.client.patch(
            reverse('post-detail', args=[self.post.id]),
            {'title': 'Updated title'},
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, 'Updated title')

    def test_post_delete_admin(self):
        self.authenticate(username='admin', password='admin12345')
        response = self.client.delete(reverse('post-detail', args=[self.post.id]))
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)


class CommentTests(BaseAPITestCase):
    def test_comment_list_public(self):
        response = self.client.get(reverse('comment-list-create'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_comment_create_requires_auth(self):
        response = self.client.post(
            reverse('comment-list-create'),
            {'post': self.post.id, 'body': 'Anon comment'},
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_comment_create_authenticated(self):
        self.authenticate(username='user2')
        response = self.client.post(
            reverse('comment-list-create'),
            {'post': self.post.id, 'body': 'Authorized comment'},
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['author'], self.user2.id)

    def test_comment_update_only_author(self):
        self.authenticate(username='user2')
        response = self.client.patch(
            reverse('comment-detail', args=[self.comment.id]),
            {'body': 'New body'},
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_comment_update_author(self):
        self.authenticate(username='user1')
        response = self.client.patch(
            reverse('comment-detail', args=[self.comment.id]),
            {'body': 'Updated comment'},
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.comment.refresh_from_db()
        self.assertEqual(self.comment.body, 'Updated comment')

    def test_comment_delete_admin(self):
        self.authenticate(username='admin', password='admin12345')
        response = self.client.delete(reverse('comment-detail', args=[self.comment.id]))
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)


class CustomEndpointTests(BaseAPITestCase):
    def test_posts_light(self):
        response = self.client.get(reverse('posts-light'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)
        self.assertIn('comments_count', response.data[0])

    def test_post_stats(self):
        response = self.client.get(reverse('post-stats', args=[self.post.id]))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['post_id'], self.post.id)
        self.assertEqual(response.data['comments_count'], 1)
        self.assertEqual(response.data['total_likes'], 2)

    def test_post_stats_404(self):
        response = self.client.get(reverse('post-stats', args=[99999]))
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_top_comments(self):
        Comment.objects.create(post=self.post, author=self.user2, body='Top', likes=10)
        response = self.client.get(reverse('top-comments'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['likes'], 10)

    def test_like_comment_requires_auth(self):
        response = self.client.post(reverse('like-comment', args=[self.comment.id]))
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_like_comment_authenticated(self):
        self.authenticate(username='user2')
        response = self.client.post(reverse('like-comment', args=[self.comment.id]))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.comment.refresh_from_db()
        self.assertEqual(self.comment.likes, 3)

    def test_like_comment_404(self):
        self.authenticate(username='user2')
        response = self.client.post(reverse('like-comment', args=[99999]))
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
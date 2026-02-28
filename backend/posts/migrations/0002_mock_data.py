from django.db import migrations
from django.contrib.auth.hashers import make_password


def create_mock_data(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    Post = apps.get_model('posts', 'Post')
    Comment = apps.get_model('posts', 'Comment')

    user1, _ = User.objects.get_or_create(
        username='alice',
        defaults={
            'email': 'alice@example.com',
            'password': make_password('alice12345')
        }
    )

    user2, _ = User.objects.get_or_create(
        username='bob',
        defaults={
            'email': 'bob@example.com',
            'password': make_password('bob12345')
        }
    )

    user3, _ = User.objects.get_or_create(
        username='charlie',
        defaults={
            'email': 'charlie@example.com',
            'password': make_password('charlie12345')
        }
    )

    post1, _ = Post.objects.get_or_create(
        author=user1,
        title='First post',
        defaults={'body': 'This is the first mock post'}
    )

    post2, _ = Post.objects.get_or_create(
        author=user2,
        title='Second post',
        defaults={'body': 'This is the second mock post'}
    )

    Comment.objects.get_or_create(
        post=post1,
        author=user2,
        body='Nice post!',
        defaults={'likes': 3}
    )

    Comment.objects.get_or_create(
        post=post1,
        author=user3,
        body='Very useful information',
        defaults={'likes': 5}
    )

    Comment.objects.get_or_create(
        post=post2,
        author=user1,
        body='Thanks for sharing',
        defaults={'likes': 2}
    )


def delete_mock_data(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    Post = apps.get_model('posts', 'Post')
    Comment = apps.get_model('posts', 'Comment')

    Comment.objects.filter(
        body__in=['Nice post!', 'Very useful information', 'Thanks for sharing']
    ).delete()

    Post.objects.filter(
        title__in=['First post', 'Second post']
    ).delete()

    User.objects.filter(
        username__in=['alice', 'bob', 'charlie']
    ).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('posts', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_mock_data, delete_mock_data),
    ]
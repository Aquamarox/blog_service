from django.contrib.auth.models import User
from django.db.models import Count, Sum
from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Post, Comment
from .serializers import (
    UserSerializer,
    PostSerializer,
    PostLightSerializer,
    CommentSerializer
)


class UserListCreateView(generics.ListCreateAPIView):
    queryset = User.objects.all().order_by('id')
    serializer_class = UserSerializer


class UserDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer


class PostListCreateView(generics.ListCreateAPIView):
    queryset = Post.objects.all().order_by('-created_at')
    serializer_class = PostSerializer


class PostDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer


class CommentListCreateView(generics.ListCreateAPIView):
    queryset = Comment.objects.all().order_by('-created_at')
    serializer_class = CommentSerializer


class CommentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer


@api_view(['GET'])
def posts_light(request):
    posts = Post.objects.all().order_by('-created_at')
    serializer = PostLightSerializer(posts, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def post_stats(request, pk):
    try:
        post = Post.objects.get(pk=pk)
    except Post.DoesNotExist:
        return Response({'detail': 'Post not found'}, status=status.HTTP_404_NOT_FOUND)

    stats = Comment.objects.filter(post=post).aggregate(
        comments_count=Count('id'),
        total_likes=Sum('likes')
    )

    data = {
        'post_id': post.id,
        'title': post.title,
        'author': post.author.username,
        'comments_count': stats['comments_count'] or 0,
        'total_likes': stats['total_likes'] or 0,
    }
    return Response(data)


@api_view(['GET'])
def top_comments(request):
    comments = Comment.objects.all().order_by('-likes', '-created_at')[:10]
    serializer = CommentSerializer(comments, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def like_comment(request, pk):
    try:
        comment = Comment.objects.get(pk=pk)
    except Comment.DoesNotExist:
        return Response({'detail': 'Comment not found'}, status=status.HTTP_404_NOT_FOUND)

    comment.likes += 1
    comment.save()

    return Response({
        'message': 'Comment liked successfully',
        'comment_id': comment.id,
        'likes': comment.likes
    }, status=status.HTTP_200_OK)
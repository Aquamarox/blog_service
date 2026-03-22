from django.contrib.auth.models import User
from django.db.models import Count, Sum
from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from .models import Post, Comment
from .permissions import IsAuthorOrAdminOrReadOnly
from .serializers import (
    UserSerializer,
    PostSerializer,
    PostLightSerializer,
    CommentSerializer
)


class UserListCreateView(generics.ListCreateAPIView):
    queryset = User.objects.all().order_by('id')
    serializer_class = UserSerializer

    def get_permissions(self):
        if self.request.method == 'POST':
            return [AllowAny()]
        return [IsAuthenticated()]


class UserDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]


class PostListCreateView(generics.ListCreateAPIView):
    queryset = Post.objects.all().order_by('-created_at')
    serializer_class = PostSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [AllowAny()]
        return [IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class PostDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsAuthorOrAdminOrReadOnly]


class CommentListCreateView(generics.ListCreateAPIView):
    queryset = Comment.objects.all().order_by('-created_at')
    serializer_class = CommentSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [AllowAny()]
        return [IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class CommentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthorOrAdminOrReadOnly]


@api_view(['GET'])
@permission_classes([AllowAny])
def posts_light(request):
    posts = Post.objects.all().order_by('-created_at')
    serializer = PostLightSerializer(posts, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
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
@permission_classes([AllowAny])
def top_comments(request):
    comments = Comment.objects.all().order_by('-likes', '-created_at')[:10]
    serializer = CommentSerializer(comments, many=True)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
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
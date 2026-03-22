from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import (
    UserListCreateView,
    UserDetailView,
    PostListCreateView,
    PostDetailView,
    CommentListCreateView,
    CommentDetailView,
    posts_light,
    post_stats,
    top_comments,
    like_comment,
)

urlpatterns = [
    path('auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('users/', UserListCreateView.as_view(), name='user-list-create'),
    path('users/<int:pk>/', UserDetailView.as_view(), name='user-detail'),

    path('posts/', PostListCreateView.as_view(), name='post-list-create'),
    path('posts/<int:pk>/', PostDetailView.as_view(), name='post-detail'),
    path('posts/light/', posts_light, name='posts-light'),
    path('posts/<int:pk>/stats/', post_stats, name='post-stats'),

    path('comments/', CommentListCreateView.as_view(), name='comment-list-create'),
    path('comments/<int:pk>/', CommentDetailView.as_view(), name='comment-detail'),
    path('comments/top/', top_comments, name='top-comments'),
    path('comments/<int:pk>/like/', like_comment, name='like-comment'),
]
from django.urls import path

from .views import PostCreateView, PostDetailView, PostFromCategory, PostListView

urlpatterns = [
    path("", PostListView.as_view(), name="home"),
    path("post/<slug:slug>", PostDetailView.as_view(), name="post_detail"),
    path("post/create/", PostCreateView.as_view(), name="post_create"),
    path("category/<slug:slug>", PostFromCategory.as_view(), name="post_by_category"),
]

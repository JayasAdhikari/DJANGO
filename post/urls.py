from django.urls import path
from post.views import post, postDetails


urlpatterns = [
    path('post/' , post),
    path('post/postDetails/' , postDetails),
]
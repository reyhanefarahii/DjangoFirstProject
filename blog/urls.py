from django.urls import path
from blog.views import *
app_name = 'blog'
urlpatterns = [
    path('',index_view,name='index'),
    path('about/',about_view,name = 'about'),
    path('contact/',contact_view,name='contact'),
    path('blog_home/',blog_home_view,name='blog_home'),
    path('blog_single/<int:id>/',blog_single_view,name='blog_single'),
    path('category/<str:cat_name>/',blog_home_view,name='category'),
    path('author/<str:author_username>/',blog_home_view,name='author'),
    path('tag/<str:tag_name>/',blog_home_view,name='tag'),
    path('search/',search_view,name='search'),
    path('newsletter/',newsletter_view,name='newsletter'),
    path('test/',test,name='test'),
    path('test1/',test1),
]

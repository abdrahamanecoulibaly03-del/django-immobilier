from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('post/<slug:post_slug>/', views.show_post, name='post'),
    path('category/<slug:cat_slug>/', views.show_category, name='category'),
    path('tag/<slug:tag_slug>/', views.show_tag_postlist, name='tag'),
    path('add/', views.add_bien, name='add_bien'),
    path('gpt-chat/', views.yandex_gpt_chat, name='yandex_gpt_chat'),
    # path('about/', views.about, name='about'),  # ligne commentée – vue about manquante
path('test-map/', views.test_map, name='test_map'),
path('map-test/', views.map_test, name='map_test'),
]
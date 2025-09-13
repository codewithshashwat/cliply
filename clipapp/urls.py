from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('bookmarks/', views.BookmarkListView.as_view(), name='bookmark_list'),
    path('bookmarks/create/', views.BookmarkCreateView.as_view(), name='bookmark_create'),
    path('bookmarks/<int:pk>/edit/', views.BookmarkUpdateView.as_view(), name='bookmark_update'),
    path('bookmarks/<int:pk>/delete/', views.BookmarkDeleteView.as_view(), name='bookmark_delete'),
    path('bookmarks/<int:pk>/toggle-favorite/', views.toggle_favorite, name='toggle_favorite'),
    path('categories/', views.CategoryListView.as_view(), name='category_list'),
    path('categories/create/', views.CategoryCreateView.as_view(), name='category_create'),
    path('categories/<int:pk>/edit/', views.CategoryUpdateView.as_view(), name='category_update'),
    path('categories/<int:pk>/delete/', views.CategoryDeleteView.as_view(), name='category_delete'),
    path('register/', views.RegisterView.as_view(), name='register'),
]
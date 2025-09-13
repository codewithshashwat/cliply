from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.http import JsonResponse
from django.contrib.auth.forms import UserCreationForm
from django.views.generic.edit import FormView
from .models import Bookmark, Category
from django.db.models import Count

class HomeView(ListView):
    model = Bookmark
    template_name = 'clipapp/home.html'
    context_object_name = 'bookmarks'

    def get_queryset(self):
        return Bookmark.objects.filter(user=self.request.user) if self.request.user.is_authenticated else Bookmark.objects.none()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            context['categories'] = Category.objects.filter(user=self.request.user).annotate(
                bookmark_count=Count('bookmarks')
            )
        return context

class BookmarkListView(LoginRequiredMixin, ListView):
    model = Bookmark
    template_name = 'clipapp/bookmark_list.html'
    context_object_name = 'bookmarks'

    def get_queryset(self):
        queryset = Bookmark.objects.filter(user=self.request.user)
        category_id = self.request.GET.get('category')
        if category_id:
            queryset = queryset.filter(category_id=category_id)
        return queryset

class BookmarkCreateView(LoginRequiredMixin, CreateView):
    model = Bookmark
    template_name = 'clipapp/bookmark_form.html'
    fields = ['title', 'url', 'description', 'category']
    success_url = reverse_lazy('bookmark_list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        messages.success(self.request, 'Bookmark created successfully!')
        return super().form_valid(form)

class BookmarkUpdateView(LoginRequiredMixin, UpdateView):
    model = Bookmark
    template_name = 'clipapp/bookmark_form.html'
    fields = ['title', 'url', 'description', 'category']
    success_url = reverse_lazy('bookmark_list')

    def get_queryset(self):
        return Bookmark.objects.filter(user=self.request.user)

    def form_valid(self, form):
        messages.success(self.request, 'Bookmark updated successfully!')
        return super().form_valid(form)

class BookmarkDeleteView(LoginRequiredMixin, DeleteView):
    model = Bookmark
    template_name = 'clipapp/bookmark_confirm_delete.html'
    success_url = reverse_lazy('bookmark_list')

    def get_queryset(self):
        return Bookmark.objects.filter(user=self.request.user)

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Bookmark deleted successfully!')
        return super().delete(request, *args, **kwargs)

@login_required
def toggle_favorite(request, pk):
    bookmark = get_object_or_404(Bookmark, pk=pk, user=request.user)
    bookmark.favorite = not bookmark.favorite
    bookmark.save()
    return JsonResponse({'status': 'success', 'favorite': bookmark.favorite})

class CategoryListView(LoginRequiredMixin, ListView):
    model = Category
    template_name = 'clipapp/category_list.html'
    context_object_name = 'categories'

    def get_queryset(self):
        return Category.objects.filter(user=self.request.user).annotate(
            bookmark_count=Count('bookmarks')
        )

class CategoryCreateView(LoginRequiredMixin, CreateView):
    model = Category
    template_name = 'clipapp/category_form.html'
    fields = ['name', 'description']
    success_url = reverse_lazy('category_list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        messages.success(self.request, 'Category created successfully!')
        return super().form_valid(form)

class CategoryUpdateView(LoginRequiredMixin, UpdateView):
    model = Category
    template_name = 'clipapp/category_form.html'
    fields = ['name', 'description']
    success_url = reverse_lazy('category_list')

    def get_queryset(self):
        return Category.objects.filter(user=self.request.user)

    def form_valid(self, form):
        messages.success(self.request, 'Category updated successfully!')
        return super().form_valid(form)

class CategoryDeleteView(LoginRequiredMixin, DeleteView):
    model = Category
    template_name = 'clipapp/category_confirm_delete.html'
    success_url = reverse_lazy('category_list')

    def get_queryset(self):
        return Category.objects.filter(user=self.request.user)

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Category deleted successfully!')
        return super().delete(request, *args, **kwargs)

class RegisterView(FormView):
    template_name = 'registration/register.html'
    form_class = UserCreationForm
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        form.save()
        messages.success(self.request, 'Account created successfully! You can now login.')
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, 'There was an error with your registration. Please try again.')
        return super().form_invalid(form)

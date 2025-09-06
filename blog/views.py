from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DeleteView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Prefetch

from .models import Post, Category
from .forms import BlogPostForm

class DoctorRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.user_type == 'Doctor'

class DoctorBlogListView(LoginRequiredMixin, DoctorRequiredMixin, ListView):
    model = Post
    template_name = 'blog/doctor_blog_list.html'
    context_object_name = 'posts'

    def get_queryset(self):
        return Post.objects.filter(author=self.request.user).select_related('category')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        word_limit = 20
        for post in context['posts']:
            words = post.summary.split()
            if len(words) > word_limit:
                post.summary = ' '.join(words[:word_limit]) + '...'
        return context

class BlogPostCreateView(LoginRequiredMixin, DoctorRequiredMixin, CreateView):
    model = Post
    form_class = BlogPostForm
    template_name = 'blog/post_form.html'
    success_url = reverse_lazy('blog:doctor_blog_list')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Create a New Post'
        return context

class BlogPostDeleteView(LoginRequiredMixin, DoctorRequiredMixin, DeleteView):
    model = Post
    template_name = 'blog/post_confirm_delete.html'
    success_url = reverse_lazy('blog:doctor_blog_list')

    def get_queryset(self):
        return Post.objects.filter(author=self.request.user)

class PatientBlogListView(LoginRequiredMixin, ListView):
    model = Category
    template_name = 'blog/patient_blog_list.html'
    context_object_name = 'categories'

    def get_queryset(self):
        published_posts = Post.objects.filter(is_draft=False)
        return Category.objects.prefetch_related(
            Prefetch('posts', queryset=published_posts, to_attr='published_posts')
        )
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        word_limit = 15
        for category in context['categories']:
            for post in category.published_posts:
                words = post.summary.split()
                if len(words) > word_limit:
                    post.summary = ' '.join(words[:word_limit]) + '...'
        return context
    
class PostDetailView(LoginRequiredMixin, DetailView):
    model = Post
    template_name = 'blog/post_detail.html'
    context_object_name = 'post'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'

    def get_queryset(self):
        return Post.objects.filter(is_draft=False).select_related('author', 'category')
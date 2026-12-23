from django.shortcuts import render
from .models import Post
from django.views.generic import ListView , DetailView
from django.views.generic.edit import CreateView , UpdateView , DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin , UserPassesTestMixin

# Create your views here.

# def home(request):

#     posts = Post.objects.all()

#     return render(request, 'blog/home.html' ,{'posts': posts})

class BlogListView(ListView):

    model = Post
    template_name = 'blog/home.html'

class BlogDetailView(DetailView):

    model = Post
    template_name = 'blog/post_detail.html'

class BlogCreateView(LoginRequiredMixin,CreateView):

    model = Post
    template_name = 'blog/post_new.html'
    fields = 	['title', 'content']

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class BlogUpdateView(LoginRequiredMixin,UserPassesTestMixin,UpdateView):

    model = Post
    template_name = 'blog/post_edit.html'
    fields = ['title', 'content']

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author

class BlogDeleteView(LoginRequiredMixin,UserPassesTestMixin,DeleteView):

    model = Post
    template_name = 'blog/post_delete.html'
    success_url = reverse_lazy('home')

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author





from django.shortcuts import render
from .models import Post
from django.views.generic import ListView , DetailView
from django.views.generic.edit import CreateView , UpdateView , DeleteView
from django.urls import reverse_lazy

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

class BlogCreateView(CreateView):

    model = Post
    template_name = 'blog/post_new.html'
    fields = 	['title', 'content', 'author']

class BlogUpdateView(UpdateView):

    model = Post
    template_name = 'blog/post_edit.html'
    fields = ['title', 'content']

class BlogDeleteView(DeleteView):

    model = Post
    template_name = 'blog/post_delete.html'
    success_url = reverse_lazy('home')





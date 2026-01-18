from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect

from .models import Post
from .forms import PostForm

def post_list_view(request):
    posts = Post.objects.select_related('author', 'category')
    return render(request, 'posts/post_list.html', {'posts': posts})

def post_detail_view(request, pk):
    post = get_object_or_404(
        Post.objects.select_related('author', 'category'),
        pk=pk
    )
    return render(request, 'posts/post_detail.html', {'post': post})

@login_required
def post_create_view(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('posts:detail', pk=post.pk)
    else:
        form = PostForm()

    return render(request, 'posts/post_form.html', {'form': form})

@login_required
def post_update_view(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)

    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('posts:detail', pk=post.pk)
    else:
        form = PostForm(instance=post)

    return render(request, 'posts/post_form.html', {'form': form})



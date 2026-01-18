from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponseForbidden

from posts.models import Post
from .models import Response
from .forms import ResponseForm
from .services import send_new_response_email, send_response_status_email

@login_required
def response_create_view(request, post_id):
    post = get_object_or_404(Post, pk=post_id)

    if post.author == request.user:
        return HttpResponseForbidden('Нельзя откликаться на своё объявление')

    if request.method == 'POST':
        form = ResponseForm(request.POST)
        if form.is_valid():
            Response.objects.create(
                post=post,
                author=request.user,
                text=form.cleaned_data['text']
            )
            
            send_new_response_email(
            post.author.email,
            post.title
            )
            
            return redirect('posts:detail', pk=post.pk)
    else:
        form = ResponseForm()

    return render(
        request,
        'responses/response_form.html',
        {'form': form, 'post': post}
    )

@login_required
def responses_to_my_posts_view(request):
    responses = (
        Response.objects
        .select_related('post', 'author')
        .filter(post__author=request.user)
    )

    post_id = request.GET.get('post')

    if post_id:
        responses = responses.filter(post_id=post_id)

    posts = Post.objects.filter(author=request.user)

    return render(
        request,
        'responses/my_responses.html',
        {
            'responses': responses,
            'posts': posts,
            'selected_post': post_id,
        }
    )


@login_required
def response_accept_view(request, response_id):
    response = get_object_or_404(
        Response,
        pk=response_id,
        post__author=request.user
    )

    response.status = Response.STATUS_ACCEPTED
    response.save()
    
    send_response_status_email(
    response.author.email,
    response.post.title,
    'accepted'
    )

    return redirect('responses:my_responses')

@login_required
def response_reject_view(request, response_id):
    response = get_object_or_404(
        Response,
        pk=response_id,
        post__author=request.user
    )

    response.status = Response.STATUS_REJECTED
    response.save()
    
    send_response_status_email(
        response.author.email,
        response.post.title,
        'rejected'
    )

    return redirect('responses:my_responses')

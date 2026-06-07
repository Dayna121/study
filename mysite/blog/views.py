from django.shortcuts import render, get_object_or_404

from .models import Post


def post_list(request):
    posts = Post.published.all()
    return render(request, 'blog/post/list.html', {'posts': posts})


def post_detail(request, day, month, year, post):
    post = get_object_or_404(Post,
                             status=Post.Status.PUBLISHED,
                             publish__day=day,
                             publish__month=month,
                             publish__year=year,
                             slug=post)
    return render(request, 'blog/post/detail.html', {'post': post})


# обработчики ошибок
def error_404(request):
    return render(request, '404.html')


def error_500(request):
    return render(request, '500.html')

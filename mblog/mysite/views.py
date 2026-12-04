from datetime import datetime
from django.shortcuts import redirect, render
from mysite.models import Post


def homepage(request):
    posts = Post.objects.all()
    now = datetime.now()
    return render(request, 'index.html', locals())


def showpost(request, slug):
    try:
        post = Post.objects.get(slug=slug)
        if post is not None:
            return render(request, 'post.html', locals())
    except Exception:
        return redirect('/')

# Create your views here.

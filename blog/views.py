from django.shortcuts import render
from apps.posts.models import Post, Categoria

def index(request):
    latest_posts = Post.objects.all().order_by('-fecha_publicacion')[:3]
    categorias = Categoria.objects.all()
    context = {
        'latest_posts': latest_posts,
        'categorias': categorias,
    }
    return render(request, 'index.html', context)

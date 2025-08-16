from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Q
from .models import Post, Comentario, Categoria
from .forms import PostForm, ComentarioForm, BusquedaForm

class PostListView(ListView):
    model = Post
    template_name = 'posts/posts.html'
    context_object_name = 'posts'
    paginate_by = 12

    def get_queryset(self):
        queryset = Post.objects.all().order_by('-fecha_publicacion')
        query = self.request.GET.get('q')
        if query:
            return queryset.filter(
                Q(titulo__icontains=query) |
                Q(subtitulo__icontains=query) |
                Q(texto__icontains=query)
            ).distinct()
        return queryset


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Obtenemos los 3 posts más recientes para el carrusel
        context['carrusel_posts'] = Post.objects.all().order_by('-fecha_publicacion')[:3]
        return context

class PostDetailView(DetailView):
    model = Post
    template_name = 'posts/post_individual.html'
    context_object_name = 'post'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comentarios'] = Comentario.objects.filter(post=self.object)
        context['form_comentario'] = ComentarioForm()
        return context
    
    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = ComentarioForm(request.POST)
        if form.is_valid():
            comentario = form.save(commit=False)
            comentario.post = self.object
            comentario.autor = request.user
            comentario.save()
            return redirect('apps.posts:post_individual', pk=self.object.pk)
        
        context = self.get_context_data(**kwargs)
        context['form_comentario'] = form
        return self.render_to_response(context)

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'posts/post_form.html'
    success_url = reverse_lazy('apps.posts:posts')

    def form_valid(self, form):
        form.instance.autor = self.request.user
        return super().form_valid(form)

class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'posts/post_form.html'
    success_url = reverse_lazy('apps.posts:posts')

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.autor

class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    template_name = 'posts/post_confirm_delete.html'
    success_url = reverse_lazy('apps.posts:posts')

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.autor

class PostPorCategoriaListView(ListView):
    model = Post
    template_name = 'posts/posts_por_categoria.html'
    context_object_name = 'posts'

    def get_queryset(self):
        return Post.objects.filter(categoria=self.kwargs['categoria_id'])
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        categoria = Categoria.objects.get(id=self.kwargs['categoria_id'])
        context['categoria_actual'] = categoria
        return context

class BusquedaListView(ListView):
    model = Post
    template_name = 'posts/busqueda.html'
    context_object_name = 'posts'

    def get_queryset(self):
        query = self.request.GET.get('q', '')
        if query:
            return Post.objects.filter(
                Q(titulo__icontains=query) |
                Q(subtitulo__icontains=query) |
                Q(texto__icontains=query)
            ).order_by('-fecha_publicacion')
        return Post.objects.none()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form_busqueda'] = BusquedaForm(self.request.GET)
        context['query'] = self.request.GET.get('q', '')
        return context

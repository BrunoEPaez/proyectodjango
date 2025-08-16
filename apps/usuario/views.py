from django.shortcuts import render, redirect
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, UpdateView, DetailView
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import RegistroUsuarioForm, LoginForm, PerfilUsuarioForm
from .models import Usuario
from apps.posts.models import Post

class RegistroUsuarioCreateView(CreateView):
    form_class = RegistroUsuarioForm
    template_name = 'registration/registrar.html'
    success_url = reverse_lazy('apps.usuario:login')

class LoginUsuarioView(LoginView):
    form_class = LoginForm
    template_name = 'registration/login.html'
    next_page = 'index'

class LogoutUsuarioView(LogoutView):
    template_name = 'registration/logout.html'
    next_page = 'index'

class PerfilUsuarioView(LoginRequiredMixin, DetailView):
    model = Usuario
    template_name = 'usuario/perfil.html'
    context_object_name = 'usuario'

    def get_object(self):
        return self.request.user
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['posts_usuario'] = Post.objects.filter(autor=self.request.user).order_by('-fecha_publicacion')
        return context

class PerfilUsuarioUpdateView(LoginRequiredMixin, UpdateView):
    model = Usuario
    form_class = PerfilUsuarioForm
    template_name = 'usuario/perfil_editar.html'
    success_url = reverse_lazy('apps.usuario:perfil')

    def get_object(self, queryset=None):
        return self.request.user

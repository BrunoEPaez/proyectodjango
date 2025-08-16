# apps/posts/admin.py
from django.contrib import admin
from .models import Post, Categoria, Comentario

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'fecha_publicacion', 'categoria')
    list_filter = ('categoria', 'autor', 'fecha_publicacion')
    search_fields = ('titulo', 'subtitulo', 'texto')

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre',)
    search_fields = ('nombre',)

@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
    list_display = ('autor', 'post', 'fecha_creacion')
    list_filter = ('autor', 'post', 'fecha_creacion')
    search_fields = ('texto',)

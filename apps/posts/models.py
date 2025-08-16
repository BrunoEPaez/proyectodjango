from django.db import models
from django.conf import settings
from ckeditor.fields import RichTextField
from django.contrib.auth import get_user_model

User = get_user_model()

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Post(models.Model):
    titulo = models.CharField(max_length=200)
    subtitulo = models.CharField(max_length=200, null=True, blank=True)
    texto = RichTextField()
    autor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    fecha_publicacion = models.DateTimeField(auto_now_add=True)
    imagen = models.ImageField(upload_to='post', null=True, blank=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.titulo

    class Meta:
        ordering = ['-fecha_publicacion']

class Comentario(models.Model):
    texto = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    autor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comentarios')

    def __str__(self):
        return f'Comentario de {self.autor.username} en {self.post.titulo}'
    
class Carrusel(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='carrusel')
    orden = models.IntegerField(default=0)

    class Meta:
        verbose_name_plural = "Carruseles"
        ordering = ['orden']
    
    def __str__(self):
        return self.post.titulo

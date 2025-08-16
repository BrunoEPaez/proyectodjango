# Dentro de apps/posts/urls.py
from django.urls import path
from .views import PostListView, PostDetailView, PostCreateView, PostUpdateView, PostDeleteView, PostPorCategoriaListView, BusquedaListView

app_name = 'apps.posts'

urlpatterns = [
    path('', PostListView.as_view(), name='posts'),
    path('<int:pk>/', PostDetailView.as_view(), name='post_individual'),
    path('crear/', PostCreateView.as_view(), name='crear'), # Asegúrate de que esta línea esté aquí
    path('<int:pk>/editar/', PostUpdateView.as_view(), name='editar'),
    path('<int:pk>/eliminar/', PostDeleteView.as_view(), name='eliminar'),
    path('categoria/<int:categoria_id>/', PostPorCategoriaListView.as_view(), name='posts_por_categoria'),
    path('busqueda/', BusquedaListView.as_view(), name='busqueda'),
]

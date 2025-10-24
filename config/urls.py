# config/urls.py

from django.contrib import admin
from django.urls import path, include  # <-- Certifique-se de que 'include' está aqui

urlpatterns = [
    # Rota padrão para o painel de administração do Django
    path('admin/', admin.site.urls),
    
    # Esta linha é o que conecta todas as rotas do seu App 'core' (incluindo o re_path)
    # à raiz do seu projeto.
    path('', include('core.urls')), 
]
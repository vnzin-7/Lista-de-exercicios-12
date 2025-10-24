# core/urls.py

# Garanta que 're_path' está importado!
from django.urls import re_path
from . import views

urlpatterns = [
    # Rota: /produto/caixa-de-som/
    re_path(r'^produto/(?P<nome_produto>[a-z-]+)/$', views.produto, name='produto'),
]
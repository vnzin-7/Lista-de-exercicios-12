# core/views.py

from django.http import HttpResponse

def produto(request, nome_produto):
    """
    Recebe o slug do produto (letras minúsculas e hífens)
    e exibe uma mensagem.
    """
    
    mensagem = f"Produto: {nome_produto}"
    
    # Em um cenário real, o 'nome_produto' seria usado para buscar 
    # o produto no banco de dados.
    
    return HttpResponse(f"<h1>{mensagem}</h1>")
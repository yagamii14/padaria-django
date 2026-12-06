from decimal import Decimal
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import CadastroForm, FinalizarPedidoForm
from .models import Produto, Pedido, ItemPedido

def inicio(request):
    produtos = Produto.objects.filter(disponivel=True)
    return render(request, "loja/inicio.html", {"produtos": produtos})

def _carrinho(request):
    return request.session.setdefault("carrinho", {})

def adicionar_carrinho(request, produto_id):
    produto = get_object_or_404(Produto, pk=produto_id, disponivel=True)
    carrinho = _carrinho(request)
    chave = str(produto.id)
    carrinho[chave] = carrinho.get(chave, 0) + 1
    request.session.modified = True
    messages.success(request, f"{produto.nome} foi adicionado ao carrinho.")
    return redirect("inicio")

def carrinho(request):
    dados, total = [], Decimal("0.00")
    carrinho = request.session.get("carrinho", {})
    produtos = Produto.objects.filter(id__in=carrinho.keys(), disponivel=True)
    for produto in produtos:
        quantidade = int(carrinho[str(produto.id)])
        subtotal = produto.preco * quantidade
        dados.append({"produto": produto, "quantidade": quantidade, "subtotal": subtotal})
        total += subtotal
    return render(request, "loja/carrinho.html", {"itens": dados, "total": total})

def alterar_carrinho(request, produto_id):
    carrinho = request.session.get("carrinho", {})
    chave = str(produto_id)
    quantidade = int(request.POST.get("quantidade", 0))
    if quantidade > 0:
        carrinho[chave] = min(quantidade, 99)
    else:
        carrinho.pop(chave, None)
    request.session["carrinho"] = carrinho
    request.session.modified = True
    return redirect("carrinho")

@login_required
def finalizar_pedido(request):
    carrinho = request.session.get("carrinho", {})
    if not carrinho:
        messages.warning(request, "Seu carrinho está vazio.")
        return redirect("carrinho")
    produtos = Produto.objects.filter(id__in=carrinho.keys(), disponivel=True)
    itens = [(p, int(carrinho[str(p.id)])) for p in produtos]
    total = sum((p.preco * q for p, q in itens), Decimal("0.00"))
    if request.method == "POST":
        form = FinalizarPedidoForm(request.POST)
        if form.is_valid():
            pedido = form.save(commit=False)
            pedido.cliente = request.user
            pedido.total = total
            pedido.save()
            for produto, quantidade in itens:
                ItemPedido.objects.create(pedido=pedido, produto=produto,
                    quantidade=quantidade, preco_unitario=produto.preco)
            request.session["carrinho"] = {}
            messages.success(request, f"Pedido #{pedido.id} recebido com sucesso!")
            return redirect("meus_pedidos")
    else:
        form = FinalizarPedidoForm(initial={"nome_cliente": request.user.get_full_name() or request.user.username})
    return render(request, "loja/finalizar.html", {"form": form, "total": total, "itens": itens})

def cadastro(request):
    if request.method == "POST":
        form = CadastroForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            messages.success(request, "Cadastro realizado. Boas-vindas!")
            return redirect("inicio")
    else:
        form = CadastroForm()
    return render(request, "loja/cadastro.html", {"form": form})

@login_required
def meus_pedidos(request):
    pedidos = Pedido.objects.filter(cliente=request.user).prefetch_related("itens__produto")
    return render(request, "loja/meus_pedidos.html", {"pedidos": pedidos})

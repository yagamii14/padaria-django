from django.contrib import admin
from .models import Produto, Pedido, ItemPedido

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ("nome", "preco", "disponivel", "criado_em")
    list_filter = ("disponivel",)
    search_fields = ("nome", "descricao")

class ItemPedidoInline(admin.TabularInline):
    model = ItemPedido
    extra = 0
    readonly_fields = ("produto", "quantidade", "preco_unitario")

@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ("id", "nome_cliente", "telefone", "total", "status", "criado_em")
    list_filter = ("status", "criado_em")
    search_fields = ("nome_cliente", "telefone")
    inlines = [ItemPedidoInline]

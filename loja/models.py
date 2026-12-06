from django.db import models
from django.contrib.auth.models import User

class Produto(models.Model):
    nome = models.CharField("Nome", max_length=120)
    descricao = models.TextField("Descrição", blank=True)
    preco = models.DecimalField("Preço", max_digits=8, decimal_places=2)
    imagem_url = models.URLField("URL da imagem", blank=True)
    disponivel = models.BooleanField("Disponível", default=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["nome"]
        verbose_name = "Produto"
        verbose_name_plural = "Produtos"

    def __str__(self):
        return self.nome

class Pedido(models.Model):
    STATUS = [
        ("recebido", "Recebido"),
        ("preparando", "Em preparação"),
        ("pronto", "Pronto para retirada"),
        ("finalizado", "Finalizado"),
    ]
    cliente = models.ForeignKey(User, on_delete=models.PROTECT, related_name="pedidos")
    nome_cliente = models.CharField(max_length=120)
    telefone = models.CharField(max_length=30)
    endereco = models.CharField(max_length=220, blank=True)
    observacoes = models.TextField(blank=True)
    total = models.DecimalField(max_digits=9, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS, default="recebido")
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]

    def __str__(self):
        return f"Pedido #{self.pk} - {self.nome_cliente}"

class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name="itens")
    produto = models.ForeignKey(Produto, on_delete=models.PROTECT)
    quantidade = models.PositiveIntegerField(default=1)
    preco_unitario = models.DecimalField(max_digits=8, decimal_places=2)

    def subtotal(self):
        return self.quantidade * self.preco_unitario

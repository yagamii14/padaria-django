from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Pedido

class CadastroForm(UserCreationForm):
    email = forms.EmailField(required=True, label="E-mail")
    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")
        labels = {"username": "Nome de usuário"}

class FinalizarPedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ("nome_cliente", "telefone", "endereco", "observacoes")
        labels = {
            "nome_cliente": "Nome completo",
            "telefone": "Telefone/WhatsApp",
            "endereco": "Endereço (se desejar entrega)",
            "observacoes": "Observações do pedido",
        }
        widgets = {"observacoes": forms.Textarea(attrs={"rows": 3})}

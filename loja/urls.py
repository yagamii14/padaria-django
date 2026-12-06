from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("produto/<int:produto_id>/adicionar/", views.adicionar_carrinho, name="adicionar_carrinho"),
    path("carrinho/", views.carrinho, name="carrinho"),
    path("carrinho/alterar/<int:produto_id>/", views.alterar_carrinho, name="alterar_carrinho"),
    path("pedido/finalizar/", views.finalizar_pedido, name="finalizar_pedido"),
    path("cadastro/", views.cadastro, name="cadastro"),
    path("login/", auth_views.LoginView.as_view(template_name="loja/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("meus-pedidos/", views.meus_pedidos, name="meus_pedidos"),
]

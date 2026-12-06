# Pão & Afeto — Projeto Django

Projeto acadêmico de site para padaria, desenvolvido com Python e Django.

## Funcionalidades
- Catálogo de produtos disponíveis.
- Carrinho com inclusão, alteração de quantidade e remoção.
- Cadastro e login de clientes.
- Registro de pedidos e consulta do histórico.
- Administração de produtos e acompanhamento de pedidos pelo Django Admin.

> O projeto registra pedidos, mas não processa pagamentos on-line nem integra serviço de entrega.

## Como executar no Windows
1. Instale Python 3.11 ou superior: https://www.python.org/downloads/
2. Extraia o ZIP e abra a pasta `padaria_django`.
3. Abra o Prompt de Comando nessa pasta.
4. Crie e ative um ambiente virtual:
   ```bat
   py -m venv .venv
   .venv\Scripts\activate
   ```
5. Instale as dependências:
   ```bat
   pip install -r requirements.txt
   ```
6. Crie as tabelas:
   ```bat
   py manage.py migrate
   ```
7. Crie o usuário administrador:
   ```bat
   py manage.py createsuperuser
   ```
8. Inicie o servidor:
   ```bat
   py manage.py runserver
   ```
9. Acesse `http://127.0.0.1:8000/`. O painel fica em `http://127.0.0.1:8000/admin/`.

## Cadastrar produtos
Entre no painel `/admin/` com o superusuário, abra **Produtos** e cadastre nome, descrição, preço, URL de imagem (opcional) e disponibilidade.

## Publicação no GitHub
Crie um repositório vazio no GitHub. No terminal, dentro da pasta:
```bat
git init
git add .
git commit -m "Projeto inicial da padaria com Django"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/NOME-DO-REPOSITORIO.git
git push -u origin main
```
Substitua a URL pelo endereço real do seu repositório. Não envie `db.sqlite3`, senhas ou chaves secretas.

## Observações para entrega
- Tire capturas de tela reais do site em funcionamento, do cadastro/login, do carrinho, da confirmação de pedido e do painel administrativo.
- Explique no relatório o que cada tela demonstra.
- O arquivo `db.sqlite3` é criado localmente após as migrações.
- Antes de publicar em produção, configure `DEBUG=False`, uma `SECRET_KEY` segura, `ALLOWED_HOSTS`, HTTPS e um banco de dados apropriado.

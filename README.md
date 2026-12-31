# Sistema de Cadastros

Projeto de estudo feito com Python, Flask e SQLite. Simula um sistema real de cadastro de usuários.

## O que já faz

- Registro com nome, e-mail, senha e data de nascimento
- Validação dos dados no back-end (nome, e-mail, senha e data)
- E-mail único: não permite cadastros duplicados
- Senha guardada com hash
- Mensagem de erro em caixa vermelha na página

## Como rodar

1. Instale o Flask: `pip install flask`
2. Execute: `python app.py`
3. Abra no navegador: `http://127.0.0.1:5000/register`

O banco é criado ao rodar o app.py, caso queira ver  os dados bastar abri-lo no DB Browser

## O que falta fazer

- Tela de login
- Algumas mensagens simples de validação na tela como: "Usuário cadastrado com sucesso"
- Validação mais completa da data de nascimento
- Botão para mostrar e esconder a senha
- Erros separados por campo
- Funções mais complexas futuras

# API Sistema Escola

Esta é uma API REST desenvolvida para o gerenciamento de cursos e alunos de uma escola. O projeto foi construído utilizando o ecossistema Django e foca na facilidade de navegação entre os recursos cadastrados.

## Funcionalidades

* **Gerenciamento de Cursos**: Criação, leitura, atualização e exclusão de cursos (CRUD).
* **Gerenciamento de Alunos**: Criação, leitura, atualização e exclusão de alunos (CRUD).
* **Navegação por Hyperlinks**: Utilização de links dinâmicos e clicáveis para interligar os dados de alunos e cursos diretamente na interface da API.

## Tecnologias Utilizadas

* Python
* Django
* Django REST Framework
* SQLite (Banco de dados padrão)

## Como Executar o Projeto Localmente

Para rodar este projeto em sua máquina, siga os passos abaixo no terminal:

1. **Criar o ambiente virtual:**
   python -m venv venv

2. **Ativar o ambiente virtual (Windows):**
   .\venv\Scripts\Activate

3. **Instalar as dependências necessárias:**
   pip install django djangorestframework

4. **Executar as migrações do banco de dados:**
   python manage.py migrate

5. **Iniciar o servidor de desenvolvimento:**
   python manage.py runserver

Após iniciar o servidor, a API estará acessível no navegador através do endereço:
http://127.0.0.1:8000/api/

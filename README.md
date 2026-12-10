# Pet Shop - Agendamento de Serviços (Django)

## Como rodar

1. Abra o terminal dentro desta pasta (onde está o `manage.py`).
2. (Opcional, recomendado) crie um ambiente virtual:
   - Windows: `python -m venv venv` e depois `venv\Scripts\activate`
   - Linux/Mac: `python3 -m venv venv` e depois `source venv/bin/activate`
3. Instale o Django: `pip install -r requirements.txt`
4. Crie as tabelas do banco:
   - `python manage.py makemigrations agendamentos`
   - `python manage.py migrate`
5. Crie um usuário administrador: `python manage.py createsuperuser`
6. Rode o servidor: `python manage.py runserver`

## Como usar

1. Abra http://127.0.0.1:8000/admin/ e entre com o usuário criado.
2. Cadastre pelo menos 1 Cliente, 1 Pet (ligado ao cliente) e 1 Serviço.
3. Abra http://127.0.0.1:8000/novo/ e faça um agendamento.
4. Veja a lista em http://127.0.0.1:8000/
5. Tente agendar de novo no MESMO horário: o sistema recusa (horário ocupado).

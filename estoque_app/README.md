# Controle de Estoque — Python + Tkinter + SQLite

## Requisitos
- Python 3.10+ (https://www.python.org/downloads/)
- Sem dependências externas (Tkinter e SQLite são padrão do Python)

## Como rodar
```bash
python app.py
```
- No primeiro uso, o banco é criado e o usuário admin padrão é inserido:
  - **Usuário:** admin
  - **Senha:** admin

## Estrutura
- `app.py` — ponto de entrada
- `db.py` — conexão/DDL e seed
- `security.py` — PBKDF2 (hash de senha)
- `dao/` — acesso a dados (users, products, movements)
- `services/` — regras de negócio (auth, stock)
- `ui/` — telas Tkinter (login, dashboard, produtos, usuários)
- `schema.sql` — estrutura do banco

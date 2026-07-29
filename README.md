# Password Analyzer

Biblioteca Python para análise básica de segurança de senhas.

## Funcionalidades

A biblioteca verifica se uma senha possui:

- tamanho mínimo;
- letra maiúscula;
- letra minúscula;
- número;
- caractere especial;
- espaços.

## Requisitos

- Python 3.10 ou superior.

## Exemplo de uso

```python
from password_analyzer import (
    tem_numero,
    verificar_tamanho,
)

senha = "MinhaSenha123!"

print(verificar_tamanho(senha))
print(tem_numero(senha))
```

## Executar o projeto

No terminal, dentro da pasta principal:

```bash
python main.py
```

Caso o comando anterior não funcione:

```bash
py main.py
```

## Segurança

A biblioteca realiza toda a análise localmente.

Ela não salva, registra ou envia as senhas para serviços externos.
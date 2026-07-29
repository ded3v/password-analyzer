# Password Analyzer

Biblioteca Python para análise básica de segurança de senhas.

A biblioteca verifica diferentes características de uma senha, calcula uma
pontuação, classifica seu nível de segurança e apresenta sugestões de melhoria.

## Funcionalidades

A biblioteca verifica:

- quantidade de caracteres;
- tamanho mínimo de 8 caracteres;
- tamanho recomendado de 12 caracteres;
- presença de letra maiúscula;
- presença de letra minúscula;
- presença de número;
- presença de caractere especial;
- presença de espaços;
- pontuação de zero a cinco;
- classificação da senha;
- sugestões de melhoria.

## Requisitos

- Python 3.10 ou superior;
- não necessita de bibliotecas externas.

## Estrutura do projeto

```text
password-analyzer/
├── password_analyzer/
│   ├── __init__.py
│   ├── analyzer.py
│   └── constants.py
├── examples/
│   └── exemplo.py
├── tests/
│   └── test_analyzer.py
├── .gitignore
├── main.py
└── README.md
```

## Exemplo de utilização

```python
from password_analyzer import analisar_senha

resultado = analisar_senha("MinhaSenha123!")

print(resultado["pontuacao"])
print(resultado["classificacao"])
print(resultado["sugestoes"])
```

## Exemplo de resultado

```text
5
Muito forte
['A senha atende a todos os critérios analisados.']
```

## Executar a demonstração

Na pasta principal do projeto, execute:

```bash
python main.py
```

Caso necessário:

```bash
py main.py
```

## Executar os testes

```bash
python -m unittest discover -s tests -v
```

## Principais funções

### `analisar_senha(senha)`

Executa todas as verificações e retorna um dicionário com os resultados.

### `calcular_pontuacao(senha)`

Calcula uma pontuação entre zero e cinco.

### `classificar_senha(senha)`

Retorna uma das classificações:

- Muito fraca;
- Fraca;
- Média;
- Forte;
- Muito forte.

### `gerar_sugestoes(senha)`

Apresenta recomendações para melhorar a senha.

## Importante

A biblioteca faz apenas uma análise básica baseada em regras.

Uma senha classificada como forte não é necessariamente invulnerável. Evite
reutilizar senhas e nunca compartilhe credenciais.

## Segurança e privacidade

A análise é realizada localmente.

A biblioteca não:

- salva as senhas;
- registra as senhas em logs;
- envia dados pela internet;
- consulta serviços externos.

## Autor

André Chagas Assis Costa

DevOps — Turma 5
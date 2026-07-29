"""Funções para análise básica de segurança de senhas.""" 
from password_analyzer.constants import (
    CARACTERES_ESPECIAIS,
    TAMANHO_MINIMO,
)

def verificar_tamanho(senha: str) -> bool:
    """Verifica se a senha possui o tamanho mínimo exigido."""
    return len(senha) >= TAMANHO_MINIMO


def tem_maiuscula(senha: str) -> bool:
    """Verifica se a senha possui pelo menos uma letra maiúscula."""
    return any(caractere.isupper() for caractere in senha)


def tem_minuscula(senha: str) -> bool:
    """Verifica se a senha possui pelo menos uma letra minúscula."""
    return any(caractere.islower() for caractere in senha)


def tem_numero(senha: str) -> bool:
    """Verifica se a senha possui pelo menos um número."""
    return any(caractere.isdigit() for caractere in senha)


def tem_caractere_especial(senha: str) -> bool:
    """Verifica se a senha possui pelo menos um caractere especial."""
    return any(
        caractere in CARACTERES_ESPECIAIS
        for caractere in senha
    )


def tem_espaco(senha: str) -> bool:
    """Verifica se a senha possui espaços."""
    return any(caractere.isspace() for caractere in senha)
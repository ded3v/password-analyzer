"""Funções para análise básica de segurança de senhas."""

from password_analyzer.constants import (
    CARACTERES_ESPECIAIS,
    TAMANHO_MINIMO,
    TAMANHO_RECOMENDADO,
)


def verificar_tamanho(senha: str) -> bool:
    """Verifica se a senha possui o tamanho mínimo exigido."""
    return len(senha) >= TAMANHO_MINIMO


def tem_tamanho_recomendado(senha: str) -> bool:
    """Verifica se a senha possui o tamanho recomendado."""
    return len(senha) >= TAMANHO_RECOMENDADO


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
    """Verifica se a senha possui algum espaço."""
    return any(caractere.isspace() for caractere in senha)


def calcular_pontuacao(senha: str) -> int:
    """Calcula uma pontuação de zero a cinco para a senha."""
    pontuacao = 0

    if verificar_tamanho(senha):
        pontuacao += 1

    if tem_maiuscula(senha):
        pontuacao += 1

    if tem_minuscula(senha):
        pontuacao += 1

    if tem_numero(senha):
        pontuacao += 1

    if tem_caractere_especial(senha):
        pontuacao += 1

    return pontuacao


def classificar_senha(senha: str) -> str:
    """Classifica a senha de acordo com sua pontuação."""
    pontuacao = calcular_pontuacao(senha)

    if pontuacao <= 1:
        return "Muito fraca"

    if pontuacao == 2:
        return "Fraca"

    if pontuacao == 3:
        return "Média"

    if pontuacao == 4:
        return "Forte"

    return "Muito forte"


def gerar_sugestoes(senha: str) -> list[str]:
    """Gera sugestões para melhorar a segurança da senha."""
    sugestoes = []

    if not verificar_tamanho(senha):
        sugestoes.append(
            f"Use pelo menos {TAMANHO_MINIMO} caracteres."
        )
    elif not tem_tamanho_recomendado(senha):
        sugestoes.append(
            f"Para maior segurança, use {TAMANHO_RECOMENDADO} caracteres ou mais."
        )

    if not tem_maiuscula(senha):
        sugestoes.append("Adicione pelo menos uma letra maiúscula.")

    if not tem_minuscula(senha):
        sugestoes.append("Adicione pelo menos uma letra minúscula.")

    if not tem_numero(senha):
        sugestoes.append("Adicione pelo menos um número.")

    if not tem_caractere_especial(senha):
        sugestoes.append("Adicione pelo menos um caractere especial.")

    if tem_espaco(senha):
        sugestoes.append("Evite utilizar espaços na senha.")

    if not sugestoes:
        sugestoes.append("A senha atende a todos os critérios analisados.")

    return sugestoes


def analisar_senha(senha: str) -> dict:
    """Executa uma análise completa e retorna os resultados."""
    return {
        "tamanho": len(senha),
        "tamanho_minimo": verificar_tamanho(senha),
        "tamanho_recomendado": tem_tamanho_recomendado(senha),
        "tem_maiuscula": tem_maiuscula(senha),
        "tem_minuscula": tem_minuscula(senha),
        "tem_numero": tem_numero(senha),
        "tem_caractere_especial": tem_caractere_especial(senha),
        "tem_espaco": tem_espaco(senha),
        "pontuacao": calcular_pontuacao(senha),
        "classificacao": classificar_senha(senha),
        "sugestoes": gerar_sugestoes(senha),
    }
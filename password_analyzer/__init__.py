"""Biblioteca para análise básica de segurança de senhas."""

from password_analyzer.analyzer import (
    analisar_senha,
    calcular_pontuacao,
    classificar_senha,
    gerar_sugestoes,
    tem_caractere_especial,
    tem_espaco,
    tem_maiuscula,
    tem_minuscula,
    tem_numero,
    tem_tamanho_recomendado,
    verificar_tamanho,
)

__all__ = [
    "analisar_senha",
    "calcular_pontuacao",
    "classificar_senha",
    "gerar_sugestoes",
    "tem_caractere_especial",
    "tem_espaco",
    "tem_maiuscula",
    "tem_minuscula",
    "tem_numero",
    "tem_tamanho_recomendado",
    "verificar_tamanho",
]
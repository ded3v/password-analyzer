"""Biblioteca para análise básica de segurança de senhas."""

from password_analyzer.analyzer import (
    tem_caractere_especial,
    tem_espaco,
    tem_maiuscula,
    tem_minuscula,
    tem_numero,
    verificar_tamanho,
)

__all__ = [
    "verificar_tamanho",
    "tem_maiuscula",
    "tem_minuscula",
    "tem_numero",
    "tem_caractere_especial",
    "tem_espaco",
]
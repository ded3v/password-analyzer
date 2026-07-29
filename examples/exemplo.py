from password_analyzer import (
    tem_caractere_especial,
    tem_maiuscula,
    tem_numero,
    verificar_tamanho,
)


senha = "Exemplo123!"

print("Tamanho adequado:", verificar_tamanho(senha))
print("Possui maiúscula:", tem_maiuscula(senha))
print("Possui número:", tem_numero(senha))
print(
    "Possui caractere especial:",
    tem_caractere_especial(senha),
)
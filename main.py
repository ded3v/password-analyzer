from password_analyzer import (
    tem_caractere_especial,
    tem_espaco,
    tem_maiuscula,
    tem_minuscula,
    tem_numero,
    verificar_tamanho,
)


def main() -> None:
    senha = "MinhaSenha123!"

    print("Senha analisada:", senha)
    print("Tamanho mínimo:", verificar_tamanho(senha))
    print("Possui maiúscula:", tem_maiuscula(senha))
    print("Possui minúscula:", tem_minuscula(senha))
    print("Possui número:", tem_numero(senha))
    print(
        "Possui caractere especial:",
        tem_caractere_especial(senha),
    )
    print("Possui espaço:", tem_espaco(senha))


if __name__ == "__main__":
    main()
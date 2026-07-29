from password_analyzer import analisar_senha


def mostrar_status(valor: bool) -> str:
    """Transforma um valor booleano em um texto mais amigável."""
    return "OK" if valor else "Não atende"


def main() -> None:
    print("=" * 40)
    print("       ANALISADOR DE SENHAS")
    print("=" * 40)

    senha = input("Digite a senha que deseja analisar: ")

    resultado = analisar_senha(senha)

    print("\nResultado da análise")
    print("-" * 40)
    print(f"Quantidade de caracteres: {resultado['tamanho']}")
    print(
        "Tamanho mínimo:",
        mostrar_status(resultado["tamanho_minimo"]),
    )
    print(
        "Tamanho recomendado:",
        mostrar_status(resultado["tamanho_recomendado"]),
    )
    print(
        "Letra maiúscula:",
        mostrar_status(resultado["tem_maiuscula"]),
    )
    print(
        "Letra minúscula:",
        mostrar_status(resultado["tem_minuscula"]),
    )
    print(
        "Número:",
        mostrar_status(resultado["tem_numero"]),
    )
    print(
        "Caractere especial:",
        mostrar_status(resultado["tem_caractere_especial"]),
    )

    if resultado["tem_espaco"]:
        print("Espaços: A senha possui espaços")
    else:
        print("Espaços: Não possui")

    print("-" * 40)
    print(f"Pontuação: {resultado['pontuacao']} de 5")
    print(f"Classificação: {resultado['classificacao']}")

    print("\nSugestões:")

    for sugestao in resultado["sugestoes"]:
        print(f"- {sugestao}")


if __name__ == "__main__":
    main()
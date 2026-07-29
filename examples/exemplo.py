from password_analyzer import analisar_senha


senha = "Exemplo123!"

resultado = analisar_senha(senha)

print("Pontuação:", resultado["pontuacao"])
print("Classificação:", resultado["classificacao"])

print("Sugestões:")

for sugestao in resultado["sugestoes"]:
    print("-", sugestao)
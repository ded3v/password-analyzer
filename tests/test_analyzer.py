import unittest

from password_analyzer import (
    analisar_senha,
    calcular_pontuacao,
    classificar_senha,
    tem_caractere_especial,
    tem_espaco,
    tem_maiuscula,
    tem_minuscula,
    tem_numero,
    verificar_tamanho,
)


class TestPasswordAnalyzer(unittest.TestCase):
    def test_verificar_tamanho_valido(self) -> None:
        self.assertTrue(verificar_tamanho("Senha123"))

    def test_verificar_tamanho_invalido(self) -> None:
        self.assertFalse(verificar_tamanho("abc"))

    def test_tem_maiuscula(self) -> None:
        self.assertTrue(tem_maiuscula("Senha"))
        self.assertFalse(tem_maiuscula("senha"))

    def test_tem_minuscula(self) -> None:
        self.assertTrue(tem_minuscula("Senha"))
        self.assertFalse(tem_minuscula("SENHA"))

    def test_tem_numero(self) -> None:
        self.assertTrue(tem_numero("Senha123"))
        self.assertFalse(tem_numero("Senha"))

    def test_tem_caractere_especial(self) -> None:
        self.assertTrue(tem_caractere_especial("Senha!"))
        self.assertFalse(tem_caractere_especial("Senha"))

    def test_tem_espaco(self) -> None:
        self.assertTrue(tem_espaco("Minha senha"))
        self.assertFalse(tem_espaco("MinhaSenha"))

    def test_pontuacao_maxima(self) -> None:
        self.assertEqual(calcular_pontuacao("MinhaSenha123!"), 5)

    def test_classificacao_muito_forte(self) -> None:
        self.assertEqual(
            classificar_senha("MinhaSenha123!"),
            "Muito forte",
        )

    def test_analise_completa(self) -> None:
        resultado = analisar_senha("MinhaSenha123!")

        self.assertEqual(resultado["pontuacao"], 5)
        self.assertEqual(resultado["classificacao"], "Muito forte")
        self.assertTrue(resultado["tamanho_minimo"])
        self.assertFalse(resultado["tem_espaco"])


if __name__ == "__main__":
    unittest.main()
"""Testes do assistente. Rode com: python -m unittest discover -s tests"""

import unittest

from src.assistente import Assistente, carregar_base, normalizar, tokenizar
from src.avaliar import avaliar


class TestBaseDeConhecimento(unittest.TestCase):
    def test_base_tem_documentos_completos(self):
        documentos = carregar_base()
        self.assertGreaterEqual(len(documentos), 15)
        for documento in documentos:
            self.assertTrue(documento.id)
            self.assertTrue(documento.titulo)
            self.assertTrue(documento.palavras_chave)
            self.assertTrue(documento.resposta)
            self.assertTrue(documento.proximo_passo)

    def test_ids_sao_unicos(self):
        ids = [doc.id for doc in carregar_base()]
        self.assertEqual(len(ids), len(set(ids)))


class TestNormalizacao(unittest.TestCase):
    def test_remove_acentos_e_caixa(self):
        self.assertEqual(normalizar("Currículo JÚNIOR"), "curriculo junior")

    def test_tokenizar_remove_palavras_vazias(self):
        self.assertEqual(tokenizar("Como monto meu currículo?"), ["monto", "curriculo"])


class TestRespostas(unittest.TestCase):
    def setUp(self):
        self.assistente = Assistente(usar_modelo=False)

    def test_pergunta_sobre_curriculo(self):
        resposta = self.assistente.responder("Como deixo meu currículo bom?")
        self.assertTrue(resposta.encontrou)
        self.assertEqual(resposta.fonte_id, "curriculo-junior")
        self.assertIn("Próximo passo:", resposta.texto)

    def test_pergunta_sobre_sql_sem_acento(self):
        resposta = self.assistente.responder("preciso aprender sql e join")
        self.assertEqual(resposta.fonte_id, "sql")

    def test_fora_de_escopo_admite_que_nao_sabe(self):
        resposta = self.assistente.responder("Qual a previsão do tempo amanhã?")
        self.assertFalse(resposta.encontrou)
        self.assertIsNone(resposta.fonte_id)
        self.assertIn("Não tenho informação suficiente", resposta.texto)

    def test_pergunta_vazia_nao_inventa(self):
        resposta = self.assistente.responder("")
        self.assertFalse(resposta.encontrou)


class TestAvaliacao(unittest.TestCase):
    def test_avaliacao_completa(self):
        resultado = avaliar()
        self.assertEqual(resultado["total_perguntas"], 25)
        self.assertGreaterEqual(resultado["acuracia_geral"], 0.9)


if __name__ == "__main__":
    unittest.main()

import unittest
from contextlib import redirect_stdout
from io import StringIO

from exercice1_document import Document
from exercice2_contrat import Contrat
from exercice3_taches import Tâche


class TestMixins(unittest.TestCase):
    def setUp(self):
        silence = redirect_stdout(StringIO())
        silence.__enter__()
        self.addCleanup(silence.__exit__, None, None, None)

    def test_document_sans_titre(self):
        with self.assertRaises(ValueError):
            Document("", "x").sauvegarder()

    def test_contrat_json(self):
        c = Contrat(1, "Initial")
        c.modifier("Révisé")
        self.assertEqual(Contrat.from_json(c.to_json()).description, "Révisé")
        self.assertEqual(c.historique[0][1]["description"], "Initial")

    def test_historique_tache(self):
        t = Tâche("T", "a")
        t.mettre_a_jour("b")
        t.mettre_a_jour("b")
        self.assertEqual([v for _, v in t.historique], ["a"])

    def test_titre_obligatoire(self):
        t = Tâche("T")
        for titre in ("", "  ", None):
            with self.assertRaises(ValueError):
                t.renommer(titre)
        self.assertEqual(t.titre, "T")


if __name__ == "__main__":
    unittest.main()

"""Exercice 1 : mixins d'horodatage, validation, sérialisation et historique."""
import json
from abc import ABC, abstractmethod
from datetime import datetime


class Horodatable:
    def horodatage(self):
        print(f"[LOG] Action à {datetime.now()}")


class Validable(ABC):
    @property
    @abstractmethod
    def champs_obligatoires(self):
        """Chaque classe indique les champs à vérifier."""

    def valider(self):
        for champ in self.champs_obligatoires:
            if not getattr(self, champ, None):
                raise ValueError(f"{champ.capitalize()} manquant")
        print("Validation OK")


class Serializable:
    def to_json(self):
        publics = {k: v for k, v in vars(self).items() if not k.startswith("_")}
        return json.dumps(publics, ensure_ascii=False)


class Historisable:
    @property
    def historique(self):
        return list(getattr(self, "_historique", []))

    def historiser(self, action):
        if not hasattr(self, "_historique"):
            self._historique = []
        self._historique.append((datetime.now(), action))


class Document(Horodatable, Validable, Serializable, Historisable):
    champs_obligatoires = ("titre",)

    def __init__(self, titre, contenu):
        self.titre = titre
        self.contenu = contenu

    def sauvegarder(self):
        self.horodatage()
        self.valider()
        self.historiser("sauvegarde")
        print(f"Document '{self.titre}' sauvegardé.")


if __name__ == "__main__":
    doc = Document("Rapport", "Contenu important")
    doc.sauvegarder()

    print("\n--- Extensions ---")
    print(doc.to_json())
    for date, action in doc.historique:
        print(f"{date:%H:%M:%S} {action}")

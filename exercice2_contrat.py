"""Exercice 2 : mixins appliqués à plusieurs classes métiers."""
import csv
import io
import json
import xml.etree.ElementTree as ET
from datetime import datetime


class Serializable:
    def to_dict(self):
        # L'historique contient des datetime, non convertibles en JSON : on l'exclut
        return {k: v for k, v in vars(self).items()
                if not k.startswith("_") and k != "historique"}

    def to_json(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)

    @classmethod
    def from_json(cls, json_str):
        return cls(**json.loads(json_str))


class ExportCSV:
    def to_csv(self):
        sortie = io.StringIO()
        donnees = self.to_dict()
        writer = csv.DictWriter(sortie, fieldnames=donnees, delimiter=";", lineterminator="\n")
        writer.writeheader()
        writer.writerow(donnees)
        return sortie.getvalue()


class ExportXML:
    def to_xml(self):
        racine = ET.Element(type(self).__name__)
        for cle, valeur in self.to_dict().items():
            ET.SubElement(racine, cle).text = str(valeur)
        return ET.tostring(racine, encoding="unicode")


class Historisable:
    def __init__(self):
        self.historique = []

    def enregistrer_etat(self):
        etat = {k: v for k, v in vars(self).items()
                if not k.startswith("_") and k != "historique"}
        self.historique.append((datetime.now(), etat))


class Journalisable:
    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")


class Horodatable:
    modifie_le = property(lambda self: getattr(self, "_modifie_le", None))

    def horodater(self):
        self._modifie_le = datetime.now()


class Metier(Serializable, ExportCSV, ExportXML, Historisable, Journalisable, Horodatable):
    """Regroupe les mixins communs aux classes métiers."""


class Contrat(Metier):
    def __init__(self, id, description):
        Historisable.__init__(self)
        self.id = id
        self.description = description

    def modifier(self, nouvelle_desc):
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat()
        self.description = nouvelle_desc
        self.horodater()


class Commande(Metier):
    def __init__(self, id, montant):
        Historisable.__init__(self)
        self.id = id
        self.montant = montant


class Client(Metier):
    def __init__(self, id, nom):
        Historisable.__init__(self)
        self.id = id
        self.nom = nom


if __name__ == "__main__":
    c = Contrat(1, "Initial")
    c.modifier("Révisé")
    print(c.to_json())

    print("\n--- Extensions ---")
    print("Ancien état :", c.historique[0][1])
    print("Modifié le :", c.modifie_le)
    print(c.to_csv(), end="")
    print(Commande(2, 450.0).to_xml())
    print(Client.from_json('{"id": 3, "nom": "Sara"}').to_json())

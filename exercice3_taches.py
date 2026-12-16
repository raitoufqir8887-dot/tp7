"""Exercice 3 : gestion de tâches composée à partir de mixins."""
from datetime import datetime


class ValidationMixin:
    """Garantit que le titre est toujours renseigné."""

    @property
    def titre(self):
        return self._titre

    def _definir_titre(self, titre):
        if not isinstance(titre, str) or not titre.strip():
            raise ValueError("Le titre est obligatoire.")
        self._titre = titre.strip()


class HistoriqueMixin:
    """Conserve chaque ancienne version de la description."""

    @property
    def description(self):
        return self._description

    def _definir_description(self, description):
        if not hasattr(self, "_versions"):
            self._versions = []
        else:
            # Les chaînes sont immuables : le module copy n'est pas nécessaire
            self._versions.append((datetime.now(), self._description))
        self._description = description

    @property
    def historique(self):
        return list(self._versions)

    def afficher_historique(self):
        if not self._versions:
            print("Aucune ancienne version.")
        for numero, (date, texte) in enumerate(self._versions, 1):
            print(f"Version {numero} (remplacée le {date:%d/%m/%Y à %H:%M:%S}) : {texte}")


class JournalisationMixin:
    def journaliser(self, action):
        print(f"[Journal] {datetime.now():%d/%m/%Y %H:%M:%S} - {action}")


class Tâche(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre, description=""):
        self._definir_titre(titre)
        self._definir_description(description)
        self.date_creation = datetime.now()
        self.journaliser(f"Création de la tâche '{self.titre}'")

    def mettre_a_jour(self, description):
        if description == self.description:
            return  # rien n'a changé
        self._definir_description(description)
        self.journaliser(f"Mise à jour de la tâche '{self.titre}'")

    def renommer(self, titre):
        ancien = self.titre
        self._definir_titre(titre)
        self.journaliser(f"Tâche '{ancien}' renommée en '{self.titre}'")


if __name__ == "__main__":
    t = Tâche("Préparer le rapport", "Rassembler les chiffres")
    t.mettre_a_jour("Rédiger l'introduction")
    t.mettre_a_jour("Relire et envoyer")
    t.afficher_historique()
    try:
        Tâche("   ")
    except ValueError as e:
        print("Erreur :", e)

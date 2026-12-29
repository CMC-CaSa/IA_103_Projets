"""Support stagiaire 002 : gérer les erreurs et écrire des logs

Objectif  : un programme qui dit clairement ce qui ne va pas.
Prérequis : support 001.
Lancer    : python support_stagiaire_002_erreurs_et_logs.py

POURQUOI
--------
On trouve dans l'organisation une vingtaine de blocs « except » suivis de « pass ».
L'erreur disparaît, le programme continue, et le résultat peut être faux sans que
personne le sache.

ARCHITECTURE : que faire d'une erreur ?
---------------------------------------

                     une erreur arrive
                             |
         +-------------------+--------------------+
         |                   |                    |
    PASSAGÈRE           UNE DONNÉE           LE PROGRAMME
    (réseau, API)       EST MAUVAISE         NE PEUT PAS CONTINUER
         |                   |                    |
    réessayer,          la mettre de         s'arrêter avec un
    en attendant        côté + log WARNING   message clair
    de plus en plus

Niveaux de log : DEBUG < INFO < WARNING < ERROR < CRITICAL
"""

from __future__ import annotations

import logging
import time
from typing import Callable

logger = logging.getLogger("paiements")

LIGNES = ["100", "250", "abc", "50", "-30"]  # deux lignes sont mauvaises


# ── AVANT : l'erreur est cachée ─────────────────────────────────────────────
def total_silencieux(lignes: list[str]) -> float:
    total = 0.0
    for ligne in lignes:
        try:
            total += float(ligne)
        except Exception:
            pass  # « abc » disparaît, et -30 est accepté : le total est faux
    return total


# ── APRÈS : chaque problème est visible ─────────────────────────────────────
class MontantInvalide(ValueError):
    """Une erreur avec un nom métier se comprend sans lire le code."""


def lire_montant(texte: str) -> float:
    try:
        montant = float(texte)
    except ValueError as erreur:  # on attrape l'erreur PRÉCISE, jamais « Exception » par habitude
        raise MontantInvalide(f"« {texte} » n'est pas un nombre") from erreur
    if montant < 0:
        raise MontantInvalide(f"montant négatif : {montant}")
    return montant


def total_controle(lignes: list[str]) -> tuple[float, list[str]]:
    """Renvoie le total ET les lignes rejetées : rien n'est perdu en silence."""
    total, rejets = 0.0, []
    for numero, ligne in enumerate(lignes, start=1):
        try:
            total += lire_montant(ligne)
        except MontantInvalide as erreur:
            logger.warning("ligne %d rejetée : %s", numero, erreur)
            rejets.append(ligne)
    return total, rejets


def avec_reprise(action: Callable[[], str], essais: int = 3, attente: float = 0.1) -> str:
    """Réessaie une action après une erreur PASSAGÈRE, en doublant l'attente à chaque fois."""
    for essai in range(1, essais + 1):
        try:
            return action()
        except ConnectionError as erreur:
            if essai == essais:
                raise  # dernier essai : on laisse l'erreur remonter, on ne la cache pas
            logger.warning("essai %d/%d échoué (%s), nouvel essai dans %.1f s", essai, essais, erreur, attente)
            time.sleep(attente)
            attente *= 2
    raise ValueError("essais doit valoir au moins 1")


class ApiInstable:
    """Fausse API : échoue deux fois, puis répond."""

    def __init__(self) -> None:
        self.appels = 0

    def appeler(self) -> str:
        self.appels += 1
        if self.appels < 3:
            raise ConnectionError("serveur occupé")
        return "réponse reçue"


# ── EXERCICE ────────────────────────────────────────────────────────────────
def lire_age(texte: str) -> int:
    """À TOI : convertit le texte en entier.

    Lève ValueError, avec un message clair, si ce n'est pas un entier ou si l'âge
    n'est pas entre 0 et 120.
    """
    raise NotImplementedError


def verifier_exercice() -> None:
    try:
        assert lire_age("25") == 25, "lire_age('25') doit renvoyer 25"
        for mauvais in ("-1", "200", "vingt"):
            try:
                lire_age(mauvais)
            except ValueError:
                continue
            raise AssertionError(f"« {mauvais} » doit lever ValueError")
        print("Exercice : réussi !")
    except NotImplementedError:
        print("Exercice : à faire. Complète lire_age().")
    except AssertionError as erreur:
        print(f"Exercice : pas encore. {erreur}")


def main() -> None:
    # En entreprise, les logs ont une date et un niveau, et partent dans un fichier ou un outil.
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)-7s %(name)s : %(message)s")

    print(f"Version silencieuse : total = {total_silencieux(LIGNES)}  (faux, et rien ne le signale)")
    total, rejets = total_controle(LIGNES)
    print(f"Version contrôlée   : total = {total}, lignes à corriger = {rejets}")
    assert (total, rejets) == (400.0, ["abc", "-30"])

    print("Appel d'une API instable :", avec_reprise(ApiInstable().appeler))
    print()
    verifier_exercice()


if __name__ == "__main__":
    main()

# À RETENIR
#   1. Jamais « except: pass ». Attrape l'erreur précise que tu sais traiter.
#   2. print() sert à parler à l'utilisateur, logging à comprendre une panne.
#   3. Ne mets jamais de mot de passe ni de clé dans un log.
# EN ENTRETIEN : « Ton script tourne la nuit et échoue : comment le découvres-tu ? »

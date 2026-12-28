"""Support stagiaire 001 : du notebook au script professionnel

Objectif  : transformer un code « qui marche chez moi » en programme réutilisable.
Prérequis : variables, listes, boucles.
Lancer    : python support_stagiaire_001_du_notebook_au_script.py

POURQUOI
--------
Beaucoup de notebooks de l'organisation n'ont aucune fonction, et leurs chemins
(/content/..., C:\\Users\\...) n'existent que sur un seul ordinateur. Un collègue
ne peut ni les lancer, ni les tester, ni réutiliser un morceau.

ARCHITECTURE : séparer entrée, calcul et sortie
-----------------------------------------------

    ventes.csv --> [ lire_ventes ] --> [ total_par_ville ] --> [ afficher ]
                       ENTRÉE               CALCUL               SORTIE
                    (fichier, API)     (aucun fichier,       (écran, fichier,
                                        aucun print)           graphique)

    main() relie les trois blocs.

Le CALCUL ne lit rien et n'affiche rien : on peut donc le tester en une ligne, et
le garder si demain les ventes viennent d'une base de données.
"""

from __future__ import annotations  # accepte les types modernes sur Python 3.8+

import argparse
import csv
import tempfile
from dataclasses import dataclass
from pathlib import Path

# ── AVANT : le style « notebook » ───────────────────────────────────────────
# f = open("/content/ventes.csv")            chemin d'un seul ordinateur
# t = 0                                      nom qui ne dit rien
# for l in f.readlines()[1:]:
#     t = t + float(l.split(",")[2])         que contient la colonne 2 ?
# print(t)                                   résultat impossible à réutiliser


# ── APRÈS ───────────────────────────────────────────────────────────────────
@dataclass(frozen=True)
class Vente:
    """Une ligne du fichier. vente.montant est plus clair que ligne[2]."""

    ville: str
    produit: str
    montant: float


def lire_ventes(chemin: Path) -> list[Vente]:
    """ENTRÉE : lit le CSV et convertit chaque ligne en Vente."""
    with chemin.open(encoding="utf-8", newline="") as fichier:  # with ferme le fichier, même en cas d'erreur
        return [
            Vente(ligne["ville"], ligne["produit"], float(ligne["montant"]))
            for ligne in csv.DictReader(fichier)
        ]


def total_par_ville(ventes: list[Vente]) -> dict[str, float]:
    """CALCUL : additionne les montants de chaque ville."""
    totaux: dict[str, float] = {}
    for vente in ventes:
        totaux[vente.ville] = totaux.get(vente.ville, 0) + vente.montant
    return totaux


def afficher(totaux: dict[str, float]) -> None:
    """SORTIE : du plus grand total au plus petit."""
    for ville, total in sorted(totaux.items(), key=lambda paire: paire[1], reverse=True):
        print(f"  {ville:<12} {total:>8.2f} DH")


def creer_exemple(dossier: Path) -> Path:
    """Crée un petit fichier pour que ce support marche partout, sans téléchargement."""
    chemin = dossier / "ventes.csv"  # pathlib : marche sous Windows, Mac et Linux
    chemin.write_text(
        "ville,produit,montant\nCasablanca,clavier,250\nRabat,souris,90\nCasablanca,écran,1200\n",
        encoding="utf-8",
    )
    return chemin


# ── EXERCICE ────────────────────────────────────────────────────────────────
def panier_moyen(ventes: list[Vente]) -> float:
    """À TOI : renvoie le montant moyen d'une vente, et 0.0 si la liste est vide.

    Indice : que se passe-t-il quand on divise par len([]) ?
    """
    raise NotImplementedError


def verifier_exercice() -> None:
    ventes = [Vente("Fès", "a", 10), Vente("Fès", "b", 20)]
    try:
        assert panier_moyen(ventes) == 15, "la moyenne de 10 et 20 est 15"
        assert panier_moyen([]) == 0.0, "une liste vide doit donner 0.0"
        print("Exercice : réussi !")
    except NotImplementedError:
        print("Exercice : à faire. Complète panier_moyen().")
    except (AssertionError, ZeroDivisionError) as erreur:
        print(f"Exercice : pas encore. {erreur}")


def main() -> None:
    # Le chemin est un paramètre du programme, pas une ligne à modifier dans le code :
    #   python support_stagiaire_001_du_notebook_au_script.py --fichier mes_ventes.csv
    parser = argparse.ArgumentParser(description="Total des ventes par ville")
    parser.add_argument("--fichier", type=Path, help="CSV avec les colonnes ville, produit, montant")
    options = parser.parse_args()

    with tempfile.TemporaryDirectory() as dossier:
        ventes = lire_ventes(options.fichier or creer_exemple(Path(dossier)))

    print("Total par ville :")
    afficher(total_par_ville(ventes))
    print()
    verifier_exercice()


# Ce bloc ne s'exécute que si on LANCE le fichier. Si un autre fichier l'IMPORTE pour
# réutiliser total_par_ville(), rien ne démarre tout seul.
if __name__ == "__main__":
    main()

# À RETENIR
#   1. Une fonction = une tâche, avec un nom qui la décrit.
#   2. Entrée, calcul et sortie sont séparés.
#   3. Aucun chemin personnel dans le code : pathlib et des paramètres.
# EN ENTRETIEN : « Comment rendrais-tu ce notebook utilisable par une équipe ? »

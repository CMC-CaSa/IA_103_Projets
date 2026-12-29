"""Support stagiaire 003 : tester son code

Objectif  : prouver que le code marche, et le savoir tout de suite s'il casse.
Prérequis : support 001.
Lancer    : python support_stagiaire_003_tests.py
Ou, comme en entreprise : pip install pytest
                          python -m pytest support_stagiaire_003_tests.py

POURQUOI
--------
Une application de l'organisation affichait des scores de 9000 % : une valeur déjà
en pourcentage était encore multipliée par 100. Un test de deux lignes l'aurait vu.

ARCHITECTURE : la pyramide des tests
------------------------------------

              /\\
             /  \\        quelques tests complets (navigateur, vraie base)   lents
            /----\\
           /      \\      des tests entre plusieurs modules
          /--------\\
         /          \\    beaucoup de tests de fonctions                     rapides
        /____________\\   <- on commence ici

Un test suit toujours 3 étapes : PRÉPARER, AGIR, VÉRIFIER.
"""

from __future__ import annotations


def score_bugge(trouvees: int, demandees: int) -> float:
    pourcentage = trouvees / demandees * 100
    return pourcentage * 100  # le bug : multiplié deux fois


def score(trouvees: int, demandees: int) -> float:
    """Pourcentage de compétences trouvées, entre 0 et 100."""
    if demandees <= 0:
        raise ValueError("il faut au moins une compétence demandée")
    if not 0 <= trouvees <= demandees:
        raise ValueError("trouvees doit être entre 0 et demandees")
    return trouvees / demandees * 100


# ── LES TESTS : un nom qui décrit la règle, une seule idée par test ─────────
def test_cas_normal() -> None:
    trouvees, demandees = 3, 4  # PRÉPARER
    resultat = score(trouvees, demandees)  # AGIR
    assert resultat == 75  # VÉRIFIER


def test_le_score_reste_entre_0_et_100() -> None:
    """Les bugs se cachent aux limites : rien, tout, et une seule valeur."""
    assert score(0, 5) == 0
    assert score(5, 5) == 100
    assert score(1, 1) == 100


def test_les_valeurs_impossibles_sont_refusees() -> None:
    # Avec pytest, on écrirait : with pytest.raises(ValueError): score(1, 0)
    for trouvees, demandees in [(1, 0), (6, 5), (-1, 5)]:
        try:
            score(trouvees, demandees)
        except ValueError:
            continue
        raise AssertionError(f"score({trouvees}, {demandees}) aurait dû être refusé")


# ── EXERCICE ────────────────────────────────────────────────────────────────
def mention(note: float) -> str:
    """À TOI : « Très bien » dès 16, « Bien » dès 14, « Assez bien » dès 12,
    « Passable » dès 10, sinon « Insuffisant ». Hors de 0 à 20 : ValueError.

    Méthode TDD : lis d'abord les cas attendus ci-dessous, puis écris le code.
    """
    raise NotImplementedError


CAS_ATTENDUS = {
    20: "Très bien", 16: "Très bien", 15.99: "Bien", 14: "Bien", 12: "Assez bien",
    10: "Passable", 9.99: "Insuffisant", 0: "Insuffisant",
}


def verifier_exercice() -> None:
    try:
        for note, attendu in CAS_ATTENDUS.items():
            assert mention(note) == attendu, f"mention({note}) doit donner « {attendu} »"
        for impossible in (-1, 21):
            try:
                mention(impossible)
            except ValueError:
                continue
            raise AssertionError(f"mention({impossible}) doit lever ValueError")
        print("Exercice : réussi !")
    except NotImplementedError:
        print("Exercice : à faire. Complète mention().")
    except AssertionError as erreur:
        print(f"Exercice : pas encore. {erreur}")


def main() -> None:
    print(f"Avec le bug : score_bugge(3, 4) = {score_bugge(3, 4):.0f} %")
    print(f"Corrigé     : score(3, 4)       = {score(3, 4):.0f} %\n")

    # Ce que fait pytest, en miniature : trouver les fonctions test_* et les lancer.
    for nom, fonction in list(globals().items()):
        if nom.startswith("test_"):
            fonction()
            print(f"  OK  {nom}")
    print()
    verifier_exercice()


if __name__ == "__main__":
    main()

# À RETENIR
#   1. Teste les limites : vide, zéro, un seul élément, valeur impossible.
#   2. Tu trouves un bug ? Écris d'abord le test qui échoue, puis corrige.
#   3. Un test qui ne peut pas échouer ne sert à rien : casse le code pour vérifier.
# EN ENTRETIEN : « Comment sais-tu que ta correction n'a rien cassé ? »

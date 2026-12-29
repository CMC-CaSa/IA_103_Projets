"""Support stagiaire 004 : que vérifier avant d'envoyer son code sur GitHub ?

Objectif  : ne jamais publier un secret, une donnée personnelle ou un fichier énorme.
Prérequis : supports 001 et 002, bases de Git.
Lancer    : python support_stagiaire_004_avant_de_publier.py
Sur ton projet : python support_stagiaire_004_avant_de_publier.py --dossier chemin/du/projet

POURQUOI
--------
Une clé d'API, un fichier de données personnelles ou des centaines de Mo d'entraînement
partent vite dans un « git add . ». Supprimer le fichier ensuite ne suffit pas : Git garde
les anciennes versions, et toute personne qui a accès au dépôt peut les relire.

ARCHITECTURE : le trajet du code dans une équipe
------------------------------------------------

    ton PC                                    GitHub
    ------                                    ------
    modifier --> git add --> git commit --> git push --> pull request --> main
                    ^                                        |
                    |                                   relecture par un
              CE CONTRÔLE                               collègue + tests

    Un secret publié ? 1) le RÉVOQUER tout de suite  2) seulement ensuite, nettoyer.
"""

from __future__ import annotations

import argparse
import re
import tempfile
from pathlib import Path

TAILLE_MAX_MO = 10
DOSSIERS_IGNORES = {".git", ".venv", "venv", "node_modules", "__pycache__"}
EXTENSIONS_TEXTE = {".py", ".ipynb", ".js", ".json", ".yml", ".yaml", ".md", ".txt", ".toml", ".ini", ".cfg"}

# nom de variable sensible, puis = ou :, puis une valeur entre guillemets d'au moins 12 caractères
SECRET = re.compile(
    r"""(api[_-]?key|secret|token|password|mot_de_passe)\w*["']?\s*[:=]\s*["'][^"'\s]{12,}["']""",
    re.IGNORECASE,
)


def fichiers_du_projet(dossier: Path) -> list[Path]:
    return sorted(
        chemin for chemin in dossier.rglob("*")
        if chemin.is_file() and not DOSSIERS_IGNORES & set(chemin.relative_to(dossier).parts)
    )


def controler(dossier: Path) -> list[str]:
    """Renvoie la liste des problèmes trouvés. Elle ne contient JAMAIS la valeur du secret."""
    problemes = []
    for chemin in fichiers_du_projet(dossier):
        nom = chemin.relative_to(dossier).as_posix()
        if chemin.name == ".env":
            problemes.append(f"{nom} : fichier de secrets, à mettre dans .gitignore")
            continue
        if chemin.stat().st_size > TAILLE_MAX_MO * 1024 * 1024:
            problemes.append(f"{nom} : plus de {TAILLE_MAX_MO} Mo, à héberger ailleurs (Hugging Face, Drive)")
            continue
        if chemin.suffix.lower() in EXTENSIONS_TEXTE:
            lignes = chemin.read_text(encoding="utf-8", errors="replace").splitlines()
            for numero, ligne in enumerate(lignes, start=1):
                if SECRET.search(ligne):
                    problemes.append(f"{nom}, ligne {numero} : un secret semble écrit dans le code")
    return problemes


def creer_projet_exemple(dossier: Path) -> None:
    fausse_cle = "x" * 20  # une fausse valeur, évidemment
    (dossier / "app.py").write_text(f'API_KEY = "{fausse_cle}"\nprint("bonjour")\n', encoding="utf-8")
    (dossier / "bon_exemple.py").write_text(
        'import os\n\nAPI_KEY = os.environ["API_KEY"]  # la valeur reste hors du code\n', encoding="utf-8"
    )
    (dossier / ".env").write_text(f"API_KEY={fausse_cle}\n", encoding="utf-8")


# ── EXERCICE ────────────────────────────────────────────────────────────────
def contient_email(texte: str) -> bool:
    """À TOI : True si le texte contient une adresse e-mail (une donnée personnelle).

    Indice : re.search(), avec des caractères, un @, un domaine, un point, une extension.
    """
    raise NotImplementedError


def verifier_exercice() -> None:
    try:
        assert contient_email("contact : prenom.nom@exemple.ma"), "cette adresse doit être trouvée"
        assert not contient_email("le prix est de 20 dh"), "aucune adresse ici"
        assert not contient_email("@dataclass"), "un décorateur Python n'est pas un e-mail"
        print("Exercice : réussi !")
    except NotImplementedError:
        print("Exercice : à faire. Complète contient_email().")
    except AssertionError as erreur:
        print(f"Exercice : pas encore. {erreur}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Contrôle un projet avant publication")
    parser.add_argument("--dossier", type=Path, help="dossier du projet à contrôler")
    options = parser.parse_args()

    if options.dossier:
        problemes = controler(options.dossier)
    else:
        with tempfile.TemporaryDirectory() as temporaire:
            creer_projet_exemple(Path(temporaire))
            problemes = controler(Path(temporaire))
        print("Contrôle d'un projet d'exemple :")
        assert len(problemes) == 2

    print("\n".join(f"  - {probleme}" for probleme in problemes) or "  Aucun problème trouvé.")
    print()
    verifier_exercice()


if __name__ == "__main__":
    main()

# À RETENIR
#   1. Les secrets vont dans .env, et .env va dans .gitignore. On publie un .env.example vide.
#   2. Photos, noms, e-mails, CV : ce sont des données personnelles, jamais dans un dépôt public.
#   3. Ce petit contrôle ne voit pas tout. En entreprise on ajoute un outil comme gitleaks.
# EN ENTRETIEN : « Tu viens de pousser une clé d'API par erreur. Que fais-tu en premier ? »

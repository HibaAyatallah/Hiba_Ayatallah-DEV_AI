"""Découpage de Markdown par section et par nombre de mots."""
import os
import re

MOTS_MAX = 150
CHEVAUCHEMENT = 20


def nettoyer(texte: str) -> str:
    if os.getenv("RAG_NETTOYER", "1") == "0":
        return texte
    return re.sub(r"<!--.*?-->", "", texte, flags=re.S)


def decouper(texte: str) -> list[tuple[str, str]]:
    section = "Introduction"
    blocs = []
    mots: list[str] = []
    dans_code = False

    def ajouter() -> None:
        limite = max(1, MOTS_MAX - len(section.split()))
        pas = max(1, limite - CHEVAUCHEMENT)
        for i in range(0, len(mots), pas):
            blocs.append((section, f"{section}\n" + " ".join(mots[i:i + limite])))
            if i + limite >= len(mots):
                break

    for ligne in nettoyer(texte).splitlines():
        if ligne.strip().startswith("```"):
            dans_code = not dans_code
        titre = None if dans_code else re.match(r"^#{1,3}\s+(.+)", ligne)
        if titre:
            ajouter()
            section = titre.group(1).strip()
            mots = []
        else:
            mots.extend(ligne.split())
    ajouter()
    return blocs

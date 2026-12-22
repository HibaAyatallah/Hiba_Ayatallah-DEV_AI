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

    def ajouter() -> None:
        for i in range(0, len(mots), MOTS_MAX - CHEVAUCHEMENT):
            blocs.append((section, " ".join(mots[i:i + MOTS_MAX])))
            if i + MOTS_MAX >= len(mots):
                break

    for ligne in nettoyer(texte).splitlines():
        titre = re.match(r"^#{1,3}\s+(.+)", ligne)
        if titre:
            ajouter()
            section = titre.group(1).strip()
            mots = []
        else:
            mots.extend(ligne.split())
    ajouter()
    return blocs

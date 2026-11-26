"""Hachage et vérification des mots de passe (PBKDF2-HMAC-SHA256, stdlib)."""

import hashlib
import hmac
import secrets

ITERATIONS = 210_000
PREFIXE = "pbkdf2_sha256"


def hacher_mot_de_passe(mot_de_passe: str) -> str:
    """Retourne une empreinte au format pbkdf2_sha256$itérations$sel$empreinte."""
    sel = secrets.token_bytes(16)
    empreinte = hashlib.pbkdf2_hmac(
        "sha256", mot_de_passe.encode("utf-8"), sel, ITERATIONS
    )
    return f"{PREFIXE}${ITERATIONS}${sel.hex()}${empreinte.hex()}"


def est_hache(valeur_stockee: str | None) -> bool:
    return bool(valeur_stockee) and valeur_stockee.startswith(f"{PREFIXE}$")


def verifier_mot_de_passe(mot_de_passe: str, valeur_stockee: str | None) -> bool:
    """Vérifie un mot de passe, qu'il soit haché ou encore en clair (ancien format)."""
    if not valeur_stockee:
        return False

    if est_hache(valeur_stockee):
        parties = valeur_stockee.split("$")
        if len(parties) != 4:
            return False
        try:
            iterations = int(parties[1])
            sel = bytes.fromhex(parties[2])
            attendu = bytes.fromhex(parties[3])
        except (ValueError, TypeError):
            return False
        if iterations <= 0 or not sel or not attendu:
            return False
        calcule = hashlib.pbkdf2_hmac(
            "sha256", mot_de_passe.encode("utf-8"), sel, iterations
        )
        return hmac.compare_digest(calcule, attendu)

    # Compatibilité avec les anciens mots de passe stockés en clair.
    return hmac.compare_digest(
        mot_de_passe.encode("utf-8"), valeur_stockee.encode("utf-8")
    )

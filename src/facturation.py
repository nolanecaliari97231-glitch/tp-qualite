# Version CORRIGÉE mais NON refactorée : les bugs sont réparés, le code reste moche.
# Point de départ du TP 2 (refactoring).


def calcul_facture(l, t, c=None):
    # [TP1 - Ex 2.4] Ajout : la spécification (point 7) demande une ValueError
    # pour une facture sans aucune ligne.
    if not l:
        raise ValueError("facture vide")
    s = 0
    for x in l:
        # [Correction] Ajout : prix négatif ou quantité <= 0 -> ValueError
        # (spécification, point 7). Avant, ces lignes étaient acceptées.
        if x[1] < 0 or x[2] <= 0:
            raise ValueError("ligne invalide")
        s = s + x[1] * x[2]
    # [TP1 - Ex 2.3] Correction : "> 100" et "> 500" remplacés par ">= 100" et ">= 500"
    # car la spécification dit "de 100 EUR (inclus)" et "500 EUR et plus".
    if s >= 100:
        if s >= 500:
            s = s * 0.90
        else:
            s = s * 0.95
    if t == "pro":
        s = s * 0.92
    elif t == "fidele":
        s = s * 0.97
    elif t == "standard":
        s = s
    else:
        raise ValueError("type client inconnu")
    if c == "SOLDES":
        s = s * 0.85
    # [Correction] BIENVENUE est maintenant appliqué ici, sur le montant HT
    # (avant le port et la TVA), et max(0.0, ...) empêche de passer sous 0
    # (spécification, point 4). Avant, les 10 EUR étaient retirés après la TVA
    # et le total pouvait devenir négatif.
    elif c == "BIENVENUE":
        s = max(0.0, s - 10)
    elif c is not None:
        raise ValueError("code promo inconnu")
    if s < 50:
        s = s + 5.9
    s = s * 1.2
    # [Correction] round(s, 2) arrondit au centime (spécification, point 6).
    # Avant, int(s * 100) / 100 tronquait (ex. 12.349 -> 12.34 au lieu de 12.35).
    return round(s, 2)


def resume_facture(l, t, c=None):
    s = 0
    for x in l:
        s = s + x[1] * x[2]
    r = 0
    # [TP1 - Ex 2.3] Même correction des seuils : ">=" au lieu de ">".
    if s >= 100:
        if s >= 500:
            r = 10
        else:
            r = 5
    return ("Sous-total: " + str(s) + " EUR, remise volume: " + str(r)
            + "%, total TTC: " + str(calcul_facture(l, t, c)) + " EUR")

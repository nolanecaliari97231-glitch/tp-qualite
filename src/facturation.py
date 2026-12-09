# Module de facturation - version "legacy".
# Écrit vite, il fonctionne à peu près... mais il contient des bugs
# et il est difficile à lire. C'est exprès : c'est votre terrain de jeu !


def calcul_facture(l, t, c=None):
    # [TP1 - Ex 2.4] Ajout : la spécification (point 7) demande une ValueError
    # pour une facture sans aucune ligne. Avant, le code calculait quand même
    # une facture (sous-total 0 + frais de port).
    if not l:
        raise ValueError("facture vide")
    s = 0
    for x in l:
        s = s + x[1] * x[2]
    # [TP1 - Ex 2.3] Correction : "> 100" et "> 500" remplacés par ">= 100" et ">= 500"
    # car la spécification dit "de 100 EUR (inclus)" et "500 EUR et plus".
    # Bug trouvé grâce au test de la valeur limite 100 EUR (Ex 2.2).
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
    elif c is not None and c != "BIENVENUE":
        raise ValueError("code promo inconnu")
    if s < 50:
        s = s + 5.9
    s = s * 1.2
    if c == "BIENVENUE":
        s = s - 10
    return int(s * 100) / 100


def resume_facture(l, t, c=None):
    s = 0
    for x in l:
        s = s + x[1] * x[2]
    r = 0
    # [TP1 - Ex 2.3] Correction : "> 100" et "> 500" remplacés par ">= 100" et ">= 500"
    # car la spécification dit "de 100 EUR (inclus)" et "500 EUR et plus".
    # Bug trouvé grâce au test de la valeur limite 100 EUR (Ex 2.2).
    if s >= 100:
        if s >= 500:
            r = 10
        else:
            r = 5
    return ("Sous-total: " + str(s) + " EUR, remise volume: " + str(r)
            + "%, total TTC: " + str(calcul_facture(l, t, c)) + " EUR")

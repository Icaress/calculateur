def calculer_ttc(prix_ht: float) -> float:
    return prix_ht * 1.20

prix_ttc = calculer_tcc(100)
print(f"Prix TTC: {prix_ttc}")

print("Fin de Programme")
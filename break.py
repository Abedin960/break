start_höjd = float(input("Ange starthöjden (i meter): "))

höjd = start_höjd
studsar = 0

while höjd > 0.01:
    höjd = höjd * 0.7
    if höjd > 0.01:
        studsar += 1

print("Bollen studsar", studsar, "gånger innan den blir stilla.")

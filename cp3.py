temperaturas = [
    [28, 31, 34, 33],
    [25, 27, 29, 28],
    [32, 35, 36, 34],
    [24, 26, 25, 27]
]


salaMaiorRisco = 0
criticasMaior = 0

for i in range(len(temperaturas)):

    sala = temperaturas[i]

    criticas = 0

    somaSala = 0

    for temp in sala:

        somaSala += temp

        if temp >= 33:
            criticas += 1

    if criticas > criticasMaior:
        criticasMaior = criticas
        salaMaiorRisco = i + 1

    media = somaSala / 4

    print(f"Sala {i + 1}")
    print(f"Média: {media:.2f}")
    print(f"Registros críticos: {criticas}")
    print()

print(f"Sala com maior risco: Sala {salaMaiorRisco}")
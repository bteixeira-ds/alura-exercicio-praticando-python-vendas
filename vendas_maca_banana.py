maca = int(input("Digite a quantidade de maças vendidas: "))
banana = int(input("Digite a quantidade de banana vendidas: "))

if maca > banana:
    print("As maças tiveram mais vendas")
elif maca < banana:
    print("As bananas tiveram mais vendas")
else:
    print("Houve empate")
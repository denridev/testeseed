semente = int(input("Digite a quantidade de sementes que deseja plantar: "))
blocoDeTerra = int(input("Digite a quantidade de terra disponível: "))
aTerraSuficiente = blocoDeTerra >= semente
if aTerraSuficiente:
    print("A terra é suficiente para plantar a semente.")
else:
    print("A terra não é suficiente para plantar a semente.")
print("Bem-vindo ao jogo de adivinhação!")

numeroSecreto = 67
tentativas = 0
meusChutes = []
while True:
  chute = int(input("Digite um número entre 1 e 100: "))
  tentativas += 1
  meusChutes.append(chute)
  if chute < numeroSecreto:
    print("O número secreto é maior do que o seu chute.") 
    print("Tente novamente!")
  elif chute > numeroSecreto:
    print("O número secreto é menor do que o seu chute.") 
    print("Tente novamente!") 
  elif chute == numeroSecreto:
    print("Parabéns! Você acertou o número secreto!")
    break   
print( f"você acertou o número secreto em {tentativas} tentativas!")
print(f"Seus chutes foram: {meusChutes}")

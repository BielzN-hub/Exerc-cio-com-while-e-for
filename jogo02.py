num1 = int(input("Jogador 1, digite um número inteiro: "))

while True:
    num2 = int(input("Jogador 2, digite um número diferente do Jogador 1: "))
    if num2 != num1:
        break
    print("Número inválido! O número deve ser diferente do Jogador 1.")

print("\nJogador 3, você tem 3 tentativas para adivinhar:")
print("O número do Jogador 1 é MAIOR ou MENOR que o número do Jogador 2?")

print("Digite 'maior' ou 'menor'")

for tentativa in range(1, 4):
    palpite = input(f"Tentativa {tentativa}: ").strip().lower()

    if num1 > num2 and palpite == "maior":
        print("✅ Parabéns! Você acertou!")
        break
    elif num1 < num2 and palpite == "menor":
        print("✅ Parabéns! Você acertou!")
        break
    else:
        print("❌ Errado!")
else:
    print(f"\n❗ Suas tentativas acabaram. O número do Jogador 1 era {num1} e o do Jogador 2 era {num2}.")
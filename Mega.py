import random

def mega_sena():
    print("=== Simulador da Mega-Sena ===")

    # Passo 1: usuário escolhe quantos números quer jogar
    while True:
        try:
            quantidade = int(input("Quantos números deseja escolher? (entre 6 e 20): "))
            if 6 <= quantidade <= 20:
                break
            else:
                print(" Escolha apenas entre 6 e 20 números.")
        except ValueError:
            print(" Digite um número válido.")
    
    # Passo 2: usuário escolhe os números
    jogo_usuario = []
    while len(jogo_usuario) < quantidade:
        try:
            numero = int(input(f"Digite o {len(jogo_usuario)+1}º número (1 a 60): "))
            if numero < 1 or numero > 60:
                print(" Número fora do intervalo (1 a 60). Tente novamente.")
            elif numero in jogo_usuario:
                print(" Número repetido! Escolha outro.")
            else:
                jogo_usuario.append(numero)
        except ValueError:
            print(" Digite um número válido.")
    
    # Passo 3: sorteio de 6 números únicos entre 1 e 60
    numeros_sorteados = random.sample(range(1, 61), 6)
    
    # Passo 4: verificar os acertos
    acertos = list(set(jogo_usuario) & set(numeros_sorteados))

    print("\n=== Resultado do Jogo ===")
    print(f"Seus números:     {sorted(jogo_usuario)}")
    print(f"Sorteados:        {sorted(numeros_sorteados)}")
    print(f"Você acertou {len(acertos)} número(s): {sorted(acertos)}")

    # Passo 5: mensagens de resultado
    if len(acertos) == 6:
        print(" Parabéns! Você fez a SENA!")
    elif len(acertos) == 5:
        print(" Você fez a QUINA!")
    elif len(acertos) == 4:
        print(" Você fez a QUADRA!")
    else:
        print("Infelizmente, não houve prêmios desta vez.")

# Executar o programa
mega_sena()

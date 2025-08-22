import random

def obter_escolha_usuario():
    escolha = input("Escolha pedra, papel ou tesoura: ").lower()
    while escolha not in ['pedra', 'papel', 'tesoura']:
        escolha = input("Escolha inválida. Tente novamente: ").lower()
    return escolha

def obter_escolha_computador():
    return random.choice(['pedra', 'papel', 'tesoura'])

def determinar_vencedor(escolha_usuario, escolha_computador):
    if escolha_usuario == escolha_computador:
        return "Empate!"
    elif (escolha_usuario == 'pedra' and escolha_computador == 'tesoura') or \
         (escolha_usuario == 'papel' and escolha_computador == 'pedra') or \
         (escolha_usuario == 'tesoura' and escolha_computador == 'papel'):
        return "Você ganhou!"
    else:
        return "Você perdeu!"

def jogar():
    print("Bem-vindo ao jogo Pedra, Papel e Tesoura!")
    while True:
        escolha_usuario = obter_escolha_usuario()
        escolha_computador = obter_escolha_computador()
        print(f"Você escolheu: {escolha_usuario}")
        print(f"O computador escolheu: {escolha_computador}")
        resultado = determinar_vencedor(escolha_usuario, escolha_computador)
        print(resultado)
        
        jogar_novamente = input("Deseja jogar novamente? (s/n): ").lower()
        if jogar_novamente != 's':
            break

if __name__ == "__main__":
    jogar()
def jogar(palpite_usuario, palpite_computador):
    opcoes = ['pedra', 'papel', 'tesoura']
    
    if palpite_usuario not in opcoes:
        return "Opção inválida! Escolha entre pedra, papel ou tesoura."
    
    if palpite_usuario == palpite_computador:
        return "Empate!"
    
    if (palpite_usuario == 'pedra' and palpite_computador == 'tesoura') or \
       (palpite_usuario == 'papel' and palpite_computador == 'pedra') or \
       (palpite_usuario == 'tesoura' and palpite_computador == 'papel'):
        return "Você ganhou!"
    
    return "Você perdeu!"


def escolher_opcao_computador():
    import random
    opcoes = ['pedra', 'papel', 'tesoura']
    return random.choice(opcoes)
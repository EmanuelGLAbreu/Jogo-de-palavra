'JOGO DE PALAVRA'

palavra_secreta = input('Digite a palavra secreta: ').lower()
tentativas = 0

while True:
    letra = input('Digite uma letra: ').lower()
    if letra in palavra_secreta:
        print(f'Tem a letra {letra} na palavra secreta.')
        chute = input('Adivinhe a palavra: ').lower()
        if chute == palavra_secreta:
            print(f'Você acertou a palavra {palavra_secreta}.')
            break
        else:
            tentativas += 1
            print(f'Errouuuuu a palavra secreta, você tentou {tentativas}x.')
    else:
        print(f'Não tem a letra {letra} na palavra secreta.')
        tentativas += 1
        print(f'Votem errou {tentativas}x.')

print(f'Você ganhou, e errou {tentativas}x.')
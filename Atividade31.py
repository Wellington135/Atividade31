# Crie um programa que permita até 3 tentativas de login.
#  Se o usuário errar o nome ou senha três vezes,
#  o acesso deve ser bloqueado e o programa exibirá “Usuário bloqueado por excesso de tentativas.”

print('Para realizar o login digite o seu nome e senha')
nome_correto = 'savio'
senha_correta = '123'
tentativas = 0
max_tentativas = 3

while tentativas < max_tentativas:
    nome_usuario = input('Digite o seu nome: ')
    senha_usuario = input('Digite a sua senha: ')

    if nome_usuario == nome_correto and senha_usuario == senha_correta:
        print('Login realizado com sucesso!')
        break
    else:
        tentativas += 1
        if tentativas < max_tentativas:
            print(f'Tentativa incorreta. Você ainda tem {max_tentativas - tentativas} tentativa(s).')
        else:
            print('Usuário bloqueado por excesso de tentativas!')
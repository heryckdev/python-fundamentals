'''
    python-fundamentals_v0.1
    @heryck.dev
    11/01/26
'''
import os

restaurantes = [
    {
        'nome': 'mr cannoli',
        'categoria': 'italiana',
        'ativo': False
    },
    {
        'nome': 'brocados burguer',
        'categoria': 'americana',
        'ativo': True
    },
    {
        'nome': 'samurai sushi',
        'categoria': 'japonesa',
        'ativo': False
    }
]

def exibir(texto):
    '''
        This function is responsible for print a text with '*' correspoding to the len of text above and below

        Args:
            texto (str): text to print
    '''

    os.system('cls')
    linha = '*' * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()

def exibir_opcoes():
    '''
        This function is responsible for print the options menu with create, read, update and exit
    '''
    print('1. Cadastrar restaurante')
    print('2. Listar restaurantes')
    print('3. Alternar estado do restaurante')
    print('4. Sair \n')

def voltar_ao_menu():
    '''
        This function is responsible for print a message to return to menu and also call the function main()

        Inputs:
            Any character just to go into the menu
    '''
    input('\nDigite uma tecla para voltar ao menu principal')
    main()

def opcao_invalida():
    '''
        This function is responsible for print a message for invalid option and call the function voltar_ao_menu()
    '''
    print('Opção inválida!')
    voltar_ao_menu()

def cadastrar_novo_restaurante():
    '''
        This function is responsible for request the name and category of restaurant and save in a dictionary with ativo as False, this is a business rule that every new restaurant is False for default

        Inputs:
            nome_restaurante (str): restaurant name
            categoria_restaurante (str): restaurant category
    '''
    exibir('Cadastro de novo restautante')
    nome_restaurante = input('Digite o nome do restaurante: ')
    categoria_restaurante = input('Digite o categoria do restaurante: ')
    dados_restaurante = {
        'nome': nome_restaurante,
        'categoria': categoria_restaurante,
        'ativo': False
    }
    restaurantes.append(dados_restaurante)
    print(f'\nO restaurante {nome_restaurante} foi cadastrado com sucesso!')
    voltar_ao_menu()

def listar_restaurantes():
    '''
        This function is responsible for read the name, category and status of all restaurants
    '''
    exibir('Lista de restaurantes')
    print(f"{'Nome do restaurante'.ljust(20)} | {'Categoria'.ljust(20)} | Status")
    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria_restaurante = restaurante['categoria']
        ativo = 'ativado' if restaurante['ativo'] else 'desativado'

        print(f'{nome_restaurante.ljust(20)} | {categoria_restaurante.ljust(20)} | {ativo}')

    voltar_ao_menu()

def alternar_estado_restaurante():
    '''
        This function is responsible for request a name of restaurant to be alternate, verify if this restaurant already exist and change his status, but if doesn't exist print a message to user

        Inputs:
            nome_restaurante (str): restaurant name
    '''
    exibir('Alternando estado de restaurante')
    nome_restaurante = input('Digite o nome do restaurante que deseja alternar o estado: ')
    restaurante_encontrado = False
    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem = f'O restaurante {nome_restaurante} foi ativado com sucesso!' if restaurante['ativo'] else f'O restaurante foi desativado com sucesso!'
            print(mensagem)

    if not restaurante_encontrado:
            print('O restaurante não foi encontrado!')

    voltar_ao_menu()

def escolher_opcao():
    '''
        This function is responsible for show the menu options and call the function accordingly. Use the concept of try & except

        Inputs:
            opcao_escolhida (int): option chosen
    '''
    opcao_escolhida = int(input('Escolha uma opção: '))
    try:
        if opcao_escolhida == 1:
            cadastrar_novo_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alternar_estado_restaurante()
        elif opcao_escolhida == 4:
            exibir('App finalizado!')
        else:
            opcao_invalida()
    except:
        opcao_invalida()

def main():
    '''
        This is the main function responsible for running the application
    '''
    os.system('cls')
    exibir('Sabor Express')
    exibir_opcoes()
    escolher_opcao()

if __name__ == '__main__':
    main()
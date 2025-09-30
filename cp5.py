#Python - CRUD de Arquivos Lista de compras com pré pagamento

#O usuário poderá inserir produtos e seus preços em um arquivo. Ele também pode editar e inserir novos produtos, quanto quiser. Você deve listar os produtos, informar quantos tem e o preço total da compra. Se o usuário decidir comprar algum produto da lista, deverá ter crédito em sua conta.
#Em outro arquivo, guarde as informações desse usuário como nome completo, data de nascimento, agência, conta, saldo e senha de acesso. Nesse arquivo "conta", o usuário pode consultar seu saldo e colocar mais dinheiro. Ele só poderá ver a opção de conta se tiver logado no sistema, caso contrário pode manipular, à vontade, a lsita de compras. Quando o cliente resolver comprar algo, efetue o pagamento descontando do saldo em conta.
#Guarde, num terceiro arquivo, o histórico de compras com a data do pagamento e os produtos comprados. Esse histórico, também poderá ser acessado pelo usuário, mas essa opção só poderá ficar disponível depois do usuário efetuar, no mínimo, um pagamento.

#Nome: Ronaldo Aparecido Monteiro Almeida RM: 565017
#Nome: Henrique Infanti Coratolo RM: 561865
#Nome: Lucas Rowlands Abat RM: 562994

import datetime

produtos = {}  # dicionário para guardar os produtos
lista_compra = []  # Lista para armazenar os itens adicionados à compra
logado = ""
usuario = ""
contas = {}


# Função para carregar os produtos de um arquivo
def carregar_produtos():
    try:
        with open('produtos.txt', 'r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                nome, preco, estoque = linha.strip().split('|')
                produtos[nome] = {"preco": float(preco), "estoque": int(estoque)}
    except FileNotFoundError:
        print("Arquivo de produtos não encontrado, iniciando com o dicionário vazio.")


# Função para salvar os produtos no arquivo
def salvar_produtos():
    with open('produtos.txt', 'w', encoding='utf-8') as arquivo:
        for nome, info in produtos.items():
            arquivo.write(f'{nome}|{info["preco"]}|{info["estoque"]}\n')


# Função para exibir o menu de opções
def exibir_menu():
    print("=== MENU DE OPÇÕES ===")
    print("-" * 30)
    print("Opção 1 - Inserir item na lista de compras")
    print("Opção 2 - Editar item na lista de compras")
    print("Opção 3 - Remover item da lista de compras")
    print("Opção 4 - Listar Produtos")
    print("Opção 5 - Visualizar lista de compras")
    print("Opção 6 - Cadastro de Usuário")
    print("Opção 7 - Login de Usuário")
    if logado == "Sim":
        print("Opção 8 - Comprar produtos")
        print("Opção 9 - Acessar o histórico de pagamento")
    print("-" * 30)


# Função para listar todos os produtos
def listar_produtos():
    print("\n=== LISTA DE PRODUTOS ===")
    for nome, info in produtos.items():  # Percorre os itens do dicionário
        if info["estoque"] == 0:  # Verifica se o produto está sem estoque
            print(f"Produto indisponível: {nome}")
        else:
            print(f"{nome} - R$ {info['preco']} | Estoque: {info['estoque']}")


# Função para inserir um item na lista de compras
def inserir_na_lista_compra():
    nome = input("Digite o nome do produto que deseja adicionar à lista de compras: ")
    if nome not in produtos:
        print("Produto não encontrado.")
        return

    quantidade = int(input('Digite a quantidade do produto que deseja adicionar: '))
    if quantidade > produtos[nome]["estoque"]:
        print("Não há estoque suficiente para a quantidade solicitada.")
        return

    lista_compra.append({"nome": nome, "quantidade": quantidade})
    print(f"Produto '{nome}' adicionado à lista de compras com sucesso!")


# Função para editar um item na lista de compras
def editar_lista_compra():
    if not lista_compra:
        print("Sua lista de compras está vazia.")
        return

    print("Itens na sua lista de compras: ")
    for idx, item in enumerate(lista_compra, start=1):
        print(f"{idx}. {item['nome']} - Quantidade: {item['quantidade']}")

    item_index = int(input("Digite o número do item que deseja editar: ")) - 1
    if item_index < 0 or item_index >= len(lista_compra):
        print("Índice inválido.")
        return

    novo_nome = input("Digite o novo nome do produto (ou pressione Enter para manter o nome atual): ")
    if novo_nome:
        lista_compra[item_index]["nome"] = novo_nome

    nova_quantidade = input("Digite a nova quantidade (ou pressione Enter para manter a quantidade atual): ")
    if nova_quantidade:
        lista_compra[item_index]["quantidade"] = int(nova_quantidade)

    print("Item da lista de compras atualizado com sucesso!")


# Função para remover um item da lista de compras
def remover_da_lista_compra():
    if not lista_compra:
        print("Sua lista de compras está vazia.")
        return

    print("Itens na sua lista de compras: ")
    for idx, item in enumerate(lista_compra, start=1):
        print(f"{idx}. {item['nome']} - Quantidade: {item['quantidade']}")

    item_index = int(input("Digite o número do item que deseja remover: ")) - 1
    if item_index < 0 or item_index >= len(lista_compra):
        print("Índice inválido.")
        return

    lista_compra.pop(item_index)
    print("Item removido da lista de compras com sucesso!")


# Função para visualizar a lista de compras
def visualizar_lista_compra():
    if not lista_compra:
        print("Sua lista de compras está vazia.")
        return

    print("Itens na sua lista de compras: ")
    for item in lista_compra:
        print(f"{item['nome']} - Quantidade: {item['quantidade']}")


# Função para comprar os produtos
def comprar_produtos():
    if not lista_compra:
        print("Sua lista de compras está vazia.")
        return

    total = 0
    for item in lista_compra:
        nome = item["nome"]
        quantidade = item["quantidade"]
        preco_unitario = produtos[nome]["preco"]
        total += preco_unitario * quantidade

    if logado == "Sim" and contas[usuario]["saldo"] >= total:
        for item in lista_compra:
            nome = item["nome"]
            quantidade = item["quantidade"]
            produtos[nome]["estoque"] -= quantidade
        contas[usuario]["saldo"] -= total
        salvar_produtos()
        lista_compra.clear()
        print(f"Compra realizada com sucesso! Total: R$ {total}")
        with open('historico.txt', 'a', encoding='utf-8') as historico:
            for item in lista_compra:
                historico.write(
                    f'Produto: {item["nome"]} | Quantidade: {item["quantidade"]} | Dia: {datetime.date.today()} | Custo: R$ {item["quantidade"] * produtos[item["nome"]]["preco"]}\n')
    else:
        print("Você não tem saldo suficiente para realizar a compra.")


# Função para acessar o histórico de compras
def acessar_historico():
    with open('historico.txt', 'r', encoding='utf-8') as historico:
        print("Histórico de compras: ")
        print(historico.read())


# Função para cadastrar um novo usuário
def cadastrar_usuario():
    nome = input("Digite seu nome completo: ")
    ano = input("Digite o ano de nascimento: ")
    mes = input("Digite o mês de nascimento: ")
    dia = input("Digite o dia de nascimento: ")
    agencia = input("Digite o número da agência: ")
    conta = input("Digite o número da conta: ")
    saldo = float(input("Digite o seu saldo: "))
    senha = input("Digite sua senha de acesso: ")

    # Salva as informações no dicionário
    contas[conta] = {'nome': nome, 'ano': ano, 'mes': mes, 'dia': dia, 'agencia': agencia, 'saldo': saldo,
                     'senha': senha}

    # Grava as informações no arquivo
    with open('contas.txt', 'a', encoding='utf-8') as arquivo:
        arquivo.write(f'{conta}\n{nome}\n{ano}\n{mes}\n{dia}\n{agencia}\n{saldo}\n{senha}\n')


# Função para login do usuário
def login_usuario():
    conta = input("Digite o seu número de conta: ")
    senha = input("Digite sua senha: ")

    # Verifica se a conta e senha estão corretos
    if conta in contas and contas[conta]['senha'] == senha:
        return conta
    else:
        print("Conta ou senha inválidos.")
        return None


# Função principal do sistema
def menu_principal():
    carregar_produtos()  # Carrega os produtos ao iniciar

    while True:
        exibir_menu()
        opcao = input("Digite a opção desejada: ")
        match opcao:
            case "1":
                inserir_na_lista_compra()
            case "2":
                editar_lista_compra()
            case "3":
                remover_da_lista_compra()
            case "4":
                listar_produtos()
            case "5":
                visualizar_lista_compra()
            case "6":
                cadastrar_usuario()
            case "7":
                login_usuario()
            case "8" if logado == "Sim":
                comprar_produtos()
            case "9" if logado == "Sim":
                acessar_historico()
            case _:
                print("Opção inválida.")


menu_principal()

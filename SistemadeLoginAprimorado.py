usuarios = [{"usuario": "Admin", "login": "Admin123", "senha": 12345}]


while True:
    print("\033c", end=" ")
    print
    ("""############################
       ############################
              SISTEMA DE
             CADASTRO DE
               USUÁRIOS
    ############################
    ############################""")

    print("===LOGIN===")
    usuario = input("Digite o Usuário: ").strip()
    login = input("Digite o seu login: ").strip()
    senha = int(input("Digite a Senha: "))

    logado = False
    usuario_logado = None

    for pessoa in usuarios:
        if pessoa["usuario"] == usuario and pessoa["login"] == login and pessoa["senha"] == senha:
            logado = True
            usuario_logado = pessoa["usuario"]

    if logado == True:
        print(f"Login realizado com sucesso! Seja bem-vindo, {usuario}")
        input("ENTER para continuar...")
        print("\033c", end=" ")

    else:
        input("Há algum dado errado. ENTER para tentar novamente...")
        continue

    print
    ("""############################
       ############################
              SISTEMA DE
             CADASTRO DE
               USUÁRIOS
    ############################
    ############################""")

    print("=== MENU PRINCIPAL ===")
    print(f"Usuário logado: {usuario}")
    opcao = int(input("""1. Inserir usuário
2. Pesquisar usuário
3. Remover usuário
4. Listar todos os usuários
5. Logout
6. Encerrar

Escolha uma opção (1/2/3/4/5/6): """))
    print("\33c", end=" ")

    if opcao == 1:
        while True:
            print("---Cadastro de usuários---")

            usuario = input("Digite o usuário que você deseja cadastrar: ").strip()
            login = input("Digite o login que você deseja cadastrar: ").strip()
            senha = int(input("Digite a senha que você deseja cadastrar: "))

            if len(str(senha)) < 4:
                input("Senha não permitida contém menos de 4 dígitos! ENTER para tentar novamente...")
                continue
                print("\33c", end=" ")

            elif pessoa["senha"] == senha:
                print("Essa senha já está cadastrada! Tente outra.")
                continue
                print("\033c", end=" ")

            elif usuario == "" or login == "":
                input("Não é permitido cadastrar usuários com o nome vazio! ENTER para tentar novamente...")

            informações_usuario = {"usuario": usuario, "login": login, "senha": senha}

            usuarios.append(informações_usuario)
            print("\33c", end=" ")

            repetir = input("Você deseja inserir mais um usuário (S/N): ").upper()
            print("\33c", end=" ")

            if repetir == "S":
                continue
            elif repetir == "N":
                input("Cadastro encerrado. ENTER para encerrar o programa...")
                break

    elif opcao == 2:
        print("---Pesquisa de Usuários---")

        pesquisar = input("Digite o login do usuário que você deseja pesquisar: ")

        for pessoa in usuarios:
            if pessoa["login"] == pesquisar:
                print("Usuário encontrado!")
                break
            elif pessoa["usuario"] == pesquisar:
                print("Você digitou o nome do usuário. A pesquisa é feita pelo login.")
                break
            elif pesquisar == "":
                print("Não é possível realizar a pesquisa de usuários com o login vazio.")
                break

        else:
            print("Usuário não cadastrado.")
            input("ENTER para encerrar o programa...")

    elif opcao == 3:
        print("---Remoção de Usuários---")

        remover = input("Digite o login do usuário que você deseja remover: ")

        if remover == "Admin123":
            input("O usuário administrador não pode ser removido! ENTER para resetar o programa.")
            continue

        for pessoa in usuarios:
            if pessoa["login"] == remover:
                usuarios.remove(pessoa)
                print("Usuário removido com sucesso!")
                break
            elif pessoa["usuario"] == remover:
                print("Você digitou o nome do usuário. O usuário é removido através do login.")
                break
            elif remover == "":
                print("Não é possível remover um usuário com o login vazio.")
                break
        else:
            print("Usuário não cadastrado")
            input("ENTER para encerrar o programa...")

    elif opcao == 4:
        print("--- Listagem de Usuários ---")
        input("ENTER para imprimir a lista...")
        for pessoa in usuarios:
            print(f"{pessoa["usuario"]} | {pessoa["login"]}")
        input("ENTER para encerrar o programa...")

    elif opcao == 5:
        print("---Logout---")
        print("Fazendo logout...")
        input("ENTER para voltar para o login")
        continue

    elif opcao == 6:
        print("--- Encerrar programa---")
        print("Programa encerrado")
        break

    else:
        print("Opção inválida.")
        input("Enter para Reiniciar...")
        continue

#Nomes:Ares e Rayssa#
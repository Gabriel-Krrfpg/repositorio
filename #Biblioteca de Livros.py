#Biblioteca de Livros
livros = [] 
while True: 
    print("Biblioteca de Livros") 
    print("1 = Cadastrar livros.")
    print("2 = Buscar livro por gênero")
    print("3 = Buscar livro por nome.") 
    print("4 = Buscar livro por ano de lançamento.") 
    print("5 = Exibir gêneros.") 
    print("6 = Contar livros por gênero") 
    print("7 = Exibir todos os livros.")
    print("8 = Sair.") 
    opcao = input("Escolha uma opção: ")
    
    if opcao == "1":
        titulo = input("Digite o título do livro: ")
        autor = input("Digite o autor: ")
        genero = input("Digite o gênero: ")
        while True:
            ano = input("Digite o ano de lançamento: ")
            if ano.isdigit():
                break
            else:
                print("Por favor, digite apenas números para o ano.")
        livro = {"titulo": titulo, "autor": autor, "genero": genero, "ano": ano}
        livros.append(livro)
        print("Livro adicionado com sucesso!\n")
    
    elif opcao == "2":
        if not livros:
            print("Desculpe, nenhum livro cadastrado.\n")
        else:
            genero_busca = input("Qual gênero você deseja listar?: ")
            livros_encontrados = []
            for livro in livros:
                if livro["genero"].lower() == genero_busca.lower():
                    livros_encontrados.append(livro)
            if not livros_encontrados:
                print(f"Nenhum livro encontrado no gênero '{genero_busca}'.\n")
            else:
                print(f"\n--- Livros no Gênero: {genero_busca} ---")
                for livro in livros_encontrados:
                    print(f"Título: {livro['titulo']}, Autor: {livro['autor']}, Ano: {livro['ano']}")
    
    elif opcao == "3":
        if not livros:
            print("Desculpe, nenhum livro cadastrado.\n")
        else:
            titulo_busca = input("Qual título você deseja buscar?: ")
            livros_encontrados = []
            for livro in livros:
                if livro["titulo"].lower() == titulo_busca.lower():
                    livros_encontrados.append(livro)
            if not livros_encontrados:
                print(f"Nenhum livro encontrado com o título '{titulo_busca}'.\n")
            else:
                print(f"\n--- Livros Encontrados: {titulo_busca} ---")
                for livro in livros_encontrados:
                    print(f"Título: {livro['titulo']}, Autor: {livro['autor']}, Genero: {livro['genero']}, Ano: {livro['ano']}")
    
    elif opcao == "4":
        if not livros:
            print("Desculpe, nenhum livro cadastrado.\n")
        else:
            ano_busca = input("Digite o ano de lançamento que deseja buscar: ")
            livros_encontrados = []
            for livro in livros:
                if livro["ano"] == ano_busca:
                    livros_encontrados.append(livro)
            if not livros_encontrados:
                print(f"Nenhum livro encontrado do ano '{ano_busca}'.\n")
            else:
                print(f"\n--- Livros do Ano: {ano_busca} ---")
                for livro in livros_encontrados:
                    print(f"Título: {livro['titulo']}, Autor: {livro['autor']}, Genero: {livro['genero']}")
    
    elif opcao == "5":
        if not livros:
            print("Desculpe, nenhum livro cadastrado.\n")
        else:
            generos = {livro["genero"] for livro in livros}
            print("\n--- Gêneros disponíveis ---")
            for genero in generos:
                print(genero)
            print()
    
    elif opcao == "6":
        if not livros:
            print("Desculpe, nenhum livro cadastrado.\n")
        else:
            contagem = {}
            for livro in livros:
                genero = livro["genero"]
                contagem[genero] = contagem.get(genero, 0) + 1
            print("\n--- Quantidade de livros por gênero ---")
            for genero, quantidade in contagem.items():
                print(f"{genero}: {quantidade}")
            print()

    elif opcao == "7":
        if not livros:
            print("Nenhum livro cadastrado.\n")
        else:
            print("\n--- Todos os Livros Cadastrados ---")
            for livro in livros:
                print(f"Título: {livro['titulo']}, Autor: {livro['autor']}, Gênero: {livro['genero']}, Ano: {livro['ano']}")
            print()
   
    elif opcao == "7":
        print("Saindo do programa...")
        break
        
    else:
        print("Opção inválida. Tente novamente.\n")
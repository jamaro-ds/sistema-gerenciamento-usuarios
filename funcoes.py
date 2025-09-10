from usuarios import usuarios, salvar_usuarios

# funções de cadastro e listagem
def cadastrar(usuarios_lista, nivel_usuario_logado=None):
    nome = input("Nome do usuario: ").strip()
    senha = input("Senha do usuario: ").strip()

    # Verifica se usuario ja existe
    for u in usuarios_lista:
        if u["nome"] == nome:
            print("Esse usuario ja esta cadastrado!")
            return

    # Define niveis permitidos baseado no usuario logado
    if nivel_usuario_logado == "diretor":
        niveis = ["diretor", "administrador", "professor", "aluno"]
    elif nivel_usuario_logado == "administrador":
        niveis = ["professor", "aluno"]
    elif nivel_usuario_logado == "professor":
        niveis = ["aluno"]
    else:
        print("Voce nao tem permissao para cadastrar usuarios!")
        return

    print("\nSelecione o nivel de acesso:")
    for i, n in enumerate(niveis, 1):
        print(f"[{i}] {n.capitalize()}")

    while True:
        try:
            escolha = int(input("Opcao: "))
            if 1 <= escolha <= len(niveis):
                nivel = niveis[escolha - 1]
                break
            else:
                print("Opcao invalida, tente novamente.")
        except ValueError:
            print("Digite um numero valido.")

    usuarios_lista.append({
        "nome": nome,
        "senha": senha,
        "nivel": nivel
    })
    
    # SALVA AS ALTERACOES NO ARQUIVO
    salvar_usuarios(usuarios_lista)
    print(f"Usuario {nome} cadastrado com sucesso como {nivel}!")

def listar(usuarios_lista, filtro_nivel=None):
    if not usuarios_lista:
        print("Lista vazia.")
        return
    
    usuarios_filtrados = usuarios_lista
    if filtro_nivel:
        usuarios_filtrados = [u for u in usuarios_lista if u["nivel"] == filtro_nivel]
        if not usuarios_filtrados:
            print(f"Nenhum usuario do nivel '{filtro_nivel}' encontrado.")
            return

    print("\nLISTA DE USUARIOS:")
    print("-" * 40)
    for i, u in enumerate(usuarios_filtrados, 1):
        print(f"{i}. {u['nome']} ({u['nivel']})")

def remover(usuarios_lista, indice):
    try:
        if indice < 1 or indice > len(usuarios_lista):
            print("Numero invalido!")
            return
        
        usuario = usuarios_lista.pop(indice - 1)
        
        # SALVA AS ALTERACOES NO ARQUIVO
        salvar_usuarios(usuarios_lista)
        print(f"Usuario '{usuario['nome']}' removido!")
        
    except IndexError:
        print("Numero invalido. Nenhum usuario removido.")

def gerenciar_administradores():
    """Função para gerenciar administradores"""
    print("\n--- GERENCIAR ADMINISTRADORES ---")
    administradores = [u for u in usuarios if u["nivel"] == "administrador"]
    
    if not administradores:
        print("Nenhum administrador cadastrado.")
        return
    
    listar(administradores)
    
    print("\nOpcoes de gerenciamento:")
    print("[1] Promover administrador")
    print("[2] Rebaixar administrador")
    print("[3] Voltar")
    
    op = input("Escolha: ").strip()
    
    if op == "1":
        promover_administrador(administradores)
    elif op == "2":
        rebaixar_administrador(administradores)
    elif op == "3":
        return
    else:
        print("Opcao invalida!")

def promover_administrador(administradores):
    """Promove um administrador para diretor"""
    try:
        num = int(input("Numero do administrador para promover: "))
        if 1 <= num <= len(administradores):
            admin = administradores[num - 1]
            admin["nivel"] = "diretor"
            salvar_usuarios(usuarios)
            print(f"Administrador {admin['nome']} promovido a diretor!")
        else:
            print("Numero invalido!")
    except ValueError:
        print("Digite um numero valido!")

def rebaixar_administrador(administradores):
    """Rebaixa um administrador para professor"""
    try:
        num = int(input("Numero do administrador para rebaixar: "))
        if 1 <= num <= len(administradores):
            admin = administradores[num - 1]
            admin["nivel"] = "professor"
            salvar_usuarios(usuarios)
            print(f"Administrador {admin['nome']} rebaixado a professor!")
        else:
            print("Numero invalido!")
    except ValueError:
        print("Digite um numero valido!")

def pesquisar_unidade():
    """Função para pesquisar unidades"""
    print("\n--- PESQUISAR UNIDADE ---")
    unidades = ["Sala 101", "Laboratorio A", "Biblioteca", "Auditorio", "Sala 202"]
    
    print("Unidades disponiveis:")
    for i, unidade in enumerate(unidades, 1):
        print(f"{i}. {unidade}")
    
    try:
        op = input("\nDigite o numero da unidade ou nome para detalhes: ").strip()
        if op.isdigit():
            num = int(op)
            if 1 <= num <= len(unidades):
                print(f"\nDetalhes da {unidades[num - 1]}:")
                print("Localizacao: Predio Principal")
                print("Capacidade: 30 pessoas")
                print("Equipamentos: Projetor, Ar-condicionado")
            else:
                print("Numero invalido!")
        else:
            # Pesquisa por nome
            encontrada = False
            for unidade in unidades:
                if op.lower() in unidade.lower():
                    print(f"\nUnidade encontrada: {unidade}")
                    print("Localizacao: Predio Principal")
                    encontrada = True
                    break
            if not encontrada:
                print("Unidade nao encontrada!")
    except ValueError:
        print("Opcao invalida!")

def ver_meus_dados(usuario_logado):
    """Mostra os dados do usuário logado"""
    print("\n--- MEUS DADOS ---")
    print(f"Usuario: {usuario_logado['nome']}")
    print(f"Nivel: {usuario_logado['nivel']}")
    print(f"Senha: {'*' * len(usuario_logado['senha'])}")

# menus
def menu_diretor():
    print("\n" + "=" * 40)
    print("          MENU DIRETOR")
    print("=" * 40)
    print("[1] Gerenciar Administradores")
    print("[2] Listar Todos os Usuarios")
    print("[3] Cadastrar Novo Usuario")
    print("[4] Remover Usuario")
    print("[5] Pesquisar Unidade")
    print("-" * 40)
    print("[0] Sair")
    print("=" * 40)

def menu_administrador():
    print("\n" + "=" * 40)
    print("       MENU ADMINISTRADOR")
    print("=" * 40)
    print("[1] Cadastrar Professor/Aluno")
    print("[2] Listar Professores/Alunos")
    print("[3] Pesquisar Unidade")
    print("-" * 40)
    print("[0] Sair")
    print("=" * 40)

def menu_professor():
    print("\n" + "=" * 40)
    print("         MENU PROFESSOR")
    print("=" * 40)
    print("[1] Pesquisar Produtos")
    print("[2] Cadastrar Alunos")
    print("[3] Listar Alunos")
    print("[4] Pesquisar Unidade")
    print("-" * 40)
    print("[0] Sair")
    print("=" * 40)

def menu_aluno():
    print("\n" + "=" * 40)
    print("          MENU ALUNO")
    print("=" * 40)
    print("[1] Pesquisar Produtos")
    print("[2] Ver Meus Dados")
    print("-" * 40)
    print("[0] Sair")
    print("=" * 40)
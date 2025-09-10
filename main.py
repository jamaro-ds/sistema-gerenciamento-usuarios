from usuarios import usuarios
from login import login
from funcoes import (
    menu_diretor, menu_administrador, menu_professor, menu_aluno,
    cadastrar, listar, remover, gerenciar_administradores,
    pesquisar_unidade, ver_meus_dados
)

def main():
    print("SISTEMA DE GERENCIAMENTO")
    print("=" * 30)
    
    # Login
    usuario_logado = login(usuarios)
    
    if not usuario_logado:
        print("Login falhou. Encerrando programa...")
        return
    
    nivel = usuario_logado["nivel"]
    print(f"\nLogin bem-sucedido! Nivel: {nivel.upper()}")
    
    # Menu baseado no nivel
    if nivel == "diretor":
        while True:
            menu_diretor()
            op = input("Escolha: ").strip()
            
            if op == "1":
                gerenciar_administradores()
            elif op == "2":
                listar(usuarios)
            elif op == "3":
                cadastrar(usuarios, nivel)
            elif op == "4":
                listar(usuarios)
                if usuarios:
                    try:
                        num = int(input("Numero do usuario para remover: "))
                        remover(usuarios, num)
                    except ValueError:
                        print("Digite um numero valido!")
            elif op == "5":
                pesquisar_unidade()
            elif op == "0":
                print("Saindo do sistema...")
                break
            else:
                print("Opcao invalida!")

    elif nivel == "administrador":
        while True:
            menu_administrador()
            op = input("Escolha: ").strip()
            
            if op == "1":
                cadastrar(usuarios, nivel)
            elif op == "2":
                listar(usuarios, "professor")
                listar(usuarios, "aluno")
            elif op == "3":
                pesquisar_unidade()
            elif op == "0":
                print("Saindo do sistema...")
                break
            else:
                print("Opcao invalida!")

    elif nivel == "professor":
        while True:
            menu_professor()
            op = input("Escolha: ").strip()
            
            if op == "1":
                print("\n--- PESQUISAR PRODUTOS ---")
                print("Funcionalidade em desenvolvimento...")
            elif op == "2":
                cadastrar(usuarios, nivel)
            elif op == "3":
                listar(usuarios, "aluno")
            elif op == "4":
                pesquisar_unidade()
            elif op == "0":
                print("Saindo do sistema...")
                break
            else:
                print("Opcao invalida!")

    elif nivel == "aluno":
        while True:
            menu_aluno()
            op = input("Escolha: ").strip()
            
            if op == "1":
                print("\n--- PESQUISAR PRODUTOS ---")
                print("Funcionalidade em desenvolvimento...")
            elif op == "2":
                ver_meus_dados(usuario_logado)
            elif op == "0":
                print("Saindo do sistema...")
                break
            else:
                print("Opcao invalida!")

# Executa o programa
if __name__ == "__main__":
    main()
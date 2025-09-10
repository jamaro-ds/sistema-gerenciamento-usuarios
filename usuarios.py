import os

ARQUIVO_USUARIOS = "usuarios.txt"

def carregar_usuarios():
    """Carrega os usuarios do arquivo texto"""
    usuarios = []
    
    if not os.path.exists(ARQUIVO_USUARIOS):
        # Se o arquivo nao existe, cria com usuarios padrao
        usuarios = [
            {"nome": "diretor", "senha": "123", "nivel": "diretor"},
            {"nome": "admin", "senha": "123", "nivel": "administrador"},
            {"nome": "professor", "senha": "123", "nivel": "professor"},
            {"nome": "aluno", "senha": "123", "nivel": "aluno"}
        ]
        salvar_usuarios(usuarios)
        return usuarios
    
    try:
        with open(ARQUIVO_USUARIOS, 'r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                linha = linha.strip()
                if linha and not linha.startswith('#'):  # Ignora linhas vazias e comentarios
                    partes = linha.split('|')
                    if len(partes) == 3:
                        usuarios.append({
                            "nome": partes[0],
                            "senha": partes[1],
                            "nivel": partes[2]
                        })
    except Exception as e:
        print(f"Erro ao carregar usuarios: {e}")
        # Retorna usuarios padrao em caso de erro
        return [
            {"nome": "diretor", "senha": "123", "nivel": "diretor"},
            {"nome": "admin", "senha": "123", "nivel": "administrador"},
            {"nome": "professor", "senha": "123", "nivel": "professor"},
            {"nome": "aluno", "senha": "123", "nivel": "aluno"}
        ]
    
    return usuarios

def salvar_usuarios(usuarios):
    """Salva a lista de usuarios no arquivo texto"""
    try:
        with open(ARQUIVO_USUARIOS, 'w', encoding='utf-8') as arquivo:
            arquivo.write("# formato: nome|senha|nivel\n")
            arquivo.write("# usuarios do sistema\n\n")
            
            for usuario in usuarios:
                linha = f"{usuario['nome']}|{usuario['senha']}|{usuario['nivel']}\n"
                arquivo.write(linha)
        
        print("Usuarios salvos com sucesso!")
    except Exception as e:
        print(f"Erro ao salvar usuarios: {e}")

# Carrega os usuarios quando o modulo e importado
usuarios = carregar_usuarios()

# Exporta as funcoes para que outros modulos possam importar
__all__ = ['usuarios', 'carregar_usuarios', 'salvar_usuarios']
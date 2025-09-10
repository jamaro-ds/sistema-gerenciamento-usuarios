def login(usuarios):
    nome = input("Usuario: ").strip()
    senha = input("Senha: ").strip()

    for usuario in usuarios:
        if usuario["nome"] == nome and usuario["senha"] == senha:
            print(f"Bem Vindo, {nome}!")
            return usuario
    
    print("Usuario ou senha incorretos!")
    return None
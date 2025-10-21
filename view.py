# View: apresenta mensagens e recebe entrada do usuário
def pagina_introducao():
    mensagem = """ 
    --- SISTEMA CADASTRAL --- 
    1 - Cadastrar Pessoa
    2 - Buscar Pessoa por Nome
    3 - Sair
    """
    print(mensagem)
    comando = input("Comando: ")
    return comando
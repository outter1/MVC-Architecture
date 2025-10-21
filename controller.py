#Controller: receberá o comando da View e decidirá
#qual ação tomar

from view import pagina_introducao

def processo_introducao():
    comando = pagina_introducao()
    return comando

def inicio():
    while True:
        comando = processo_introducao()
        match comando:
            case '1': 
                print("Comando 1 selecionado: cadastrar pessoa")
                #chamar a função do Model para cadastrar 
            case '2':
                print("Comando 2 selecionado: buscar pessoa")
                #chamar a função do Model para buscar dados
            case '3':
                print("Finalizando o programa")
            case _: 
                print("Comando não encontrado \n") 



    
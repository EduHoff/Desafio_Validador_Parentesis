import re
from clear import clear

def verificar_string(arg: str) -> bool:
    #filtra a string para deixar apenas a estrutura relevante
    args_structure = re.sub(r"[^\(\)\[\]\{\}]", "", arg)
    
    pilha = []

    #verifica se a string é vazia
    if args_structure == "":
        return False

    for char in args_structure:
        #caso seja uma abertura, adiciona em uma pilha para ser comparado depois
        if char in "([{":
            pilha.append(char)
        else:
            #se a pilha estiver vazia, o fechamento não possuie uma abertura
            if pilha == []:
                return False

            #garante que o fechamento possui uma abertura correspondente válida
            match pilha[-1]:
                case '(':
                    if(char == ')'):
                        pilha.pop()
                    else:
                        return False
                case '[':
                    if(char == ']'):
                        pilha.pop()
                    else:
                        return False
                case '{':
                    if(char == '}'):
                        pilha.pop()
                    else:
                        return False
    
    #garante que não sobrou nenhum símbolo sem um par
    if pilha == []:
        return True
    else:
        return False
    


while(True):
    clear()
    print("Dada uma String contendo apenas os caracteres: ()[]{}, determine se a String de entrada é válida.")
    print("Uma sequência de entrada é válida se:")
    print("1) Os colchetes abertos devem ser fechados pelo mesmo tipo de colchetes.")
    print("2) Os colchetes abertos devem ser fechados na ordem correta.")
    print("3) Cada parêntese fechado tem um parêntese aberto correspondente do mesmo tipo.")
    print("")
    print("Digite uma string")
    texto:str = input("||")

    clear()
    resultado:bool = verificar_string(texto)
    print("Texto: {}".format(texto))
    if(resultado):
        print("Status: valido")
    else:
        print("Status: invalido")

    print("")
    print("Digite EOF para encerrar ou pressione Enter para continuar!")
    texto:str = input("||")

    
    if(texto.upper() == "EOF"):
        break
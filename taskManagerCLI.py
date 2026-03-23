#!/usr/bin/env python3
import sys
import json

try:
    with open("tarefas.json", "r") as arquivo:
        ListaDeTarefas = json.load(arquivo)
except:
    ListaDeTarefas = []


def chooseInput(escolha):

    def salvarTarefas():
        with open("tarefas.json", "w") as arquivo:
            json.dump(ListaDeTarefas, arquivo)


    def adicionar():
        while True:
            inputTarefa = input("Que tarefa deseja adicionar?: (Use X pra sair): ")

            if inputTarefa.strip().lower() == "x":
                break

            if inputTarefa.strip():
                tarefa = inputTarefa.strip()
                print("\nAdicionando tarefa...")
                ListaDeTarefas.append({
                "nome": tarefa,
                "feito": False
                })
                salvarTarefas()
                print("Tarefa adicionada!")

            
            else:
                print("Tarefa não foi adicionada.")

        
    def listar():
        
        if not ListaDeTarefas:
            print("Nenhuma tarefa cadastrada")
            return 
        
        print("Listando tarefas...\n")
        for tarefa in ListaDeTarefas:
            feito = "X" if tarefa["feito"] else " "
            print(f"[{feito}] - {tarefa['nome']}")
        

    def concluir():
        for tarefas in ListaDeTarefas:
            print(tarefas["nome"])
            print("")

        inputName = input("Que tarefa você deseja concluír?: ")
        encontrado = False

        if inputName:
            for tarefa in ListaDeTarefas:
                if tarefa["nome"].strip().lower() == inputName.strip().lower():
                    encontrado = True
                    print("\nConcluindo tarefa...")
                    tarefa["feito"] = True
                    print("Tarefa concluída!")
                    salvarTarefas()
                    break

            if not encontrado:
                print("Tarefa não encontrada.")

        

    def remover():

        print("Qual Tarefa você deseja remover?")
        
        for indice, tarefa in enumerate(ListaDeTarefas, 1):
            print(f"\n{indice}. {tarefa['nome']}\n")

        while True:
            try:
                inputRemove = input("Escolha uma das Tarefas: ")
                inputReal = int(inputRemove) - 1
                break

            except ValueError:
                print("\nErro: Coloque apenas números\n")

        if 0 <= inputReal < len(ListaDeTarefas):
            print("\nRemovendo Tarefa...")
            nomeRemovido = ListaDeTarefas.pop(inputReal)
            print(f"Tarefa removida: {nomeRemovido['nome']}")
            salvarTarefas()
        else:
            print("Erro: Você precisa escolher um número que esteja dentro dos números exibidos na tela.")
            


    def sair():
        print("Saindo do programa...")
        salvarTarefas()
        sys.exit()
        
    # Dicionário de opções
    DictOptions = {
        "1": adicionar,
        "2": listar,
        "3": concluir,
        "4": remover,
        "5": sair
        }
    
    opcaoUser = DictOptions.get(escolha)

    if opcaoUser:
        opcaoUser()
    else:
        print("Selecione uma das opções, ou saia do programa pressionando 5.")
    
# Função pra mostrar o menu
def mostrarMenu():
    userInput = input("""
-------MENU--------
1 - Adicionar Tarefa
2 - Listar Tarefas
3 - Marcar tarefa como concluída
4 - Remover Tarefa
5 - Sair
          
Qual dessas opções você deseja usar?: """)
    
    chooseInput(userInput)

# Bem vindas ao usuário e apresentação do menu   
print(f"Seja bem vindo ao Gerenciador de Tarefas!\nQue tarefa você deseja fazer?")
while True:
    mostrarMenu()
    

    

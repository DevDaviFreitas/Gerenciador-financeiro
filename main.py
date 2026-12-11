from models import Transacao, Carteira
import os
from time import sleep
from database import nova_transacao, tabela_carteira, tabela_transacao,ver_saldo,listar_transacoes,deletar_transacao

def descricao():
    desc = input("Digite a descrição da sua transação: ")
    
    return desc
def tipo():
    
    while True:
        
        print("-1----Entrada---")
        print("-2----Saida---")
        
        opcao = input("Escolha uma das opções acima: ")
        
        if not opcao.strip().isdigit():
                print("opção inválida")
                sleep(1.5)
                os.system("cls")
                continue
        opcao = int(opcao.strip())
        match opcao:
        
            case 1:
                return "entrada"
            case 2:
                return "saida" 
            case _:
                print("Escolha uma opção válida")   
                sleep(1)
                os.system("cls")
def valor():
    val = float(input("Digite o valor da sua transação: "))
    
    return val    
def categoria():
    
    cat = input("digite a categoria da transação --DÉBITO--/--CRÉDITO--: ")
    
    return cat

def menu():
    
    while True:
    
        print("--1--Nova Transação")
        print("--2--Sair")
        print("--3--Ver Saldo")
        print("--4--Ver Historico de transações")
        print("--5--Deletar uma transação")
    
        print()
        escolha = input("Escolha uma das opções acima: ")
        
        if not escolha.strip().isdigit():
            print("opção inválida")
            sleep(1.5)
            os.system("cls")
            continue
    
        escolha = int(escolha.strip())
        match escolha:
        
            case 1:
                main()
            case 2:
                print("Saindo....")
                sleep(1)
                os.system("cls")
                return
            case 3:
                saldo = ver_saldo()
                print()
                print(f"Saldo atual: {saldo:.2f}")
                print()
                input("Pressione enter para continuar")
                os.system("cls")
                
            case 4:
                transacoes = listar_transacoes()
                print()
                for id,desc,val,tipo,cat in transacoes:
                    print(f"ID: {id} / [{tipo}] {desc} / {cat} / R$ {val:.2f}")
                print()
                input("Pressione enter para continuar")
                os.system("cls")
            case 5:
                transacao_id = int(input("Digite o id da transação a ser apagada: "))
                deletar_transacao(transacao_id)
            case _:
                print("Opção inválida")
                
    
        while True:
            reiniciar = input("Digite (S) para voltar ao menu ou (N) para sair: ")
        
            if reiniciar.strip().upper() == ("S"):
                os.system("cls")
                break
            elif reiniciar.strip().upper() == ("N"):  
                print("Saindo....")
                sleep(1)
                os.system("cls")
                return
            else:
                print("Escolha uma opção válida")   

def main():
    desc = descricao()
    val = valor()
    tip =tipo()
    cat = categoria()
    nova_transacao(desc,val,tip,cat)
    
    
if __name__ == "__main__":
    
    tabela_carteira()
    tabela_transacao()
    menu()
from models import Transacao, Carteira
import os
from time import sleep

def descricao():
    desc = input("Digite a descrição da sua transação: ")
    
    return desc
def tipo():
    
    print("-1----DEPOSITAR---")
    print("-2----SACAR---")
    
    opcao = int(input("Escolha uma das opções acima: "))
    
    match opcao:
        
        case 1:
            return "entrada"
        case 2:
            return "saida"    
def valor():
    val = float(input("Digite o valor da sua transação: "))
    
    return val    
def categoria():
    
    cat = input("digite a categoria da transação --DÉBITO--/--CRÉDITO--: ")
    
    return cat

def menu(carteira):
    
    while True:
    
        print("--1--Nova Transação")
        print("--2--Sair")
        print("--3--Ver Saldo")
        print("--4--Ver Historico de transações")
    
        escolha = input("Escolha uma das opções acima: ")
        
        if not escolha.strip().isdigit():
            print("opção inválida")
            sleep(1.5)
            os.system("cls")
            continue
    
        escolha = int(escolha.strip())
        match escolha:
        
            case 1:
                main(carteira)
            case 2:
                print("Saindo....")
                sleep(1)
                os.system("cls")
                return
            case 3:
                print(carteira)
                input("Pressione enter para continuar")
                os.system("cls")
                
            case 4:
                carteira.listar_transacoes()
                input("Pressione enter para continuar")
                os.system("cls")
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

    
    
            
    

def main(carteira):
    desc = descricao()
    val = valor()
    tip =tipo()
    cat = categoria()
    t1 = Transacao(desc,val,tip,cat)
    carteira.adicionar_transacao(t1)
    
if __name__ == "__main__":
    saldo = float(input("Digite seu saldo atual: "))
    cart = Carteira(saldo)
    menu(cart)
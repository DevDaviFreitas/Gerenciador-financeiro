
class Transacao():
    
    def __init__(self,descricao:str,valor:float,tipo:str,categoria:str):
        self.descricao = descricao
        self.valor = valor
        self.tipo = tipo
        self.categoria = categoria
        
        
class Carteira():
    
    def __init__(self,saldo:float):
        self.saldo = saldo
        self.transacoes = []
    
    def __str__(self):
        return f"Meu saldo atual: {self.saldo}"
        
    def adicionar_transacao(self,transacao:object):
        
        if transacao.tipo == "entrada" or transacao.tipo == "saida":
            self.transacoes.append(transacao)
            
            if transacao.tipo == "entrada":
                self.saldo += transacao.valor
            elif transacao.tipo == "saida":
                self.saldo -= transacao.valor
                
    def listar_transacoes(self):
        
        if not self.transacoes:
            print("Nenhuma transação foi registrada nessa carteira")
        
        for transacao in self.transacoes:
            print(f"{transacao.descricao} / {transacao.valor} / {transacao.categoria}")
        
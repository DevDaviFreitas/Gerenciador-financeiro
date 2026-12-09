from models import Transacao, Carteira

minha_carteira = Carteira(1000)

t2 = Transacao("Comprei um migas", 35.90,"saida","alimento")

minha_carteira.adicionar_transacao(t2)

print(minha_carteira)

minha_carteira.listar_transacoes()
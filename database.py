import sqlite3

conexao = sqlite3.connect("gerenciador.db")
cursor = conexao.cursor()

DB_PATH = "gerenciador.db"


def conectar():
  return sqlite3.connect(DB_PATH)

def fechar(conexao, cursor):
    conexao.commit()
    cursor.close()
    conexao.close()
    
def deletar_tabela():
    conexao = conectar()
    cursor = conexao.cursor()
    
    cursor.execute (
        """
        DROP TABLE IF EXISTS carteira;
        """
        
    )
    
    fechar(conexao,cursor)

def tabela_transacao():
    
    conexao = conectar()
    cursor = conexao.cursor()
        
    cursor.execute (
        """
        CREATE TABLE IF NOT EXISTS transacao (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descricao TEXT NOT NULL,
            valor REAL NOT NULL,
            tipo TEXT NOT NULL,
            categoria TEXT NOT NULL,
            data TEXT NOT NULL,
            carteira_id INTEGER NOT NULL DEFAULT 1,
            FOREIGN KEY (carteira_id) REFERENCES carteira(id)
        )
        """)
    
    fechar(conexao,cursor)
    

def tabela_carteira():
    
    conexao = conectar()
    cursor = conexao.cursor()
    
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS carteira (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            saldo REAL NOT NULL
            
        )
        
        """)
    
    
    cursor.execute(
        """
        INSERT OR IGNORE INTO carteira (id,saldo)
        VALUES (?,?)
        """,(1,0))
    
    fechar(conexao,cursor)
    
    
def nova_transacao(desc,val,tipo,cat,data):
    
    conexao = conectar()
    cursor = conexao.cursor()
    tipo_limpo = tipo.strip().lower()
    
    if tipo_limpo == "entrada":
        cursor.execute(
            """
            UPDATE carteira
            SET saldo = saldo + ?
            WHERE id = ?
            
            """,(val,1))
    elif tipo_limpo == "saida":
        cursor.execute(
            """
            UPDATE carteira
            SET saldo = saldo - ?
            WHERE id = ?
            
            """,(val,1))
    else:
        raise ValueError(f"Tipo inválido: {tipo}")
    
    cursor.execute(
        """
        INSERT INTO transacao (descricao,valor,tipo,categoria,data,carteira_id)
        VALUES (?,?,?,?,?,?)
        """,(desc,val,tipo_limpo,cat,data,1))
    
    
    
    
    
    fechar(conexao,cursor)
    
    
def ver_saldo():
    
    conexao = conectar()
    cursor = conexao.cursor()
    
    cursor.execute(
        """
        SELECT saldo 
        FROM carteira 
        WHERE id = ?
        """,(1,))
    
    resultado = cursor.fetchone()
    fechar(conexao,cursor)
    
    if resultado is None:
        return 0.0
    return resultado[0]

def listar_transacoes():
    
    conexao = conectar()
    cursor = conexao.cursor()
    
    cursor.execute(
        """
        SELECT id,descricao,valor,tipo,categoria,data
        FROM transacao
        ORDER BY id DESC
        """)
    
    lista = cursor.fetchall()
    fechar(conexao,cursor)
    
    if not lista:
        return lista
    return lista

def deletar_transacao(id):
    
    conexao = conectar()
    cursor = conexao.cursor()
    
    cursor.execute(
        """
        SELECT valor,tipo
        FROM transacao
        WHERE id = ?
        """,(id,))
    
    resultado = cursor.fetchone()
    
    if resultado is None:
        return False
    
    valor,tipo = resultado
    
    if tipo == "entrada":
        cursor.execute(
            """
            UPDATE carteira
            SET saldo = saldo - ?
            WHERE id = ?
            """,(valor,1))
    else:
        cursor.execute(
           """
            UPDATE carteira
            SET saldo = saldo + ?
            WHERE id = ?
                
            """,(valor,1))
    
    cursor.execute(
        
        """
        DELETE FROM transacao
        WHERE id = ?
        """,(id,))
    
    fechar(conexao,cursor)
    
    return True
        
        
def balanco_geral():
    
    conexao = conectar()
    cursor = conexao.cursor()
    try:
        cursor.execute(
            """
            SELECT COALESCE(SUM(valor), 0)
            FROM transacao
            WHERE tipo = 'entrada'
            """
        
        )
    
        entrada = cursor.fetchone()[0]
    
        cursor.execute(
                """
                SELECT COALESCE(SUM(valor), 0)
                FROM transacao
                WHERE tipo = 'saida'
                """
            
            )
        
        saida = cursor.fetchone()[0]
    
        balanco = {"entradas":entrada,"saidas":saida}
    
        return balanco
    finally:
        fechar(conexao,cursor)
    
    
        

    
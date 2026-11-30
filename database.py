#Módulo responsável pela conexão com o SQLite e criação inicial da estrutura do banco de dados.
import sqlite3

#Define o nome do arquivo local onde o banco de dados SQLite será armazenado.
db_name = "midias.db"

#Abre a conexão com o banco e configura o retorno das consultas para acesso pelo nome das colunas.
def connect_db():
    conn = sqlite3.connect(db_name)
    conn.row_factory = sqlite3.Row
    return conn
#Cria a tabela 'midias' na primeira execução caso ela ainda não exista no arquivo local.
def inicializar_banco():
    conn = connect_db()
    cursor = conn.cursor()

    #Executa o comando DDL definindo os campos, restrições e carimbo automático de atualização.
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS midias (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT NOT NULL,
        formato TEXT NOT NULL,
        ano INTEGER,
        autor TEXT,
        status TEXT NOT NULL,
        progresso TEXT,
        nota REAL,
        resenha TEXT,
        atualizado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    #Confirma a transação no arquivo físico e encerra a conexão.
    conn.commit()
    conn.close()

#Permite testar e inicializar a estrutura do banco isoladamente pelo terminal.
if __name__ == "__main__":
    inicializar_banco()
    print("Banco de dados inicializado com sucesso.")

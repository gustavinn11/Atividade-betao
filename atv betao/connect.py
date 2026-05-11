import mysql.connector

def conectar():
    try:
        # Estabelece a conexão com o banco 'db' do XAMPP
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='db'
        )
        
        if conn.is_connected():
            return conn

    except mysql.connector.Error as erro:
        print(f"Erro ao conectar ao banco: {erro}")
        return None

# Teste rápido de conexão
if __name__ == "__main__":
    teste = conectar()
    if teste:
        print("Conexão bem-sucedida!")
        teste.close()
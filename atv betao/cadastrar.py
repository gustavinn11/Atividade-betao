from connect import conectar

def cadastrar_produto():
    conn = conectar()
    if conn is None:
        return

    try:
        cursor = conn.cursor()

        print("\n--- CADASTRO DE PRODUTO (MARGEM 20%) ---")
        
        # Inputs
        descricao = input("Descrição do Produto: ")
        categoria = input("Categoria: ")
        v_compra = float(input("Valor de Compra: "))
        v_venda = float(input("Valor de Venda: "))

        # Cálculo: 20% sobre o valor da venda
        lucro = v_venda * 0.20

        # Inserção no Banco
        sql_insert = """
        INSERT INTO tb_produtos 
        (descricao_produto, categoria, valor_compra, lucro_obtido, valor_venda) 
        VALUES (%s, %s, %s, %s, %s)
        """
        valores = (descricao, categoria, v_compra, lucro, v_venda)
        cursor.execute(sql_insert, valores)
        conn.commit()

        # --- BUSCA E EXIBIÇÃO DOS DADOS (SAÍDA) ---
        # Buscamos o último ID inserido para mostrar exatamente o que acabamos de criar
        last_id = cursor.lastrowid
        
        sql_select = """
        SELECT descricao_produto, categoria, valor_venda, lucro_obtido 
        FROM tb_produtos 
        WHERE id_produto = %s
        """
        cursor.execute(sql_select, (last_id,))
        resultado = cursor.fetchone()

        if resultado:
            print("\n" + "="*30)
            print("   PRODUTO CADASTRADO NO DB")
            print("="*30)
            print(f"Descrição: {resultado[0]}")
            print(f"Categoria: {resultado[1]}")
            print(f"Valor Venda: R$ {resultado[2]:.2f}")
            print(f"Lucro (20%): R$ {resultado[3]:.2f}")
            print("="*30)

    except ValueError:
        print("\n[Erro]: Digite apenas números com ponto (ex: 10.50) nos campos de valor.")
    except Exception as e:
        print(f"\n[Erro]: {e}")
    finally:
        cursor.close()
        conn.close()

if __name__ == "__main__":
    cadastrar_produto()
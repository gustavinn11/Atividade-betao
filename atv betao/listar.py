from connect import conectar # ou cole a função conectar aqui

def listar_produtos():
    db = conectar()
    cursor = db.cursor()
    
    cursor.execute("SELECT descricao_produto, categoria, valor_venda, lucro_obtido FROM tb_produtos")
    produtos = cursor.fetchall()
    
    print(f"\n{'DESCRIÇÃO':<20} | {'CATEGORIA':<15} | {'VENDA':<10} | {'LUCRO':<10}")
    print("-" * 65)
    
    for p in produtos:
        print(f"{p[0]:<20} | {p[1]:<15} | R${p[2]:>8.2f} | R${p[3]:>8.2f}")
    
    db.close()

if __name__ == "__main__":
    listar_produtos()
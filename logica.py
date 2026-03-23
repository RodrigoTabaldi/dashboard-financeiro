import sqlite3


def salvar_gasto(descricao, valor, categoria, data):
    conexao = sqlite3.connect('financeiro.db')
    cursor = conexao.cursor() 
    
    cursor.execute('''
         INSERT INTO gastos (descricao, valor, categoria, data)   
         VALUES(?, ?, ?, ?)
         ''', (descricao, valor, categoria, data))
    
    conexao.commit()
    conexao.close()
    

def buscar_todos():
    conexao = sqlite3.connect('financeiro.db')
    cursor  = conexao.cursor()
    

    cursor.execute('SELECT * FROM gastos')
    gastos = cursor.fetchall()

    # fetchall() → busca todos os resultados e coloca numa lista.
   
    conexao.close()
    return gastos
# o return  devolve o resultado da função para quem chamou.

def buscar_por_categoria(categoria,):
    conexao = sqlite3.connect('financeiro.db')
    cursor = conexao.cursor()
    
    
    cursor.execute('SELECT * FROM gastos WHERE categoria = ?', (categoria,))
    gastos = cursor.fetchall()
    
    conexao.close()
    
    return gastos

def buscar_por_data(dia, mes, ano):
    conexao = sqlite3.connect('financeiro.db')
    cursor = conexao.cursor() 
    
    
    data_formatada = f'{ano}-{mes:02d}-{dia:02d}'
    cursor.execute('SELECT * FROM gastos WHERE data =?',(data_formatada,))
    gastos = cursor.fetchall()
    conexao.close()
   
    return gastos

def total_por_categoria():
    
    conexao = sqlite3.connect('financeiro.db')
    cursor = conexao.cursor()
    
    cursor.execute('SELECT categoria, SUM(valor) FROM gastos GROUP BY categoria')
    gastos = cursor.fetchall()
    conexao.close()
    
    return gastos

def total_do_mes(mes, ano):
    conexao = sqlite3.connect('financeiro.db')
    cursor = conexao.cursor()
    
    periodo = f'{ano}-{mes:02d}-%'
    
    
    
    cursor.execute('SELECT SUM(valor) FROM gastos WHERE data LIKE ?', (periodo,))
    
    gastos = cursor.fetchall()
    
    conexao.close()
    return gastos

def resetar_gastos():
    conexao = sqlite3.connect('financeiro.db')
    cursor  = conexao.cursor()
    cursor.execute('DELETE FROM gastos')
    conexao.commit()
    conexao.close()

    



    

    
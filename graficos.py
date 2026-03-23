import matplotlib.pyplot as plt

def grafico_pizza(dados):
  categorias = [d[0] for d in dados]
  valores    = [d[1] for d in dados]  
  plt.figure(figsize=(8, 6))
  cores = ['#4a7cf7', '#4ec9b0', '#dcdcaa', '#f44747', '#c586c0']
  plt.pie(valores, labels=categorias, autopct='%1.1f%%', colors=cores, startangle=90)
  plt.title('Gastos por categoria', fontsize=16, fontweight='bold')
  plt.show()
  
if __name__ == '__main__':
    from logica import total_por_categoria
    
    dados = total_por_categoria()
    grafico_pizza(dados)
    
def grafico_barras(dados):
  meses  = [d[0] for d in dados]
  valores = [d[1] for d in dados]
    
  plt.figure(figsize=(10, 6))
  plt.bar(meses, valores, color='#4a7cf7')
  plt.title('Gastos por mês', fontsize=16, fontweight='bold')
  plt.xlabel('Mês')
  plt.ylabel('Valor (R$)')
  plt.show()
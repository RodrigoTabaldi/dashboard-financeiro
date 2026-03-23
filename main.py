import flet as ft

from database import criar_banco
from logica import salvar_gasto, buscar_todos, total_por_categoria, resetar_gastos
from graficos import grafico_pizza, grafico_barras


def main(page: ft.Page):
    page.title   = "Dashboard Financeiro"
    page.bgcolor = "#0f0f1a"
    page.padding = 20

    # ---------------------------------------------------------
    # CAMPOS DO FORMULÁRIO
    # ---------------------------------------------------------
    campo_descricao = ft.TextField(label="Descrição", expand=True)
    campo_valor     = ft.TextField(label="Valor (R$)", width=150)
    campo_categoria = ft.TextField(label="Categoria", expand=True)
    campo_data      = ft.TextField(label="Data (DD/MM/AAAA)", width=180)

    # ---------------------------------------------------------
    # AÇÕES DOS BOTÕES
    # ---------------------------------------------------------
    def salvar(e):
        if not campo_descricao.value or not campo_valor.value or not campo_categoria.value or not campo_data.value:
            page.snack_bar = ft.SnackBar(ft.Text("Preencha todos os campos!"), bgcolor="#f44747")
            page.snack_bar.open = True
            page.update()
            return

        try:
            salvar_gasto(
                campo_descricao.value,
                float(campo_valor.value.replace(',', '.')),
                campo_categoria.value,
                campo_data.value
            )
            campo_descricao.value = ""
            campo_valor.value     = ""
            campo_categoria.value = ""
            campo_data.value      = ""
            page.snack_bar = ft.SnackBar(ft.Text("✅ Gasto salvo!"), bgcolor="#1e4a2e")
            page.snack_bar.open = True
            page.update()
        except ValueError:
            page.snack_bar = ft.SnackBar(ft.Text("❌ Valor inválido!"), bgcolor="#f44747")
            page.snack_bar.open = True
            page.update()

    def ver_grafico(e):
        dados = total_por_categoria()
        if not dados:
            page.snack_bar = ft.SnackBar(ft.Text("Nenhum gasto cadastrado!"), bgcolor="#f44747")
            page.snack_bar.open = True
            page.update()
            return
        grafico_pizza(dados)

    def ver_barras(e):
        dados = total_por_categoria()
        if not dados:
            page.snack_bar = ft.SnackBar(ft.Text("Nenhum gasto cadastrado!"), bgcolor="#f44747")
            page.snack_bar.open = True
            page.update()
            return
        grafico_barras(dados)

    def resetar(e):
        resetar_gastos()
        page.snack_bar = ft.SnackBar(ft.Text("✅ Dados resetados!"), bgcolor="#1e4a2e")
        page.snack_bar.open = True
        page.update()

    # ---------------------------------------------------------
    # BOTÕES
    # ---------------------------------------------------------
    btn_salvar  = ft.ElevatedButton("💾 Salvar gasto",    on_click=salvar,      bgcolor="#4a7cf7", color="white")
    btn_grafico = ft.ElevatedButton("🍕 Gráfico pizza",   on_click=ver_grafico, bgcolor="#4ec9b0", color="white")
    btn_barras  = ft.ElevatedButton("📊 Gráfico barras",  on_click=ver_barras,  bgcolor="#dcdcaa", color="#0f0f1a")
    btn_reset   = ft.ElevatedButton("🗑 Resetar dados",   on_click=resetar,     bgcolor="#f44747", color="white")

    # ---------------------------------------------------------
    # MONTA A TELA
    # ---------------------------------------------------------
    page.add(
        ft.Text("💰 Dashboard Financeiro", size=24, weight=ft.FontWeight.BOLD, color="#4a7cf7"),
        ft.Text("Controle seus gastos pessoais", size=13, color="#8899aa"),
        ft.Divider(),
        ft.Text("Cadastrar gasto", size=16, color="#e0e0e0"),
        ft.Row([campo_descricao, campo_valor], spacing=12),
        ft.Row([campo_categoria, campo_data], spacing=12),
        ft.Row([btn_salvar], spacing=12),
        ft.Divider(),
        ft.Text("Relatórios", size=16, color="#e0e0e0"),
        ft.Row([btn_grafico, btn_barras, btn_reset], spacing=12),
    )


if __name__ == '__main__':
    criar_banco()
    ft.app(target=main)
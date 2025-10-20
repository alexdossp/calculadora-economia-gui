"""
Calculadora de Metas Financeiras (GUI - Tkinter)
Autor: Alex dos Santos Pereira
Descrição: Calcula quanto economizar por mês, semana e dia para atingir uma meta financeira.
Requisitos: Python 3.x (sem bibliotecas externas)
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime

APP_TITLE = "Calculadora de Metas Financeiras"
APP_WIDTH = 480
APP_HEIGHT = 420


def format_real(valor: float) -> str:
    """Formata número no padrão brasileiro: R$ 1.234,56"""
    s = f"{valor:,.2f}"
    return "R$ " + s.replace(",", "X").replace(".", ",").replace("X", ".")


class CalculadoraEconomiaGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.resizable(False, False)
        # Centraliza a janela
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (APP_WIDTH // 2)
        y = (self.winfo_screenheight() // 2) - (APP_HEIGHT // 2)
        self.geometry(f"{APP_WIDTH}x{APP_HEIGHT}+{x}+{y}")

        self._build_style()
        self._build_widgets()
        self.bind("<Return>", lambda e: self.calcular())

    def _build_style(self):
        style = ttk.Style(self)
        # Tenta um tema moderno, volta pro padrão se não existir
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure("Title.TLabel", font=("Segoe UI", 16, "bold"))
        style.configure("Help.TLabel", font=("Segoe UI", 9))
        style.configure("TLabel", font=("Segoe UI", 11))
        style.configure("TButton", font=("Segoe UI", 11), padding=6)
        style.configure("TEntry", font=("Segoe UI", 11), padding=4)
        style.configure("Result.TLabel", font=("Segoe UI", 12, "bold"))

    def _build_widgets(self):
        container = ttk.Frame(self, padding=16)
        container.pack(fill="both", expand=True)

        # Título
        ttk.Label(container, text="Calculadora de Metas de Economia", style="Title.TLabel").pack(anchor="w")

        ttk.Label(
            container,
            text="Informe sua meta financeira e o prazo (em meses).",
            style="Help.TLabel",
        ).pack(anchor="w", pady=(2, 12))

        # Inputs
        form = ttk.Frame(container)
        form.pack(fill="x")

        ttk.Label(form, text="Meta total (R$):").grid(row=0, column=0, sticky="w", padx=(0, 8), pady=6)
        self.entry_meta = ttk.Entry(form)
        self.entry_meta.grid(row=0, column=1, sticky="ew", pady=6)
        self.entry_meta.insert(0, "5000")

        ttk.Label(form, text="Meses:").grid(row=1, column=0, sticky="w", padx=(0, 8), pady=6)
        self.entry_meses = ttk.Entry(form)
        self.entry_meses.grid(row=1, column=1, sticky="ew", pady=6)
        self.entry_meses.insert(0, "10")

        form.columnconfigure(1, weight=1)

        # Botões de ação
        actions = ttk.Frame(container)
        actions.pack(fill="x", pady=(10, 6))

        self.btn_calcular = ttk.Button(actions, text="Calcular (Enter)", command=self.calcular)
        self.btn_calcular.pack(side="left")

        ttk.Button(actions, text="Limpar", command=self.limpar).pack(side="left", padx=8)
        ttk.Button(actions, text="Salvar Relatório", command=self.salvar_relatorio).pack(side="left")
        ttk.Button(actions, text="Sair", command=self.destroy).pack(side="right")

        # Resultados
        sep = ttk.Separator(container)
        sep.pack(fill="x", pady=10)

        results = ttk.Frame(container)
        results.pack(fill="x")

        ttk.Label(results, text="Resultado:", style="Result.TLabel").grid(row=0, column=0, sticky="w", pady=(0, 8))

        self.lbl_meta = ttk.Label(results, text="Meta total: —")
        self.lbl_meta.grid(row=1, column=0, sticky="w", pady=2)

        self.lbl_tempo = ttk.Label(results, text="Tempo: —")
        self.lbl_tempo.grid(row=2, column=0, sticky="w", pady=2)

        self.lbl_mes = ttk.Label(results, text="Por mês: —")
        self.lbl_mes.grid(row=3, column=0, sticky="w", pady=2)

        self.lbl_semana = ttk.Label(results, text="Por semana (média 4/mes): —")
        self.lbl_semana.grid(row=4, column=0, sticky="w", pady=2)

        self.lbl_dia = ttk.Label(results, text="Por dia (média 30/mês): —")
        self.lbl_dia.grid(row=5, column=0, sticky="w", pady=2)

    def _ler_entradas(self):
        # Valida e retorna meta_total (float) e meses (int)
        try:
            meta_total = float(self.entry_meta.get().replace(",", "."))
            meses = int(self.entry_meses.get())
        except ValueError:
            raise ValueError("Por favor, digite números válidos. Ex.: meta 5000, meses 10.")
        if meta_total <= 0 or meses <= 0:
            raise ValueError("Os valores devem ser maiores que zero.")
        return meta_total, meses

    def calcular(self):
        try:
            meta_total, meses = self._ler_entradas()

            valor_mensal = meta_total / meses
            valor_semanal = meta_total / (meses * 4)   # média de 4 semanas/mês
            valor_diario = meta_total / (meses * 30)   # média de 30 dias/mês

            # Atualiza labels
            self.lbl_meta.config(text=f"Meta total: {format_real(meta_total)}")
            self.lbl_tempo.config(text=f"Tempo: {meses} meses")
            self.lbl_mes.config(text=f"Por mês: {format_real(valor_mensal)}")
            self.lbl_semana.config(text=f"Por semana (média 4/mes): {format_real(valor_semanal)}")
            self.lbl_dia.config(text=f"Por dia (média 30/mês): {format_real(valor_diario)}")

            # Guarda para relatório
            self._ultimo_resultado = {
                "meta_total": meta_total,
                "meses": meses,
                "valor_mensal": valor_mensal,
                "valor_semanal": valor_semanal,
                "valor_diario": valor_diario,
                "timestamp": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
            }

        except ValueError as e:
            messagebox.showerror("Entrada inválida", str(e))

    def limpar(self):
        self.entry_meta.delete(0, tk.END)
        self.entry_meses.delete(0, tk.END)
        self.lbl_meta.config(text="Meta total: —")
        self.lbl_tempo.config(text="Tempo: —")
        self.lbl_mes.config(text="Por mês: —")
        self.lbl_semana.config(text="Por semana (média 4/mes): —")
        self.lbl_dia.config(text="Por dia (média 30/mês): —")
        self._ultimo_resultado = None

    def salvar_relatorio(self):
        if not hasattr(self, "_ultimo_resultado") or not self._ultimo_resultado:
            messagebox.showinfo("Sem dados", "Calcule primeiro para gerar um relatório.")
            return

        r = self._ultimo_resultado
        conteudo = [
            "===== RELATÓRIO DE METAS DE ECONOMIA =====",
            f"Data/Hora: {r['timestamp']}",
            f"Meta total: {format_real(r['meta_total'])}",
            f"Tempo: {r['meses']} meses",
            f"Por mês: {format_real(r['valor_mensal'])}",
            f"Por semana (média 4/mes): {format_real(r['valor_semanal'])}",
            f"Por dia (média 30/mês): {format_real(r['valor_diario'])}",
            "",
            "Obs.: Cálculos de semana e dia usam médias (4 semanas e 30 dias por mês).",
        ]
        txt = "\n".join(conteudo)

        default_name = f"relatorio_economia_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            initialfile=default_name,
            filetypes=[("Arquivo de texto", "*.txt")],
            title="Salvar relatório como..."
        )
        if path:
            try:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(txt)
                messagebox.showinfo("Sucesso", f"Relatório salvo em:\n{path}")
            except OSError as e:
                messagebox.showerror("Erro ao salvar", f"Não foi possível salvar o arquivo.\n{e}")


if __name__ == "__main__":
    app = CalculadoraEconomiaGUI()
    app.mainloop()


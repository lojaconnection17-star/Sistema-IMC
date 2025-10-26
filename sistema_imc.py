import json
import os
from datetime import datetime
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import customtkinter as ctk
from PIL import Image, ImageTk
import sys

# Configurar aparência do customtkinter
ctk.set_appearance_mode("Dark")  # Modos: "Dark", "Light", "System"
ctk.set_default_color_theme("blue")  # Temas: "blue", "green", "dark-blue"

# Nome do arquivo para salvar os dados
ARQUIVO_DADOS = "dados_imc.json"

class SistemaIMC(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("🏋️ Academia do Abner - Sistema de IMC")
        self.geometry("1200x700")
        self.minsize(1000, 600)
        
        # Centralizar janela
        self.center_window()
        
        # Carregar dados
        self.alunos = self.carregar_dados()
        
        # Configurar layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Criar sidebar
        self.criar_sidebar()
        
        # Criar área principal
        self.criar_area_principal()
        
        # Atualizar estatísticas iniciais
        self.atualizar_estatisticas()
        
    def center_window(self):
        """Centraliza a janela na tela"""
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')
    
    def carregar_dados(self):
        """Carrega os dados salvos do arquivo"""
        try:
            if os.path.exists(ARQUIVO_DADOS):
                with open(ARQUIVO_DADOS, 'r', encoding='utf-8') as arquivo:
                    return json.load(arquivo)
            return []
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao carregar dados: {e}")
            return []
    
    def salvar_dados(self):
        """Salva os dados no arquivo"""
        try:
            with open(ARQUIVO_DADOS, 'w', encoding='utf-8') as arquivo:
                json.dump(self.alunos, arquivo, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao salvar dados: {e}")
            return False
    
    def criar_sidebar(self):
        """Cria a barra lateral com menu"""
        # Frame da sidebar
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(7, weight=1)
        
        # Logo/Título
        title_label = ctk.CTkLabel(
            self.sidebar, 
            text="🏋️ Academia do Abner", 
            font=ctk.CTkFont(size=20, weight="bold")
        )
        title_label.grid(row=0, column=0, padx=20, pady=20)
        
        # Botões do menu
        menu_buttons = [
            ("📊 Dashboard", self.mostrar_dashboard),
            ("👤 Cadastrar Aluno", self.mostrar_cadastro),
            ("📋 Listar Alunos", self.mostrar_lista),
            ("🔍 Buscar Aluno", self.mostrar_busca),
            ("📈 Estatísticas", self.mostrar_estatisticas),
            ("⚙️ Configurações", self.mostrar_configuracoes)
        ]
        
        for i, (text, command) in enumerate(menu_buttons, 1):
            btn = ctk.CTkButton(
                self.sidebar,
                text=text,
                command=command,
                font=ctk.CTkFont(size=14),
                height=40,
                corner_radius=10,
                fg_color="transparent",
                hover_color=("gray70", "gray30")
            )
            btn.grid(row=i, column=0, padx=20, pady=5, sticky="ew")
        
        # Modo de aparência
        self.appearance_label = ctk.CTkLabel(self.sidebar, text="Tema:", anchor="w")
        self.appearance_label.grid(row=8, column=0, padx=20, pady=(10, 0))
        
        self.appearance_mode = ctk.CTkOptionMenu(
            self.sidebar, 
            values=["Dark", "Light", "System"],
            command=self.mudar_aparencia
        )
        self.appearance_mode.grid(row=9, column=0, padx=20, pady=(0, 10))
        
        # Botão sair
        sair_btn = ctk.CTkButton(
            self.sidebar,
            text="🚪 Sair",
            command=self.sair,
            font=ctk.CTkFont(size=14),
            height=40,
            corner_radius=10,
            fg_color="#e74c3c",
            hover_color="#c0392b"
        )
        sair_btn.grid(row=10, column=0, padx=20, pady=20, sticky="ew")
    
    def criar_area_principal(self):
        """Cria a área principal do aplicativo"""
        self.main_frame = ctk.CTkFrame(self, corner_radius=10)
        self.main_frame.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(0, weight=1)
        
        # Frame de conteúdo
        self.content_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.content_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        self.content_frame.grid_columnconfigure(0, weight=1)
        self.content_frame.grid_rowconfigure(1, weight=1)
        
        # Título do conteúdo
        self.content_title = ctk.CTkLabel(
            self.content_frame,
            text="Bem-vindo ao Sistema de IMC",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        self.content_title.grid(row=0, column=0, padx=10, pady=(0, 20), sticky="w")
        
        # Área de conteúdo dinâmico
        self.content_area = ctk.CTkFrame(self.content_frame)
        self.content_area.grid(row=1, column=0, sticky="nsew")
        self.content_area.grid_columnconfigure(0, weight=1)
        self.content_area.grid_rowconfigure(0, weight=1)
        
        # Mostrar dashboard inicial
        self.mostrar_dashboard()
    
    def limpar_conteudo(self):
        """Limpa o conteúdo atual"""
        for widget in self.content_area.winfo_children():
            widget.destroy()
    
    def mostrar_dashboard(self):
        """Mostra o dashboard inicial"""
        self.limpar_conteudo()
        self.content_title.configure(text="📊 Dashboard")
        
        # Frame principal do dashboard
        dashboard_frame = ctk.CTkFrame(self.content_area, fg_color="transparent")
        dashboard_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        dashboard_frame.grid_columnconfigure(0, weight=1)
        
        # Cards de estatísticas
        stats_frame = ctk.CTkFrame(dashboard_frame)
        stats_frame.grid(row=0, column=0, sticky="ew", pady=(0, 20))
        stats_frame.grid_columnconfigure((0, 1, 2), weight=1)
        
        total_alunos = len(self.alunos)
        imc_medio = sum(aluno['imc'] for aluno in self.alunos) / total_alunos if total_alunos > 0 else 0
        
        # Card 1 - Total de Alunos
        card1 = ctk.CTkFrame(stats_frame, height=100)
        card1.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
        ctk.CTkLabel(card1, text="👥 Total de Alunos", font=ctk.CTkFont(size=16)).pack(pady=(10, 5))
        ctk.CTkLabel(card1, text=str(total_alunos), font=ctk.CTkFont(size=24, weight="bold")).pack(pady=5)
        
        # Card 2 - IMC Médio
        card2 = ctk.CTkFrame(stats_frame, height=100)
        card2.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
        ctk.CTkLabel(card2, text="📊 IMC Médio", font=ctk.CTkFont(size=16)).pack(pady=(10, 5))
        ctk.CTkLabel(card2, text=f"{imc_medio:.2f}", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=5)
        
        # Card 3 - Status
        card3 = ctk.CTkFrame(stats_frame, height=100)
        card3.grid(row=0, column=2, padx=10, pady=10, sticky="ew")
        ctk.CTkLabel(card3, text="✅ Status", font=ctk.CTkFont(size=16)).pack(pady=(10, 5))
        status = "Ativo" if total_alunos > 0 else "Aguardando dados"
        ctk.CTkLabel(card3, text=status, font=ctk.CTkFont(size=18, weight="bold")).pack(pady=5)
        
        # Botões de ação rápida
        action_frame = ctk.CTkFrame(dashboard_frame, fg_color="transparent")
        action_frame.grid(row=1, column=0, sticky="ew", pady=10)
        action_frame.grid_columnconfigure((0, 1, 2), weight=1)
        
        btn_cadastrar = ctk.CTkButton(
            action_frame,
            text="👤 Cadastrar Novo Aluno",
            command=self.mostrar_cadastro,
            height=50,
            font=ctk.CTkFont(size=16),
            fg_color="#2ecc71",
            hover_color="#27ae60"
        )
        btn_cadastrar.grid(row=0, column=0, padx=10, pady=5, sticky="ew")
        
        btn_listar = ctk.CTkButton(
            action_frame,
            text="📋 Ver Todos os Alunos",
            command=self.mostrar_lista,
            height=50,
            font=ctk.CTkFont(size=16)
        )
        btn_listar.grid(row=0, column=1, padx=10, pady=5, sticky="ew")
        
        btn_estatisticas = ctk.CTkButton(
            action_frame,
            text="📈 Ver Estatísticas",
            command=self.mostrar_estatisticas,
            height=50,
            font=ctk.CTkFont(size=16)
        )
        btn_estatisticas.grid(row=0, column=2, padx=10, pady=5, sticky="ew")
        
        # Últimos cadastros
        if self.alunos:
            recent_frame = ctk.CTkFrame(dashboard_frame)
            recent_frame.grid(row=2, column=0, sticky="nsew", pady=10)
            recent_frame.grid_columnconfigure(0, weight=1)
            
            ctk.CTkLabel(
                recent_frame, 
                text="🕒 Últimos Cadastros", 
                font=ctk.CTkFont(size=18, weight="bold")
            ).pack(pady=10)
            
            # Treeview para últimos cadastros
            columns = ("Nome", "IMC", "Classificação", "Data")
            tree = ttk.Treeview(recent_frame, columns=columns, show="headings", height=6)
            
            for col in columns:
                tree.heading(col, text=col)
                tree.column(col, width=120)
            
            # Adicionar últimos 5 alunos
            for aluno in list(reversed(self.alunos))[:5]:
                tree.insert("", "end", values=(
                    aluno['nome'],
                    aluno['imc'],
                    aluno['classificacao'],
                    aluno['data_cadastro']
                ))
            
            tree.pack(padx=10, pady=10, fill="both", expand=True)
    
    def mostrar_cadastro(self):
        """Mostra o formulário de cadastro"""
        self.limpar_conteudo()
        self.content_title.configure(text="👤 Cadastrar Novo Aluno")
        
        form_frame = ctk.CTkFrame(self.content_area)
        form_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        form_frame.grid_columnconfigure(1, weight=1)
        
        # Entrada do nome
        ctk.CTkLabel(form_frame, text="Nome completo:", font=ctk.CTkFont(size=14)).grid(
            row=0, column=0, padx=10, pady=10, sticky="w")
        entry_nome = ctk.CTkEntry(form_frame, placeholder_text="Digite o nome do aluno", height=40)
        entry_nome.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
        
        # Entrada do peso
        ctk.CTkLabel(form_frame, text="Peso (kg):", font=ctk.CTkFont(size=14)).grid(
            row=1, column=0, padx=10, pady=10, sticky="w")
        entry_peso = ctk.CTkEntry(form_frame, placeholder_text="Ex: 75.5", height=40)
        entry_peso.grid(row=1, column=1, padx=10, pady=10, sticky="ew")
        
        # Entrada da altura
        ctk.CTkLabel(form_frame, text="Altura (m):", font=ctk.CTkFont(size=14)).grid(
            row=2, column=0, padx=10, pady=10, sticky="w")
        entry_altura = ctk.CTkEntry(form_frame, placeholder_text="Ex: 1.75", height=40)
        entry_altura.grid(row=2, column=1, padx=10, pady=10, sticky="ew")
        
        # Frame para resultados
        result_frame = ctk.CTkFrame(form_frame)
        result_frame.grid(row=4, column=0, columnspan=2, padx=10, pady=20, sticky="ew")
        result_frame.grid_columnconfigure(0, weight=1)
        
        # Labels para resultados
        self.result_labels = {
            'imc': ctk.CTkLabel(result_frame, text="IMC: --", font=ctk.CTkFont(size=16)),
            'classificacao': ctk.CTkLabel(result_frame, text="Classificação: --", font=ctk.CTkFont(size=16)),
            'recomendacao': ctk.CTkLabel(result_frame, text="", font=ctk.CTkFont(size=14), wraplength=600)
        }
        
        self.result_labels['imc'].grid(row=0, column=0, padx=10, pady=5, sticky="w")
        self.result_labels['classificacao'].grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.result_labels['recomendacao'].grid(row=2, column=0, padx=10, pady=5, sticky="w")
        
        # Botões
        button_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        button_frame.grid(row=5, column=0, columnspan=2, padx=10, pady=10, sticky="ew")
        button_frame.grid_columnconfigure((0, 1), weight=1)
        
        btn_calcular = ctk.CTkButton(
            button_frame,
            text="📊 Calcular IMC",
            command=lambda: self.calcular_imc_preview(
                entry_nome.get(),
                entry_peso.get(),
                entry_altura.get()
            ),
            height=45,
            font=ctk.CTkFont(size=16)
        )
        btn_calcular.grid(row=0, column=0, padx=10, pady=5, sticky="ew")
        
        btn_salvar = ctk.CTkButton(
            button_frame,
            text="💾 Salvar Cadastro",
            command=lambda: self.salvar_aluno(
                entry_nome.get(),
                entry_peso.get(),
                entry_altura.get()
            ),
            height=45,
            font=ctk.CTkFont(size=16),
            fg_color="#2ecc71",
            hover_color="#27ae60"
        )
        btn_salvar.grid(row=0, column=1, padx=10, pady=5, sticky="ew")
    
    def calcular_imc_preview(self, nome, peso, altura):
        """Calcula o IMC para preview"""
        if not nome or not peso or not altura:
            messagebox.showwarning("Atenção", "Preencha todos os campos!")
            return
        
        try:
            peso_float = float(peso.replace(',', '.'))
            altura_float = float(altura.replace(',', '.'))
            
            if peso_float <= 0 or altura_float <= 0:
                messagebox.showerror("Erro", "Peso e altura devem ser maiores que zero!")
                return
            
            imc = peso_float / (altura_float ** 2)
            classificacao, recomendacao = self.classificar_imc(imc)
            
            # Atualizar labels
            self.result_labels['imc'].configure(text=f"IMC: {imc:.2f}")
            self.result_labels['classificacao'].configure(text=f"Classificação: {classificacao}")
            self.result_labels['recomendacao'].configure(text=f"Recomendação: {recomendacao}")
            
        except ValueError:
            messagebox.showerror("Erro", "Peso e altura devem ser números válidos!")
    
    def classificar_imc(self, imc):
        """Classifica o IMC e retorna recomendação"""
        if imc < 18.5:
            return "Abaixo do peso", "Recomenda-se acompanhamento nutricional"
        elif 18.5 <= imc < 25:
            return "Peso normal", "Parabéns! Mantenha hábitos saudáveis"
        elif 25 <= imc < 30:
            return "Sobrepeso", "Recomenda-se reeducação alimentar"
        elif 30 <= imc < 35:
            return "Obesidade Grau I", "Recomenda-se acompanhamento médico"
        elif 35 <= imc < 40:
            return "Obesidade Grau II", "Recomenda-se acompanhamento médico urgente"
        else:
            return "Obesidade Grau III", "Recomenda-se acompanhamento médico especializado"
    
    def salvar_aluno(self, nome, peso, altura):
        """Salva um novo aluno"""
        if not nome or not peso or not altura:
            messagebox.showwarning("Atenção", "Preencha todos os campos!")
            return
        
        try:
            peso_float = float(peso.replace(',', '.'))
            altura_float = float(altura.replace(',', '.'))
            
            if peso_float <= 0 or altura_float <= 0:
                messagebox.showerror("Erro", "Peso e altura devem ser maiores que zero!")
                return
            
            imc = peso_float / (altura_float ** 2)
            classificacao, recomendacao = self.classificar_imc(imc)
            
            aluno = {
                "nome": nome,
                "peso": peso_float,
                "altura": altura_float,
                "imc": round(imc, 2),
                "classificacao": classificacao,
                "recomendacao": recomendacao,
                "data_cadastro": datetime.now().strftime("%d/%m/%Y %H:%M")
            }
            
            self.alunos.append(aluno)
            if self.salvar_dados():
                messagebox.showinfo("Sucesso", f"Aluno {nome} cadastrado com sucesso!")
                self.mostrar_dashboard()
            else:
                messagebox.showerror("Erro", "Erro ao salvar dados!")
            
        except ValueError:
            messagebox.showerror("Erro", "Peso e altura devem ser números válidos!")
    
    def mostrar_lista(self):
        """Mostra a lista de alunos"""
        self.limpar_conteudo()
        self.content_title.configure(text="📋 Lista de Alunos")
        
        if not self.alunos:
            ctk.CTkLabel(
                self.content_area, 
                text="Nenhum aluno cadastrado ainda!",
                font=ctk.CTkFont(size=16)
            ).pack(expand=True)
            return
        
        # Frame para controles
        controls_frame = ctk.CTkFrame(self.content_area, fg_color="transparent")
        controls_frame.pack(fill="x", padx=10, pady=10)
        
        ctk.CTkLabel(controls_frame, text=f"Total de alunos: {len(self.alunos)}", 
                    font=ctk.CTkFont(size=14)).pack(side="left")
        
        # Treeview para lista de alunos
        tree_frame = ctk.CTkFrame(self.content_area)
        tree_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        columns = ("Nome", "Peso", "Altura", "IMC", "Classificação", "Data Cadastro")
        tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=15)
        
        # Configurar colunas
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=120)
        
        # Adicionar dados
        for aluno in self.alunos:
            tree.insert("", "end", values=(
                aluno['nome'],
                aluno['peso'],
                aluno['altura'],
                aluno['imc'],
                aluno['classificacao'],
                aluno['data_cadastro']
            ))
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def mostrar_busca(self):
        """Mostra a tela de busca"""
        self.limpar_conteudo()
        self.content_title.configure(text="🔍 Buscar Aluno")
        
        search_frame = ctk.CTkFrame(self.content_area)
        search_frame.pack(fill="both", expand=True, padx=20, pady=20)
        search_frame.grid_columnconfigure(0, weight=1)
        
        # Campo de busca
        ctk.CTkLabel(search_frame, text="Digite o nome do aluno:", 
                    font=ctk.CTkFont(size=16)).pack(pady=10)
        
        search_entry = ctk.CTkEntry(search_frame, placeholder_text="Nome do aluno...", height=40)
        search_entry.pack(fill="x", padx=50, pady=10)
        
        btn_buscar = ctk.CTkButton(
            search_frame,
            text="🔍 Buscar",
            command=lambda: self.buscar_aluno_interface(search_entry.get()),
            height=40,
            font=ctk.CTkFont(size=16)
        )
        btn_buscar.pack(pady=10)
        
        # Área de resultados
        self.resultados_frame = ctk.CTkFrame(search_frame)
        self.resultados_frame.pack(fill="both", expand=True, padx=10, pady=20)
        self.resultados_frame.grid_columnconfigure(0, weight=1)
    
    def buscar_aluno_interface(self, nome_busca):
        """Busca aluno na interface"""
        # Limpar resultados anteriores
        for widget in self.resultados_frame.winfo_children():
            widget.destroy()
        
        if not nome_busca:
            ctk.CTkLabel(self.resultados_frame, text="Digite um nome para buscar").pack(expand=True)
            return
        
        encontrados = [aluno for aluno in self.alunos if nome_busca.lower() in aluno['nome'].lower()]
        
        if not encontrados:
            ctk.CTkLabel(self.resultados_frame, text="Nenhum aluno encontrado").pack(expand=True)
            return
        
        ctk.CTkLabel(self.resultados_frame, text=f"Encontrados: {len(encontrados)} aluno(s)", 
                    font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)
        
        for aluno in encontrados:
            aluno_frame = ctk.CTkFrame(self.resultados_frame)
            aluno_frame.pack(fill="x", padx=10, pady=5)
            aluno_frame.grid_columnconfigure(1, weight=1)
            
            ctk.CTkLabel(aluno_frame, text=aluno['nome'], font=ctk.CTkFont(size=14, weight="bold")).grid(
                row=0, column=0, sticky="w", padx=10, pady=5)
            ctk.CTkLabel(aluno_frame, text=f"IMC: {aluno['imc']} ({aluno['classificacao']})").grid(
                row=0, column=1, sticky="w", padx=10, pady=5)
            ctk.CTkLabel(aluno_frame, text=f"Cadastro: {aluno['data_cadastro']}").grid(
                row=1, column=0, columnspan=2, sticky="w", padx=10, pady=2)
    
    def mostrar_estatisticas(self):
        """Mostra estatísticas"""
        self.limpar_conteudo()
        self.content_title.configure(text="📈 Estatísticas")
        
        if not self.alunos:
            ctk.CTkLabel(self.content_area, text="Nenhum dado disponível").pack(expand=True)
            return
        
        stats_frame = ctk.CTkFrame(self.content_area)
        stats_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Calcular estatísticas
        total_alunos = len(self.alunos)
        imc_medio = sum(aluno['imc'] for aluno in self.alunos) / total_alunos
        
        classificacoes = {}
        for aluno in self.alunos:
            classificacao = aluno['classificacao']
            classificacoes[classificacao] = classificacoes.get(classificacao, 0) + 1
        
        # Exibir estatísticas
        ctk.CTkLabel(stats_frame, text=f"👥 Total de Alunos: {total_alunos}", 
                    font=ctk.CTkFont(size=16)).pack(pady=10)
        ctk.CTkLabel(stats_frame, text=f"📊 IMC Médio: {imc_medio:.2f}", 
                    font=ctk.CTkFont(size=16)).pack(pady=10)
        
        ctk.CTkLabel(stats_frame, text="📋 Distribuição:", 
                    font=ctk.CTkFont(size=16, weight="bold")).pack(pady=20)
        
        for classificacao, quantidade in classificacoes.items():
            percentual = (quantidade / total_alunos) * 100
            ctk.CTkLabel(stats_frame, 
                        text=f"• {classificacao}: {quantidade} alunos ({percentual:.1f}%)",
                        font=ctk.CTkFont(size=14)).pack(pady=2)
        
        # Botão para gerar gráfico
        btn_grafico = ctk.CTkButton(
            stats_frame,
            text="📊 Gerar Gráfico",
            command=self.gerar_grafico,
            height=40,
            font=ctk.CTkFont(size=16),
            fg_color="#9b59b6",
            hover_color="#8e44ad"
        )
        btn_grafico.pack(pady=20)
    
    def gerar_grafico(self):
        """Gera gráfico de distribuição"""
        if not self.alunos:
            return
        
        classificacoes = {}
        for aluno in self.alunos:
            classificacao = aluno['classificacao']
            classificacoes[classificacao] = classificacoes.get(classificacao, 0) + 1
        
        plt.figure(figsize=(10, 6))
        bars = plt.bar(classificacoes.keys(), classificacoes.values(), 
                      color=['#ff6b6b', '#4ecdc4', '#45b7d1', '#96ceb4', '#feca57', '#ff9ff3'])
        
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height)}', ha='center', va='bottom')
        
        plt.title('Distribuição de IMC - Academia do Abner')
        plt.xlabel('Classificação')
        plt.ylabel('Número de Alunos')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
    
    def mostrar_configuracoes(self):
        """Mostra tela de configurações"""
        self.limpar_conteudo()
        self.content_title.configure(text="⚙️ Configurações")
        
        config_frame = ctk.CTkFrame(self.content_area)
        config_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(config_frame, text="Configurações do Sistema", 
                    font=ctk.CTkFont(size=18, weight="bold")).pack(pady=20)
        
        # Botão exportar dados
        btn_exportar = ctk.CTkButton(
            config_frame,
            text="📤 Exportar Dados",
            command=self.exportar_dados,
            height=40,
            font=ctk.CTkFont(size=16)
        )
        btn_exportar.pack(pady=10)
        
        # Botão limpar dados
        btn_limpar = ctk.CTkButton(
            config_frame,
            text="🗑️ Limpar Todos os Dados",
            command=self.limpar_dados,
            height=40,
            font=ctk.CTkFont(size=16),
            fg_color="#e74c3c",
            hover_color="#c0392b"
        )
        btn_limpar.pack(pady=10)
        
        # Informações do sistema
        info_frame = ctk.CTkFrame(config_frame)
        info_frame.pack(fill="x", padx=50, pady=20)
        
        ctk.CTkLabel(info_frame, text="ℹ️ Informações do Sistema", 
                    font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)
        ctk.CTkLabel(info_frame, text=f"Total de alunos cadastrados: {len(self.alunos)}").pack(pady=2)
        ctk.CTkLabel(info_frame, text="Desenvolvido para Academia do Abner").pack(pady=2)
        ctk.CTkLabel(info_frame, text="Sistema de Gestão de IMC v2.0").pack(pady=2)
    
    def exportar_dados(self):
        """Exporta dados para CSV"""
        try:
            from tkinter import filedialog
            file_path = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
            )
            
            if file_path:
                import csv
                with open(file_path, 'w', newline='', encoding='utf-8') as file:
                    writer = csv.writer(file)
                    writer.writerow(['Nome', 'Peso', 'Altura', 'IMC', 'Classificação', 'Data Cadastro'])
                    for aluno in self.alunos:
                        writer.writerow([
                            aluno['nome'],
                            aluno['peso'],
                            aluno['altura'],
                            aluno['imc'],
                            aluno['classificacao'],
                            aluno['data_cadastro']
                        ])
                messagebox.showinfo("Sucesso", f"Dados exportados para: {file_path}")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao exportar: {e}")
    
    def limpar_dados(self):
        """Limpa todos os dados"""
        if messagebox.askyesno("Confirmar", "Tem certeza que deseja limpar TODOS os dados?\nEsta ação não pode ser desfeita!"):
            self.alunos = []
            self.salvar_dados()
            messagebox.showinfo("Sucesso", "Todos os dados foram removidos!")
            self.mostrar_dashboard()
    
    def atualizar_estatisticas(self):
        """Atualiza as estatísticas do sistema"""
        # Pode ser usado para atualizações em tempo real se necessário
        pass
    
    def mudar_aparencia(self, nova_aparencia):
        """Muda o tema da aplicação"""
        ctk.set_appearance_mode(nova_aparencia)
    
    def sair(self):
        """Fecha a aplicação"""
        if messagebox.askokcancel("Sair", "Deseja realmente sair do sistema?"):
            self.destroy()

# Funções auxiliares (mantidas para compatibilidade)
def validar_peso(peso):
    try:
        peso_float = float(peso)
        if peso_float <= 0 or peso_float > 300:
            return False, "Peso deve ser entre 0.1 e 300 kg"
        return True, peso_float
    except ValueError:
        return False, "Peso deve ser um número válido"

def validar_altura(altura):
    try:
        altura_float = float(altura)
        if altura_float <= 0 or altura_float > 3:
            return False, "Altura deve ser entre 0.1 e 3.0 metros"
        return True, altura_float
    except ValueError:
        return False, "Altura deve ser um número válido"

def calcular_imc(peso, altura):
    return peso / (altura ** 2)

if __name__ == "__main__":
    try:
        app = SistemaIMC()
        app.mainloop()
    except Exception as e:
        print(f"Erro ao iniciar aplicação: {e}")
        messagebox.showerror("Erro", f"Erro ao iniciar aplicação: {e}")
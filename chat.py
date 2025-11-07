import tkinter as tk
from tkinter import scrolledtext, messagebox
import time
import threading
from datetime import datetime
import random

class ChatBotApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("ChatBot TI - Login")
        self.root.geometry("350x250")
        self.root.configure(bg='#fff0f5')
        
        
        self.credentials = {
            "admin": "123456",
            "user": "senha123", 
            "ti": "tec2024"
        }
        
        self.current_user = None
        self.dark_mode = False
        self.setup_login_screen()

    def setup_login_screen(self):
        """Tela de login ROSINHA"""
        self.clear_screen()
        
        main_frame = tk.Frame(self.root, bg='#fff0f5', padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
      
        title = tk.Label(main_frame, text="💖 ChatBot TI", 
                        font=("Arial", 16, "bold"), bg='#fff0f5', fg='#d63384')
        title.pack(pady=10)
        
        
        tk.Label(main_frame, text="👤 Usuário:", font=("Arial", 10), 
                bg='#fff0f5', fg='#c71585').pack(anchor='w', pady=(10, 0))
        
        self.user_entry = tk.Entry(main_frame, font=("Arial", 11), 
                                  width=25, bg='#fffafa', relief='solid', bd=1,
                                  highlightbackground='#ff69b4', highlightthickness=1)
        self.user_entry.pack(fill=tk.X, pady=5, ipady=5)
       
        tk.Label(main_frame, text="🔒 Senha:", font=("Arial", 10), 
                bg='#fff0f5', fg='#c71585').pack(anchor='w', pady=(10, 0))
        
        self.pass_entry = tk.Entry(main_frame, font=("Arial", 11), show='*',
                                  width=25, bg='#fffafa', relief='solid', bd=1,
                                  highlightbackground='#ff69b4', highlightthickness=1)
        self.pass_entry.pack(fill=tk.X, pady=5, ipady=5)
        
        
        login_btn = tk.Button(main_frame, text="✨ Entrar", command=self.login,
                             font=("Arial", 11, "bold"), bg='#ff69b4', fg='white',
                             relief='flat', width=15, height=1,
                             activebackground='#db7093')
        login_btn.pack(pady=20)
        
       
        help_text = tk.Label(main_frame, 
                            text="admin/123456 • user/senha123 • ti/tec2024",
                            font=("Arial", 8), bg='#fff0f5', fg='#d8bfd8')
        help_text.pack()
        
        self.user_entry.focus()
        self.user_entry.bind("<Return>", lambda e: self.pass_entry.focus())
        self.pass_entry.bind("<Return>", lambda e: self.login())

    def login(self):
        """Faz login"""
        user = self.user_entry.get()
        pwd = self.pass_entry.get()
        
        if user in self.credentials and self.credentials[user] == pwd:
            self.current_user = user
            self.setup_chat_screen()
        else:
            messagebox.showerror("Erro", "Usuário ou senha incorretos!")

    def setup_chat_screen(self):
        """Tela do chat ROSINHA"""
        self.clear_screen()
        self.root.title(f"ChatBot TI - {self.current_user}")
        self.root.geometry("700x600")
        self.apply_theme()
        
        
        main_frame = tk.Frame(self.root, bg=self.get_bg_color())
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
 
        header_frame = tk.Frame(main_frame, bg=self.get_header_color(), height=50)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="💖 ChatBot TI", 
                font=("Arial", 14, "bold"), bg=self.get_header_color(), fg='white').pack(side=tk.LEFT, padx=15, pady=13)
        
       
        controls_frame = tk.Frame(header_frame, bg=self.get_header_color())
        controls_frame.pack(side=tk.RIGHT, padx=15, pady=13)
        
        tk.Button(controls_frame, text="🌓 Tema", command=self.toggle_theme,
                 bg='white', fg='#d63384', font=("Arial", 9)).pack(side=tk.LEFT, padx=5)
        
        tk.Label(controls_frame, text=f"👤 {self.current_user}", 
                font=("Arial", 10, "bold"), bg=self.get_header_color(), fg='white').pack(side=tk.LEFT, padx=10)
        
    
        self.chat_area = scrolledtext.ScrolledText(
            main_frame,
            wrap=tk.WORD,
            font=("Arial", 10),
            bg=self.get_chat_bg(),
            fg=self.get_text_color(),
            state=tk.DISABLED,
            relief='solid',
            bd=1
        )
        self.chat_area.pack(fill=tk.BOTH, expand=True, pady=5)
        
        input_frame = tk.Frame(main_frame, bg=self.get_bg_color())
        input_frame.pack(fill=tk.X, pady=10)
        
        self.message_entry = tk.Entry(input_frame, font=("Arial", 11),
                                     bg=self.get_input_bg(), fg=self.get_text_color(),
                                     relief='solid', bd=1)
        self.message_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10), ipady=8)
        self.message_entry.bind("<Return>", lambda e: self.send_message())
        
        tk.Button(input_frame, text="🧹 Limpar", command=self.clear_chat,
                 bg='#ff1493', fg='white', font=("Arial", 10)).pack(side=tk.RIGHT, padx=(5, 0))
        
        tk.Button(input_frame, text="🚀 Enviar", command=self.send_message,
                 bg='#c71585', fg='white', font=("Arial", 10)).pack(side=tk.RIGHT)
        
        self.add_message("Bot", "💖 Olá! Sou sua assistente de TI! Posso ajudar com:\n\n• 🤖 Programação e desenvolvimento\n• 🌐 Redes e infraestrutura  \n• 🔒 Segurança e proteção\n• ☁️ Cloud computing\n• 💾 Bancos de dados\n\nPergunte qualquer coisa sobre tecnologia! ✨", False)
        self.message_entry.focus()

    def add_message(self, sender, message, is_user=True):
        """Adiciona mensagem com estilo rosa"""
        self.chat_area.config(state=tk.NORMAL)
        
        timestamp = datetime.now().strftime("%H:%M")
        
        if is_user:
            icon = "👤"
            name = self.current_user
            tag_name = "user_name"
            tag_msg = "user_msg"
            bg_color = "#ff69b4"
            text_color = "white"
        else:
            icon = "🤖"
            name = sender
            tag_name = "bot_name" 
            tag_msg = "bot_msg"
            bg_color = "#fff0f5" if not self.dark_mode else "#4a2f4a"
            text_color = "#d63384" if not self.dark_mode else "#f8c8dc"
        
        
        self.chat_area.insert(tk.END, f"\n{icon} {name} ({timestamp}):\n", tag_name)
        self.chat_area.insert(tk.END, f"{message}\n", tag_msg)
        
        
        self.chat_area.tag_configure(tag_name, font=("Arial", 9, "bold"), 
                                   foreground=bg_color if is_user else "#d63384")
        
        self.chat_area.tag_configure(tag_msg, 
                                   background=bg_color,
                                   foreground=text_color,
                                   relief='raised',
                                   borderwidth=1,
                                   font=("Arial", 10),
                                   wrap=tk.WORD,
                                   spacing1=5,
                                   spacing2=2,
                                   spacing3=5,
                                   lmargin1=10,
                                   lmargin2=10,
                                   rmargin=10)
        
        self.chat_area.config(state=tk.DISABLED)
        self.chat_area.see(tk.END)
        

    def send_message(self):
        """Envia mensagem"""
        msg = self.message_entry.get().strip()
        if not msg:
            return
            
        self.add_message(self.current_user, msg, True)
        self.message_entry.delete(0, tk.END)
        
       
        threading.Thread(target=self.generate_response, args=(msg,), daemon=True).start()

    def generate_response(self, user_msg):
        """Gera respostas MUITO MELHORES sobre TI"""
        time.sleep(1.2)
        
        respostas = {
            "python": """🐍 **Python - A Linguagem Versátil!**

✨ **Onde é usado:**
• 🤖 **Inteligência Artificial** - TensorFlow, PyTorch, scikit-learn
• 🌐 **Desenvolvimento Web** - Django, Flask, FastAPI  
• 📊 **Data Science** - Pandas, NumPy, análise de dados
• ⚡ **Automação** - Scripts, bots, tarefas repetitivas
• 🎮 **Jogos** - Pygame, aplicações gráficas

💡 **Por que aprender?**
→ Sintaxe super simples e legível
→ Comunidade gigantesca no mundo todo
→ Ideal para iniciantes e profissionais
→ Muitas oportunidades de emprego

🔥 **Salário médio:** R$ 6.000 - R$ 12.000""",

            "java": """☕ **Java - O Gigante Corporativo!**

🏢 **Aplicações principais:**
• 🏦 **Sistemas bancários** - Transações financeiras
• 📱 **Android** - Apps mobile nativos
• 🌐 **Aplicações web** - Spring Boot, Jakarta EE
• 📊 **Big Data** - Hadoop, processamento de dados
• 🏭 **Sistemas empresariais** - ERP, CRM

⚡ **Características:**
→ "Write once, run anywhere" (WORA)
→ Orientação a objetos poderosa
→ Segurança e estabilidade
→ Performance excelente

💰 **Salário médio:** R$ 7.000 - R$ 15.000""",

            "javascript": """🌐 **JavaScript - O Rei da Web!**

🚀 **Ecossistema completo:**
• ⚛️ **Frontend** - React, Vue, Angular
• 🖥️ **Backend** - Node.js, Express, NestJS  
• 📱 **Mobile** - React Native, Ionic
• 🎯 **Full Stack** - Uma linguagem para tudo!

💡 **Recursos modernos:**
→ ES6+ (arrow functions, destructuring)
→ Async/await para operações assíncronas
→ TypeScript para tipagem estática
→ NPM - maior biblioteca do mundo

🔥 **Salário médio:** R$ 5.000 - R$ 10.000""",

            "html": """📄 **HTML5 - A Base da Web Moderna!**

🎨 **Recursos essenciais:**
• 🏗️ **Elementos semânticos** - header, section, article
• 🎭 **APIs nativas** - geolocalização, armazenamento
• 📱 **Design responsivo** - adapta a qualquer tela
• ♿ **Acessibilidade** - todos podem usar

🚀 **Integração perfeita:**
→ CSS3 para estilização linda
→ JavaScript para interatividade
→ PWA (Progressive Web Apps)
→ SEO-friendly naturalmente""",

            "css": """🎨 **CSS3 - Estilização Profissional!**

✨ **Recursos incríveis:**
• 🎯 **Flexbox** - layouts flexíveis e responsivos
• 🔲 **Grid** - layouts complexos com facilidade
• 🎭 **Animações** - transições suaves e efeitos
• 🎪 **Variáveis CSS** - cores e valores reutilizáveis

💡 **Frameworks populares:**
→ Bootstrap - rápido e responsivo
→ Tailwind CSS - utilitário primeiro
→ Sass/SCSS - CSS com superpoderes""",

            "react": """⚛️ **React - Interface Moderna!**

🌟 **Vantagens principais:**
• 🔄 **Componentes reutilizáveis** - escreva uma vez, use sempre
• ⚡ **Virtual DOM** - performance incrível
• 🎯 **Hooks** - useState, useEffect, useContext
• 📦 **Ecossistema rico** - Redux, React Router, Material-UI

🚀 **Onde é usado:**
→ Facebook, Instagram, WhatsApp Web
→ Netflix, Airbnb, Uber
→ Muitas startups e empresas grandes""",

            "docker": """🐳 **Docker - Containerização!**

💡 **O que são containers?**
→ Ambientes isolados e consistentes
→ Aplicação + dependências empacotadas
→ Funciona igual em qualquer lugar

✨ **Benefícios:**
• 🚀 **Deploy rápido** - segundos para subir aplicações
• 📦 **Consistência** - funciona igual no dev e produção
• ⚡ **Eficiência** - menos recursos que VMs
• 🔄 **Escalabilidade** - fácil de replicar""",

            "sql": """🗄️ **SQL - Linguagem de Banco de Dados!**

📊 **O que você pode fazer:**
• 💾 **Armazenar dados** - informações estruturadas
• 🔍 **Consultar dados** - SELECT, WHERE, ORDER BY
• ✏️ **Manipular dados** - INSERT, UPDATE, DELETE
• 📈 **Analisar dados** - GROUP BY, JOIN, subqueries

🏆 **Bancos populares:**
→ MySQL - mais usado no mundo
→ PostgreSQL - avançado e open source
→ SQL Server - Microsoft
→ Oracle - enterprise""",

            "rede": """🌐 **Redes de Computadores!**

🔧 **Conceitos essenciais:**
• 📡 **TCP/IP** - protocolo da internet
• 🌍 **DNS** - traduz nomes para IPs
• 🛡️ **Firewall** - protege sua rede
• 🔒 **VPN** - conexão segura remota

💡 **O que um network admin faz:**
→ Configura roteadores e switches
→ Gerencia segurança da rede
→ Monitora tráfego e performance
→ Soluciona problemas de conectividade""",

            "segurança": """🔒 **Segurança da Informação!**

🛡️ **Proteções essenciais:**
• 🔐 **Criptografia** - SSL/TLS, dados protegidos
• 👤 **Autenticação** - senhas fortes, 2 fatores
• 🚫 **Firewalls** - bloqueia acessos não autorizados
• 📊 **Monitoramento** - detecta invasões rapidamente

💡 **Dicas importantes:**
→ Atualize sempre seus sistemas
→ Use senhas diferentes para cada serviço
→ Cuidado com phishing e emails suspeitos
→ Faça backups regularmente""",

            "carreira": """💼 **Carreira em TI - Dicas!**

🎯 **Como começar:**
• 🎓 **Aprenda o básico** - lógica, HTML, CSS, JavaScript
• 💻 **Escolha uma especialização** - frontend, backend, dados, etc.
• 🏆 **Faça projetos práticos** - portfolio no GitHub
• 🔍 **Busque estágios** - experiência real é crucial

💰 **Áreas com alta demanda:**
→ Desenvolvimento Full Stack
→ Ciência de Dados e IA
→ Segurança da Informação
→ DevOps e Cloud Computing

🔥 **Dica:** Networking é tão importante quanto habilidades técnicas!"""
        }
        
    
        user_lower = user_msg.lower()
        response = None
        
        relacionadas = {
            "programação": "python",
            "código": "python",
            "desenvolver": "javascript", 
            "site": "html",
            "web": "javascript",
            "aplicativo": "react",
            "container": "docker",
            "banco de dados": "sql",
            "dados": "sql",
            "hacker": "segurança",
            "emprego": "carreira",
            "trabalho": "carreira",
            "salário": "carreira"
        }
        
        for key, value in respostas.items():
            if key in user_lower:
                response = value
                break
        
        if not response:
            for word, topic in relacionadas.items():
                if word in user_lower:
                    response = respostas.get(topic)
                    break
        
    
        if not response:
            respostas_gerais = [
                "💖 **Dica Profissional:** Mantenha um portfolio no GitHub! Projetos reais valem mais que certificados!",
                
                "🚀 **Tech Trends 2024:** IA Generativa, Computação Quântica, Edge Computing, Zero Trust Security!",
                
                "💰 **Dica de Carreira:** Especialize-se em Cloud + Security = Salário até 2x maior!",
                
                "⚡ **Performance:** Cache, CDN e lazy loading podem melhorar velocidade em 300%!",
                
                "🔒 **Segurança:** Autenticação em 2 fatores previne 99% dos ataques! Implemente agora!",
                
                "☁️ **Cloud:** Estratégia multi-cloud evita dependência de um único provedor!",
                
                "🐳 **DevOps:** Kubernetes + Docker + CI/CD = deploys consistentes e confiáveis!",
                
                "🤖 **IA:** Todo desenvolvedor precisa saber integrar APIs de IA hoje em dia!",
                
                "🎯 **Mercado:** Full Stack Developers são os mais procurados atualmente!",
                
                "💡 **Aprendizado:** Aprenda fazendo projetos! Teoria é importante, mas prática é essencial!"
            ]
            response = random.choice(respostas_gerais)
        
        self.root.after(0, lambda: self.add_message("Bot", response, False))

    def clear_chat(self):
        """Limpa o chat"""
        self.chat_area.config(state=tk.NORMAL)
        self.chat_area.delete(1.0, tk.END)
        self.chat_area.config(state=tk.DISABLED)
        self.add_message("Bot", "🧹 Chat limpo! Pronta para novas perguntas sobre TI! 💖", False)

    def toggle_theme(self):
        """Alterna tema"""
        self.dark_mode = not self.dark_mode
        self.setup_chat_screen()

    def apply_theme(self):
        """Aplica o tema"""
        self.root.configure(bg=self.get_bg_color())

    def get_bg_color(self):
        return "#2d1b2d" if self.dark_mode else "#fff0f5"
    
    def get_header_color(self):
        return "#4a2f4a" if self.dark_mode else "#ff69b4"
    
    def get_chat_bg(self):
        return "#1a101a" if self.dark_mode else "white"
    
    def get_text_color(self):
        return "#f8c8dc" if self.dark_mode else "black"
    
    def get_input_bg(self):
        return "#4a2f4a" if self.dark_mode else "white"

    def clear_screen(self):
        """Limpa a tela"""
        for widget in self.root.winfo_children():
            widget.destroy()

    def run(self):
        """Inicia o app"""
        self.root.mainloop()


if __name__ == "__main__":
    app = ChatBotApp()
    app.run()
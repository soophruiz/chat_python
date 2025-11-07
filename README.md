# 🤖 Chatbot Inteligente com Tkinter  

## 🧩 Descrição do Projeto  
Este projeto é uma **aplicação desktop em Python** desenvolvida com **Tkinter**, que simula um chatbot inteligente semelhante ao **ChatGPT**.  
O sistema possui **login**, **modo claro/escuro**, interface moderna e exibição personalizada de mensagens com **ícones e nomes de usuário**.  

O chatbot responde a perguntas sobre **assuntos de TI**, utilizando uma lógica condicional simulada localmente.  

---

## 🎯 Objetivos da Atividade  
Desenvolver uma aplicação interativa aplicando conceitos de **interface gráfica (GUI)**, **UX/UI**, **autenticação local**, e **boas práticas de modularização** em Python.  

---

## 🧠 Competências Desenvolvidas  
- Criação de interfaces gráficas com **Tkinter**.  
- Implementação de **autenticação local (login e senha)**.  
- Aplicação de conceitos de **UX/UI** (modo escuro e claro, ícones, layout limpo).  
- Simulação de chat com **respostas automáticas ou IA local**.  
- Organização e **modularização de código Python**.  

---

## 🖥️ Funcionalidades  

### 🔐 Tela de Login  
- Campos: **Usuário** e **Senha**.  
- Validação com credenciais pré-definidas no código.  
- Exibição de mensagem de erro para login inválido.  
- Acesso à tela principal quando o login é válido.  

### 💬 Tela Principal (Chat)  
- Caixa de texto com **scroll** para exibir a conversa.  
- Campo de entrada para digitar mensagens.  
- Botões funcionais:
  - **Enviar:** envia a mensagem e gera uma resposta automática.  
  - **Limpar:** limpa todo o histórico da conversa.  
  - **Alternar Tema:** muda entre **modo claro** e **modo escuro**.  

### 🧍 Exibição de Mensagens  
- Nome e ícone do **usuário** antes de sua mensagem.  
- Nome e ícone do **Chatbot** nas respostas.  
- Estilos diferentes para cada tipo de mensagem (cor, alinhamento, espaçamento).  

### 🤖 Resposta Inteligente  
- Chatbot responde sobre **temas de Tecnologia da Informação (TI)**.  
- As respostas são geradas por **condições simples (simulação de IA local)**.  
- Pequeno **atraso na resposta**, simulando o “raciocínio” da IA.  

---

## ⚙️ Tecnologias Utilizadas  
- **Python 3.x**  
- **Tkinter** → para a interface gráfica  
- **Pillow (PIL)** → para manipular ícones e imagens  
- **time** → para simular o atraso nas respostas  

---

## 📦 Instalação e Execução  

### 1️⃣ Clonar o repositório  
```bash
git clone https://github.com/SEU_USUARIO/chatbot-tkinter.git
```

### 2️⃣ Acessar a pasta do projeto  
```bash
cd chatbot-tkinter
```

### 3️⃣ Instalar dependências  
```bash
pip install pillow
```

### 4️⃣ Executar o programa  
```bash
python main.py
```

---

## 🗂️ Estrutura do Projeto  

```
📁 chatbot-tkinter/
│
├── main.py               # Arquivo principal da aplicação
├── login.py              # Tela de login
├── chat.py               # Tela principal do chat
├── assets/
│   ├── user_icon.png     # Ícone do usuário
│   ├── bot_icon.png      # Ícone do chatbot
│
└── README.md             # Documentação do projeto
```

---

## 🖼️ Demonstrações  

### Tela de Login  
![Tela de Login](login.png)

### Tela do Chat (Modo Claro)  
![Tela Chat Claro](light.png)

### Tela do Chat (Modo Escuro)  
![Tela Chat Escuro](dark.png)

---

## 🧰 Exemplo de Credenciais  

| Usuário | Senha |
|----------|--------|
| admin    | 1234   |
| teste    | 1234   |

---

## 💡 Exemplos de Perguntas que o Chatbot Responde  

| Pergunta | Resposta |
|-----------|-----------|
| O que é Python? | Python é uma linguagem de programação de alto nível e fácil leitura. |
| O que é HTML? | HTML é a linguagem de marcação usada para estruturar páginas web. |
| O que é Inteligência Artificial? | É o campo da computação que cria sistemas capazes de aprender e tomar decisões. |

---


---

## 🏁 Licença  
Este projeto é de uso educacional e não possui fins comerciais.  

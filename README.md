# 📊 System Log Analyzer

Projeto desenvolvido em Python para análise de logs de sistema, armazenamento em MySQL, geração de relatórios e gráficos.

Este projeto foi criado com foco em:
- Engenharia de Software
- Análise de Dados
- Backend
- Automação
- Banco de Dados

---

# 🚀 Funcionalidades

✅ Leitura automática de arquivos `.log`  
✅ Identificação de logs:
- INFO
- WARNING
- ERROR

✅ Contagem de eventos  
✅ Extração de IPs  
✅ Geração de relatórios automáticos  
✅ Geração de gráficos com Matplotlib  
✅ Armazenamento dos logs em MySQL  
✅ Estrutura profissional para GitHub  

---

# 🛠️ Tecnologias Utilizadas

- Python
- MySQL
- MySQL Workbench
- Matplotlib
- Regex
- Git
- GitHub

---

# 📁 Estrutura do Projeto

```bash
LOG-ANALYZER/
│
├── logs/
│   └── system.log
│
├── reports/
│   └── report.txt
│
├── charts/
│   └── errors.png
│
├── database/
│   └── schema.sql
│
├── assets/
│   ├── terminal.png
│   └── mysql.png
│
├── .env
├── .gitignore
├── main.py
├── analyzer.py
├── database.py
├── requirements.txt
└── README.md
```

---

# ⚙️ Instalação do Projeto

# 1️⃣ Clonar o repositório

```bash
git clone https://github.com/SEU-USUARIO/log-analyzer.git
```

---

# 2️⃣ Entrar na pasta do projeto

```bash
cd log-analyzer
```

---

# 3️⃣ Instalar as dependências

```bash
pip install -r requirements.txt
```

---

# 🗄️ Configuração do MySQL

# 1️⃣ Instalar MySQL

Baixe:
- MySQL Server
- MySQL Workbench

https://dev.mysql.com/downloads/

---

# 2️⃣ Criar banco de dados

Abra o MySQL Workbench e execute:

```sql
CREATE DATABASE logsystem;

USE logsystem;

CREATE TABLE logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    log_date VARCHAR(50),
    log_level VARCHAR(20),
    message TEXT
);
```

Ou execute o arquivo:

```bash
database/schema.sql
```

---

# 🔒 Configuração do arquivo .env

Crie um arquivo chamado:

```bash
.env
```

Na pasta principal do projeto.

---

# Adicione:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=SUA_SENHA
DB_NAME=logsystem
```

Exemplo:

```env
DB_PASSWORD=123456
```

---

# 📄 Arquivo .gitignore

Crie:

```bash
.gitignore
```

Adicione:

```bash
.env
```

Isso impede que sua senha seja enviada ao GitHub.

---

# ▶️ Como Executar

No terminal:

```bash
python main.py
```

---

# 📊 O que o sistema faz

O projeto:

✅ Lê logs automaticamente  
✅ Detecta erros  
✅ Conta eventos  
✅ Salva dados no MySQL  
✅ Gera relatório  
✅ Gera gráfico  

---

# 📄 Exemplo de Log

Arquivo:

```bash
logs/system.log
```

Conteúdo:

```txt
2026-05-01 10:15:32 INFO User login successful IP=192.168.0.1
2026-05-01 10:16:02 ERROR Database connection failed
2026-05-01 10:17:45 WARNING CPU usage high
2026-05-01 10:18:11 INFO User logout successful
2026-05-01 10:19:01 ERROR Timeout error in service
```

---

# 📈 Resultado Esperado

## Terminal

```txt
📊 Resumo: Counter({'INFO': 2, 'ERROR': 2, 'WARNING': 1})

❌ Erros:
2026-05-01 10:16:02 ERROR Database connection failed

2026-05-01 10:19:01 ERROR Timeout error in service

✅ Logs salvos no MySQL!
```

---

# 📊 Gráfico Gerado

O sistema gera automaticamente um gráfico mostrando a quantidade de logs por nível.

![Gráfico de Logs](charts/errors.png)

---

# 💻 Resultado no Terminal

Após executar o sistema, o terminal exibirá o resumo da análise.

![Terminal](assets/terminal.png)

---

# 🗄️ Resultado no MySQL

Os logs também são armazenados automaticamente no banco de dados MySQL.

![MySQL](assets/mysql.png)

---

# 📄 Relatório

Será criado automaticamente:

```bash
reports/report.txt
```

---

# 🗄️ Consultando dados no MySQL

No MySQL Workbench:

```sql
USE logsystem;

SELECT * FROM logs;
```

Buscar apenas erros:

```sql
SELECT * FROM logs
WHERE log_level = 'ERROR';
```

---

# 🧠 Conceitos Aplicados

Este projeto utiliza:

- Manipulação de arquivos
- Programação Orientada a Objetos
- Banco de Dados Relacional
- Expressões Regulares
- Visualização de Dados
- Automação
- Organização de projetos
- Versionamento com Git

---

# 🔥 Melhorias Futuras

- Dashboard Web com Flask
- API REST
- Login de usuários
- Upload de logs
- Docker
- AWS
- IA para detecção de anomalias
- Sistema em tempo real

---

# 🚀 Como subir no GitHub

# Inicializar Git

```bash
git init
```

---

# Adicionar arquivos

```bash
git add .
```

---

# Commit

```bash
git commit -m "Projeto análise de logs"
```

---

# Conectar ao GitHub

```bash
git remote add origin LINK_DO_REPOSITORIO
```

---

# Enviar projeto

```bash
git branch -M main
git push -u origin main
```

---

# 👩‍💻 Desenvolvedora

Desenvolvido por Alianny Rissato 🚀

Projeto acadêmico/profissional para estudos de:
- Python
- Banco de Dados
- Engenharia de Software
- Análise de Logs

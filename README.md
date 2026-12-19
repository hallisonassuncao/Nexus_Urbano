# 🏙️ NEXUS URBANO
### Plataforma Inteligente de Gestão e Monitoramento Urbano

<p align="center">
  <strong>Gestão urbana inteligente, organização operacional e acompanhamento de demandas em um só lugar.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Django-Framework-092E20?style=for-the-badge&logo=django&logoColor=white" />
  <img src="https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white" />
  <img src="https://img.shields.io/badge/Status-Desenvolvimento-2563EB?style=for-the-badge" />
</p>

---

## 📌 Sobre o Projeto

O **NEXUS URBANO** é uma aplicação web full stack desenvolvida para centralizar o registro, o gerenciamento e o acompanhamento de demandas urbanas, proporcionando maior organização das atividades operacionais e apoio ao planejamento de serviços.

A plataforma permite administrar solicitações, organizar equipes de trabalho, planejar ordens de serviço e acompanhar indicadores por meio de um dashboard gerencial.

O sistema foi desenvolvido com foco em usabilidade, organização das informações, controle operacional e apresentação visual moderna.

**Projeto acadêmico demonstrativo**, desenvolvido para fins de estudo, prática de desenvolvimento web e composição de portfólio.

## 🎯 Objetivos

- Centralizar informações relacionadas às demandas urbanas.
- Facilitar o acompanhamento de solicitações e prioridades.
- Organizar equipes e suas respectivas especialidades.
- Apoiar o planejamento e a execução de ordens de serviço.
- Disponibilizar indicadores para acompanhamento gerencial.
- Melhorar a visualização das atividades operacionais.

## 📸 Capturas de Tela

### 🔐 Tela de login
<p align="center">
  <img src="docs/screenshots/01-login.png" alt="Tela de login do Nexus Urbano" width="900" />
</p>

### 📊 Dashboard
<p align="center">
  <img src="docs/screenshots/02-dashboard.png" alt="Dashboard com indicadores e visão geral da operação" width="900" />
</p>

### 👥 Equipes
<p align="center">
  <img src="docs/screenshots/03-equipes.png" alt="Listagem de equipes operacionais" width="900" />
</p>

### 🛠️ Ordens de serviço
<p align="center">
  <img src="docs/screenshots/04-ordens-de-servico.png" alt="Listagem de ordens de serviço" width="900" />
</p>

## 🚀 Funcionalidades

### 📊 Dashboard Gerencial
- Indicadores gerais de demandas cadastradas.
- Visualização de situações e prioridades.
- Acompanhamento de solicitações recentes.
- Resumo de equipes e ordens de serviço.
- Painel centralizado para acompanhamento operacional.

### 📋 Gestão de Demandas
- Cadastro de novas solicitações.
- Consulta e visualização de registros.
- Pesquisa por protocolo, título e bairro.
- Filtros por situação.
- Edição e exclusão de demandas.
- Organização por categoria, prioridade e status.

### 👥 Gestão de Equipes
- Cadastro de equipes operacionais.
- Organização por especialidade.
- Consulta das equipes cadastradas.
- Apoio à distribuição das atividades.

### 🛠️ Ordens de Serviço
- Planejamento de atividades operacionais.
- Associação de serviços às equipes.
- Acompanhamento das ordens cadastradas.
- Organização das informações de execução.

### 🔐 Segurança e Administração
- Autenticação de usuários.
- Controle de sessão.
- Painel administrativo do Django.
- Gerenciamento dos dados pelo ambiente administrativo.
- Registro de atividades operacionais.

### 📱 Interface
- Layout responsivo.
- Navegação por menu lateral.
- Dashboard com indicadores visuais.
- Componentes adaptados para desktop, tablet e celular.

## 🧰 Tecnologias Utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal |
| Django | Framework backend |
| SQLite | Banco de dados |
| HTML5 | Estrutura das páginas |
| CSS3 | Estilização e responsividade |
| JavaScript | Interatividade da interface |
| Git e GitHub | Versionamento e hospedagem do código |

## 📂 Estrutura do Projeto

```text
Nexus_Urbano/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── urbano/
│   ├── management/
│   │   └── commands/
│   │       └── seed_demo.py
│   ├── migrations/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── templates/
│   ├── base.html
│   ├── registration/
│   │   └── login.html
│   └── urbano/
│       ├── dashboard.html
│       ├── requests.html
│       ├── teams.html
│       ├── orders.html
│       ├── form.html
│       └── confirm_delete.html
│
├── static/
│   ├── css/
│   │   └── app.css
│   └── js/
│       └── app.js
│
├── docs/
│   └── screenshots/
│
├── requirements.txt
├── manage.py
├── LICENSE
└── README.md
```

## ⚙️ Requisitos

- Python 3.10 ou superior.
- pip.
- Windows 10 ou 11.
- Git (opcional, para clonar o repositório).

## 💻 Instalação e Execução — Windows

**1. Clone o repositório**

```powershell
git clone https://github.com/hallisonassuncao/Nexus_Urbano.git
```

**2. Entre na pasta do projeto**

```powershell
cd Nexus_Urbano
```

**3. Crie o ambiente virtual**

```powershell
py -m venv .venv
```

**4. Ative o ambiente virtual**

```powershell
.\.venv\Scripts\Activate.ps1
```

**5. Instale as dependências**

```powershell
python -m pip install -r requirements.txt
```

**6. Aplique as migrações e configure o banco**

```powershell
python manage.py migrate
```

**7. Crie o usuário administrador**

```powershell
python manage.py createsuperuser
```

**8. (Opcional) Insira dados demonstrativos**

```powershell
python manage.py seed_demo
```

**9. Inicie o servidor**

```powershell
python manage.py runserver
```

Acesse a aplicação:

```text
http://127.0.0.1:8000/
```

## 🌐 Acesso pela Rede Local

O sistema também pode ser acessado por outros dispositivos conectados à mesma rede local.

Execute o servidor utilizando:

```powershell
python manage.py runserver 0.0.0.0:8000
```

Consulte o endereço IPv4 do computador:

```powershell
ipconfig
```

Em outro dispositivo conectado à mesma rede, acesse:

```text
http://IP-DO-COMPUTADOR:8000/
```

Caso necessário, configure o Firewall do Windows para permitir a comunicação pela porta 8000.

> **Importante:** essa configuração é destinada a testes em redes confiáveis. Para publicação em produção, utilize servidor apropriado, HTTPS, `DEBUG=False`, variáveis de ambiente e configurações de segurança adequadas.

## 🔑 Painel Administrativo

O projeto utiliza o sistema administrativo integrado do Django.

Acesse:

```text
http://127.0.0.1:8000/admin/
```

Entre com as credenciais criadas durante a execução do comando `createsuperuser`.

## 🗄️ Banco de Dados

O NEXUS URBANO utiliza SQLite como banco de dados padrão.

As tabelas são criadas por meio das migrações do Django. Os dados ficam armazenados localmente, permitindo que o projeto seja executado sem a necessidade de instalar um servidor de banco de dados externo.

## 🧪 Dados Demonstrativos

O projeto disponibiliza o comando:

```powershell
python manage.py seed_demo
```

Esse comando permite inserir registros demonstrativos para facilitar a exploração das funcionalidades e a visualização do dashboard.

## 🔒 Considerações de Segurança

- As senhas são gerenciadas pelo sistema de autenticação do Django.
- As sessões são controladas pelo framework.
- O projeto não possui credenciais administrativas pré-configuradas.
- As configurações de desenvolvimento não devem ser utilizadas diretamente em produção.

## 👨‍💻 Desenvolvimento

Projeto desenvolvido com foco em:

- Desenvolvimento Full Stack.
- Programação com Python e Django.
- Construção de interfaces web responsivas.
- Modelagem e persistência de dados.
- Operações CRUD.
- Autenticação e gerenciamento de usuários.
- Organização de sistemas web.

## 📄 Licença e Finalidade

Projeto acadêmico demonstrativo, desenvolvido para fins educacionais.

Distribuído sob a licença MIT. Consulte o arquivo [LICENSE](LICENSE) para mais detalhes.

© 2026 Hallison Assunção

---

<p align="center">
  <strong>NEXUS URBANO</strong><br>
  Tecnologia, organização e inteligência a serviço da gestão urbana.
</p>

## 👨‍💻 Desenvolvedor

**Hallison Assunção**

Desenvolvedor Full Stack | Python | Django | JavaScript | Desenvolvimento Web

**GitHub:** [@hallisonassuncao](https://github.com/hallisonassuncao)

---

<p align="center">
  Desenvolvido por <strong>Hallison Assunção</strong> 🚀
  <br>
  <strong>NEXUS URBANO</strong> — Tecnologia, organização e inteligência a serviço da gestão urbana.
</p>


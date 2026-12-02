# Alerta+ — Front-end

Aplicação mobile desenvolvida com **React Native e Expo**, com o objetivo de facilitar o acionamento de serviços de emergência e o gerenciamento de contatos de confiança.

## Tecnologias utilizadas

- React Native
- Expo
- TypeScript
- Expo Router
- AsyncStorage
- Context API

## Funcionalidades

- Tela de cadastro e login de usuários.
- Autenticação integrada à API.
- Painel principal de emergência.
- Botões de acionamento rápido para:
  - Polícia Militar (190).
  - SAMU (192).
  - Corpo de Bombeiros (193).
- Cadastro, visualização, edição e exclusão de contatos.
- Armazenamento de mensagens personalizadas.
- Integração com o back-end para gerenciamento dos dados.
- Recursos de acessibilidade.

## Pré-requisitos

Antes de executar o projeto, é necessário possuir:

- Node.js instalado.
- npm instalado.
- Expo CLI através do NPX.
- Aplicativo Expo Go no dispositivo móvel (opcional).

## Instalação

Clone o repositório:

```bash
git clone URL_DO_REPOSITORIO
```

Acesse a pasta do projeto:

```bash
cd NOME_DA_PASTA
```

Instale as dependências:

```bash
npm install
```

## Configuração do endereço IP

**IMPORTANTE: antes de executar o projeto localmente, é necessário configurar o endereço IP da máquina que está executando o back-end.**

Localize no código-fonte a variável responsável pelo endereço da API:

```typescript
const API_URL = "http://SEU_IP:8000";
```

Substitua `SEU_IP` pelo endereço IPv4 da máquina onde o back-end está sendo executado.

Para descobrir o endereço IP no Windows, abra o Prompt de Comando e execute:

```bash
ipconfig
```

Localize o endereço IPv4 da conexão de rede utilizada.

Exemplo:

```typescript
const API_URL = "http://192.168.1.100:8000";
```

O endereço acima é apenas ilustrativo. Cada ambiente deverá utilizar seu próprio IP.

**Atenção:**
- O endereço deve apontar para a máquina que executa o back-end.
- O computador e o dispositivo móvel devem estar conectados à mesma rede local.
- Não utilize `localhost` no celular para acessar o back-end executado no computador.
- Caso o IP da máquina seja alterado, atualize também o endereço no front-end.

## Executando o projeto

Após instalar as dependências e configurar o endereço da API, execute:

```bash
npx expo start
```

O Expo disponibilizará um QR Code para acessar a aplicação.

É possível executar utilizando:

- Expo Go em um dispositivo Android ou iOS.
- Emulador Android.
- Expo Web, conforme a configuração do projeto.

## Integração com o back-end

O front-end realiza requisições HTTP para a API Alerta+, responsável pela autenticação e pelo gerenciamento dos contatos.

Para que a integração funcione corretamente, o back-end precisa estar em execução e acessível pela rede.

## Observações

- O endereço IP da API deve ser configurado individualmente em cada ambiente.
- As credenciais e configurações do Supabase não devem ser publicadas no repositório.
- Utilize as versões de dependências definidas no `package.json`.
- Para executar todas as funcionalidades, mantenha o back-end disponível.

---

**Alerta+ — Sua segurança em primeiro lugar.**

# Alerta+ — Back-end

API responsável pelo processamento das requisições, autenticação de usuários e gerenciamento de contatos da aplicação Alerta+.

Desenvolvida utilizando **Python e FastAPI**, com integração ao Supabase para autenticação e armazenamento de dados.

## Tecnologias utilizadas

- Python
- FastAPI
- Uvicorn
- Supabase
- PostgreSQL
- Python-dotenv

## Funcionalidades

- Cadastro de usuários.
- Autenticação por e-mail e senha.
- Integração com Supabase Auth.
- Geração e validação de tokens de autenticação.
- Cadastro de contatos.
- Listagem de contatos.
- Edição de contatos.
- Exclusão de contatos.
- Isolamento dos dados por usuário autenticado.
- Proteção de dados utilizando Row Level Security (RLS) no Supabase.
- Disponibilização dos arquivos estáticos do front-end, quando configurados.

## Pré-requisitos

Antes de executar o projeto, é necessário possuir:

- Python 3.11 ou superior.
- pip.
- Git.
- Conta e projeto configurados no Supabase.

## Instalação

Clone o repositório:

```bash
git clone URL_DO_REPOSITORIO
```

Acesse a pasta do projeto:

```bash
cd NOME_DA_PASTA
```

## Criando o ambiente virtual

No Windows:

```bash
python -m venv venv
```

Ative o ambiente virtual:

```bash
venv\Scripts\activate
```

No Linux ou macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

## Instalando as dependências

Com o ambiente virtual ativado, execute:

```bash
pip install -r requirements.txt
```

## Configuração das variáveis de ambiente

Na raiz do projeto, crie um arquivo chamado `.env`.

Adicione as seguintes variáveis:

```env
SUPABASE_URL=https://SEU-PROJETO.supabase.co
SUPABASE_KEY=SUA_CHAVE_PUBLICA
```

Substitua os valores pelos dados correspondentes ao seu projeto Supabase.

As credenciais podem ser encontradas no painel do Supabase, nas configurações de API do projeto.

**IMPORTANTE:**
- Utilize uma chave pública compatível com o projeto.
- Não utilize chaves `service_role` ou secret como credenciais comuns da aplicação.
- Nunca publique o arquivo `.env` no GitHub.
- Mantenha as credenciais protegidas.

## Configuração do endereço IP

**IMPORTANTE: para permitir o acesso do front-end ao back-end em uma rede local, o servidor precisa aceitar conexões externas à própria máquina.**

O endereço IP utilizado pelo front-end deve corresponder ao IPv4 da máquina que executa esta API.

Para descobrir o endereço IP no Windows, execute:

```bash
ipconfig
```

Localize o endereço IPv4 da conexão de rede utilizada.

Além disso, a configuração do CORS no `main.py` deve permitir a origem utilizada pelo front-end, especialmente quando executado pelo Expo Web.

A variável `CORS_ORIGINS`, quando utilizada, permite adicionar origens extras autorizadas, separadas por vírgula.

Exemplo:

```env
CORS_ORIGINS=http://192.168.1.100:8081,http://localhost:8081
```

Os endereços acima são ilustrativos. Configure as origens de acordo com seu ambiente.

**Importante:** o IP configurado no `API_URL` do front-end identifica o servidor back-end. Já as origens do CORS identificam de onde o navegador acessa o front-end. São configurações diferentes.

## Executando a API

Com as dependências instaladas e o arquivo `.env` configurado, execute na pasta onde está o `main.py`:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

A API ficará disponível na porta 8000.

Para acessar localmente pelo próprio computador:

```text
http://localhost:8000
```

Para acessar por outros dispositivos da rede:

```text
http://IP_DA_MAQUINA:8000
```

Substitua `IP_DA_MAQUINA` pelo IPv4 real do computador que executa a API.

Caso o acesso seja bloqueado, verifique as permissões do firewall do sistema operacional.

## Documentação da API

O FastAPI disponibiliza documentação interativa das rotas.

Após iniciar o servidor, acesse:

**Swagger UI:**

```text
http://localhost:8000/docs
```

**ReDoc:**

```text
http://localhost:8000/redoc
```

## Principais rotas

| Método | Endpoint | Descrição |
|---|---|---|
| POST | /cadastro | Cadastra um usuário |
| POST | /login | Realiza a autenticação |
| POST | /contatos/ | Cadastra um contato |
| GET | /contatos/ | Lista os contatos do usuário |
| PUT | /contatos/{contato_id} | Atualiza um contato |
| DELETE | /contatos/{contato_id} | Exclui um contato |
| GET | /health | Verifica o funcionamento da API |

As rotas de contatos exigem autenticação por token Bearer.

## Banco de dados e segurança

O projeto utiliza Supabase para autenticação e persistência de dados.

As tabelas utilizadas incluem:

- `usuarios`: informações dos usuários.
- `contatos`: contatos cadastrados pelos usuários.
- `registros`: registros associados aos usuários.

A segurança do banco de dados utiliza Row Level Security (RLS), garantindo que as operações sejam limitadas aos dados pertencentes ao usuário autenticado, conforme as políticas configuradas.

## Observações importantes

- O back-end deve estar em execução para que o front-end consiga realizar requisições.
- O endereço IP pode mudar de acordo com a rede utilizada.
- Em ambientes locais, o endereço IP precisa ser atualizado no front-end.
- O firewall deve permitir conexões na porta 8000 quando outros dispositivos precisarem acessar a API.
- Nunca compartilhe arquivos `.env` ou credenciais privadas.

---

**Alerta+ — Sua segurança em primeiro lugar.**

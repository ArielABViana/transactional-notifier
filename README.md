🚀 Transactional Notifier API
Este projeto é um microserviço de alto desempenho desenvolvido para a squad de Comunicações Transacionais. Ele é responsável por processar disparos de mensagens (SMS, Email, Push) em tempo real, utilizando uma arquitetura orientada a eventos para garantir escalabilidade e resiliência.

🛠️ Tecnologias Utilizadas

Linguagem: Python 3.11 

Framework: FastAPI (Assíncrono para alta performance)


Gerenciamento de Pacotes: Poetry 


Mensageria: Apache Kafka (Desacoplamento e resiliência) 


Infraestrutura: Docker, Kubernetes e Terraform (IaC) 

🏗️ Arquitetura e Design
O projeto segue princípios de Clean Code e SOLID, organizado no padrão src layout para garantir a separação de responsabilidades:


API (Producer): Recebe requisições via REST e as publica no Kafka imediatamente.


Resiliência: O uso de filas garante que nenhuma notificação seja perdida, mesmo em picos de tráfego ou instabilidade de provedores externos.


Escalabilidade: Configurado para rodar em clusters Kubernetes com suporte a auto-scaling.

🚀 Como Rodar o Projeto
Pré-requisitos
Docker e Docker Compose instalado.

Poetry instalado localmente (opcional para desenvolvimento).

Execução via Docker Compose
Para subir todo o stack (API + Kafka + Zookeeper) de uma só vez:

Bash
docker-compose up --build
A API estará disponível em http://localhost:8000.

Instalação para Desenvolvimento
Bash
# Instalar dependências
poetry install

# Entrar no ambiente virtual
poetry shell

# Rodar a API localmente
uvicorn src.transational_notifier.main:app --reload
☁️ Infraestrutura (IaC)
A pasta infra/terraform contém os manifestos para provisionar os recursos necessários na AWS, como filas SQS e buckets de auditoria.

🧪 Testes
Para garantir a qualidade e evitar regressões:

Bash
pytest
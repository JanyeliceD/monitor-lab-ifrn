# Monitoramento de Laboratórios de Informática (IFRN/CN)

Protótipo desenvolvido no contexto do Trabalho de Conclusão de Curso (TCC) **Monitoramento de Laboratórios de Informática com Software Livre: Um Estudo de Caso no IFRN/CN**.

O sistema tem como objetivo auxiliar no acompanhamento de comandos executados em laboratórios de informática, comparando as ocorrências registradas em log com os comandos previamente cadastrados para cada aula.

## O que foi implementado até o momento

- **Aplicação web em Django (`aulas`):** cadastro e gerenciamento de aulas (`Aula`) e de seus respectivos comandos previstos (`ComandoPrevisto`), utilizando banco de dados SQLite.
- **Agente de análise (`agente_linux/monitor_comandos.py`):** script em Python integrado ao ORM do Django que:
  - busca a aula ativa para um laboratório e horário específicos;
  - carrega os comandos previstos para essa aula;
  - extrai usuário e comando de linhas de log por meio de expressão regular;
  - identifica se cada comando está **previsto na aula** (`previsto_na_aula`);
  - contabiliza ocorrências em uma janela de tempo configurável para sinalizar **repetições** (`repetitivo`).

## Tecnologias utilizadas

- Python 3.13
- Django
- SQLite

## Como executar localmente

1. Ative o ambiente virtual do projeto:
   ```bash
   source .venv/bin/activate

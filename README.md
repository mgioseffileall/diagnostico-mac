# diagnostico-mac

Programa em Python que roda um diagnóstico completo do macOS e gera um relatório em Markdown.

## O que ele verifica

| Seção | Informações |
|---|---|
| 💻 Sistema | Chip e versão do macOS |
| 🔋 Bateria | Ciclos, condição, capacidade máxima, carga atual e saúde (✅ ⚠️ ❌) |
| 🖥️ Hardware | Memória RAM |
| 💾 Disco | Espaço total, usado, livre e porcentagem de uso (✅ ⚠️ ❌) |
| 🔒 Segurança | Firewall, Gatekeeper e FileVault |
| 🌐 Conexão | Acesso à internet |

## Requisitos

- macOS
- Python 3

Não precisa instalar nenhuma biblioteca: o programa usa só módulos que já vêm com o Python (`subprocess`, `shutil` e `datetime`).

## Como usar

```bash
python3 diagnostico.py
```

O relatório é salvo na pasta de onde o comando foi executado, com data e hora no nome:

```
relatorio_2026-12-13_0159.md
```

## Exemplo de relatório

```markdown
# Relatório de Diagnóstico do Sistema

Data e hora: 2026-12-13 01:59:00

## 💻 Sistema

- Chip: Apple M5
- macOS: 27.2.1

## 🔋 Bateria

- Carga atual (%): 64
- Ciclos da bateria: 8
- Condição da bateria: Normal
- Capacidade máxima da bateria: 100%
- Saúde da bateria: 100% ✅

## 💾 Disco

- Uso do disco: 31% ✅
```

## Limites dos avisos

| Item | ✅ | ⚠️ | ❌ |
|---|---|---|---|
| Uso do disco | abaixo de 80% | 80% a 89% | 90% ou mais |
| Saúde da bateria | 80% ou mais | 70% a 79% | abaixo de 70% |

Em Macs sem bateria (iMac, Mac mini, Mac Studio), a seção da bateria mostra "não disponível" em vez de quebrar o programa.

## Como o código é organizado

Cada seção do relatório é uma função (`verificar_sistema()`, `verificar_bateria()` etc.) que roda os comandos e devolve uma lista de linhas. Para adicionar uma seção nova, basta criar uma função nesse formato e incluir uma linha no dicionário `relatorio`.

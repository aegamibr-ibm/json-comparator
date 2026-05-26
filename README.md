# JSON Comparator & Merger

Uma aplicação completa para comparar e mesclar arquivos JSON, com interface gráfica (GUI) e linha de comando (CLI).

## 📋 Funcionalidades

- ✅ **Comparação de Arquivos JSON**: Identifica registros duplicados e únicos entre dois arquivos
- ✅ **Merge Inteligente**: Mescla arquivos eliminando duplicatas
- ✅ **Comparação Profunda**: Compara objetos JSON complexos usando hash SHA256
- ✅ **Suporte a JSON Aninhado**: Detecta automaticamente estruturas aninhadas (ex: data.chartData.items)
- ✅ **Relatórios Detalhados**: Gera relatórios com estatísticas completas
- ✅ **Interface Gráfica**: GUI intuitiva usando tkinter
- ✅ **Interface CLI**: Linha de comando para automação
- ✅ **Tratamento de Erros**: Validação robusta de arquivos e dados
- ✅ **Performance**: Otimizado para arquivos grandes usando hash maps

## 🚀 Instalação

### Requisitos

- Python 3.7 ou superior
- tkinter (geralmente incluído com Python)

### Instalação

```bash
# Clone ou baixe o projeto
cd json-compare

# Não há dependências externas - usa apenas biblioteca padrão do Python!
```

## 💻 Uso

### Interface Gráfica (GUI)

Execute a aplicação GUI:

```bash
python gui_app.py
```

**Passos:**
1. Clique em "Browse..." para selecionar o primeiro arquivo JSON
2. Clique em "Browse..." para selecionar o segundo arquivo JSON
3. Clique em "Browse..." para definir o arquivo de saída
4. Escolha uma operação:
   - **Compare Files**: Apenas compara os arquivos
   - **Merge Files**: Mescla os arquivos
   - **Compare & Merge**: Executa ambas operações e gera relatório

### Interface de Linha de Comando (CLI)

#### Comparar Arquivos

```bash
python cli_app.py compare examples/file1.json examples/file2.json
```

Com saída detalhada:
```bash
python cli_app.py compare examples/file1.json examples/file2.json -v
```

#### Mesclar Arquivos

```bash
python cli_app.py merge examples/file1.json examples/file2.json -o merged.json
```

#### Comparar e Mesclar

```bash
python cli_app.py compare-merge examples/file1.json examples/file2.json -o merged.json
```

Este comando gera:
- `merged.json`: Arquivo mesclado
- `merged_report.txt`: Relatório detalhado

## 📁 Estrutura do Projeto

```
json-compare/
├── json_comparator.py    # Módulo principal com lógica de comparação
├── gui_app.py           # Interface gráfica
├── cli_app.py           # Interface de linha de comando
├── requirements.txt     # Dependências (vazio - usa stdlib)
├── README.md           # Esta documentação
├── examples/           # Arquivos de exemplo
│   ├── file1.json
│   └── file2.json
└── tests/             # Testes (opcional)
```

## 🔍 Como Funciona

### Algoritmo de Comparação

1. **Carregamento**: Lê e valida os arquivos JSON
2. **Hashing**: Converte cada registro em hash SHA256 para comparação eficiente
3. **Comparação**: Usa operações de conjunto para identificar:
   - Registros únicos do arquivo 1
   - Registros únicos do arquivo 2
   - Registros duplicados (presentes em ambos)
4. **Merge**: Combina registros únicos, eliminando duplicatas
5. **Relatório**: Gera estatísticas detalhadas

### Comparação Profunda

A aplicação usa `json.dumps(obj, sort_keys=True)` para garantir que objetos JSON idênticos sejam reconhecidos, independentemente da ordem das chaves.

## 📊 Exemplos de Dados

A aplicação suporta **dois formatos de JSON**:

### Formato 1: Array Direto (file1.json, file2.json)
```json
[
  {
    "id": 1,
    "name": "João Silva",
    "email": "joao.silva@email.com",
    "age": 28,
    "city": "São Paulo",
    "department": "TI"
  },
  {
    "id": 3,
    "name": "Pedro Oliveira",
    "email": "pedro.oliveira@email.com",
    "age": 25,
    "city": "Belo Horizonte",
    "department": "Vendas"
  }
]
```

### Formato 2: JSON Aninhado (techxchange_file1.json, techxchange_file2.json)
```json
{
  "data": {
    "responseCode": "0",
    "responseMessage": "Success",
    "chartData": {
      "name": "Session Overview",
      "items": [
        {
          "status": "New",
          "code": "TEC-3842",
          "title": "Enterprise Agentic AI",
          "session type": "Technology Breakout",
          "country": "Brazil"
        },
        {
          "status": "Approved",
          "code": "TEC-3801",
          "title": "Cloud Native Development",
          "session type": "Workshop",
          "country": "Brazil"
        }
      ]
    }
  }
}
```

**A aplicação detecta automaticamente o formato e extrai os items!**

Padrões suportados:
- `data.chartData.items` (formato TechXchange)
- `data.items`
- `chartData.items`
- `items`
- `results`
- Array direto `[...]`

### Resultado do Merge
```json
[
  {
    "id": 1,
    "name": "João Silva",
    "email": "joao.silva@email.com",
    "age": 28,
    "city": "São Paulo",
    "department": "TI"
  },
  {
    "id": 3,
    "name": "Pedro Oliveira",
    "email": "pedro.oliveira@email.com",
    "age": 25,
    "city": "Belo Horizonte",
    "department": "Vendas"
  },
  {
    "id": 9,
    "name": "Lucas Rodrigues",
    "email": "lucas.rodrigues@email.com",
    "age": 26,
    "city": "Recife",
    "department": "TI"
  }
]
```

**Estatísticas:**
- Total no Arquivo 1: 2 registros
- Total no Arquivo 2: 2 registros
- Duplicatas removidas: 1 (id: 3)
- Registros únicos no merge: 3

## 🛠️ Módulos

### json_comparator.py

Módulo principal contendo a classe `JSONComparator`:

**Métodos principais:**
- `load_json_file(filepath)`: Carrega e valida arquivo JSON
- `compare_files(file1_data, file2_data)`: Compara dois conjuntos de dados
- `merge_files(file1_data, file2_data)`: Mescla dados removendo duplicatas
- `generate_report(comparison_results, stats)`: Gera relatório detalhado
- `save_json_file(data, filepath)`: Salva dados em arquivo JSON
- `save_report(report, filepath)`: Salva relatório em arquivo texto

### gui_app.py

Interface gráfica usando tkinter:

**Características:**
- Seleção de arquivos via diálogo
- Botões para diferentes operações
- Área de texto para exibir resultados
- Barra de status
- Tratamento de erros com mensagens amigáveis

### cli_app.py

Interface de linha de comando usando argparse:

**Comandos:**
- `compare`: Compara dois arquivos
- `merge`: Mescla dois arquivos
- `compare-merge`: Executa ambas operações

## ⚠️ Tratamento de Erros

A aplicação trata os seguintes erros:

- ✅ Arquivo não encontrado
- ✅ JSON inválido
- ✅ JSON que não é uma lista/array
- ✅ Permissões de arquivo
- ✅ Erros de escrita

## 🎯 Performance

**Otimizações:**
- Uso de hash maps (dicionários) para comparação O(n)
- Hash SHA256 para comparação rápida de objetos complexos
- Operações de conjunto para identificar diferenças
- Processamento em memória para arquivos grandes

**Complexidade:**
- Comparação: O(n + m) onde n e m são os tamanhos dos arquivos
- Merge: O(n + m)
- Espaço: O(n + m)

## 📝 Formato do Relatório

```
======================================================================
JSON COMPARISON AND MERGE REPORT
======================================================================

SUMMARY:
  Total records in File 1: 8
  Total records in File 2: 7
  Unique records after merge: 12
  Duplicates removed: 3

DETAILED ANALYSIS:
  Records only in File 1: 5
  Records only in File 2: 4
  Common records (duplicates): 3

SAMPLE UNIQUE RECORDS FROM FILE 1 (first 3):
  1. {"id": 1, "name": "João Silva", ...}
  2. {"id": 2, "name": "Maria Santos", ...}
  3. {"id": 6, "name": "Juliana Almeida", ...}

======================================================================
```

## 🧪 Testes

Para testar a aplicação com os arquivos de exemplo:

```bash
# Teste CLI
python cli_app.py compare-merge examples/file1.json examples/file2.json -o output/merged.json

# Teste GUI
python gui_app.py
# Use os arquivos em examples/ para testar
```

## 🤝 Contribuindo

Sugestões de melhorias:

1. Adicionar suporte para outros formatos (CSV, XML)
2. Implementar comparação customizável por campos específicos
3. Adicionar interface web
4. Suporte para arquivos muito grandes (streaming)
5. Testes unitários automatizados

## 📄 Licença

Este projeto é de código aberto e está disponível para uso livre.

## 👨‍💻 Autor

Desenvolvido como demonstração de aplicação Python para comparação e merge de arquivos JSON.

## 📞 Suporte

Para problemas ou dúvidas:
1. Verifique se o Python 3.7+ está instalado
2. Confirme que os arquivos JSON são válidos
3. Verifique as permissões de leitura/escrita dos arquivos

## 🔄 Changelog

### Versão 1.0.0
- ✅ Implementação inicial
- ✅ Interface GUI com tkinter
- ✅ Interface CLI com argparse
- ✅ Comparação profunda de objetos JSON
- ✅ Geração de relatórios detalhados
- ✅ Tratamento robusto de erros
- ✅ Documentação completa
- ✅ Arquivos de exemplo
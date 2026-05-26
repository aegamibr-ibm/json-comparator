# 🔄 Suporte a JSON Aninhado - Guia Completo

## 📋 Visão Geral

A aplicação JSON Comparator & Merger agora suporta **detecção automática** de estruturas JSON aninhadas, incluindo o formato usado pelo IBM TechXchange Conference.

## ✨ O Que Mudou?

### Antes (v1.0.0)
❌ Apenas arrays diretos eram suportados:
```json
[
  {"id": 1, "name": "João"},
  {"id": 2, "name": "Maria"}
]
```

### Agora (v1.1.0)
✅ Suporte automático para estruturas aninhadas:
```json
{
  "data": {
    "responseCode": "0",
    "chartData": {
      "items": [
        {"id": 1, "name": "João"},
        {"id": 2, "name": "Maria"}
      ]
    }
  }
}
```

## 🎯 Padrões Suportados

A aplicação tenta automaticamente os seguintes caminhos (em ordem):

1. **`data.chartData.items`** ← Formato IBM TechXchange
2. **`data.items`**
3. **`chartData.items`**
4. **`items`**
5. **`results`**
6. **`data`** (se for um array)
7. **Array direto** `[...]`

## 📝 Exemplos de Uso

### Exemplo 1: Formato TechXchange

**Arquivo: session_data.json**
```json
{
  "data": {
    "responseCode": "0",
    "responseMessage": "Success",
    "chartData": {
      "name": "Session Overview",
      "pageSize": 100,
      "numberOfResults": 100,
      "items": [
        {
          "status": "New",
          "code": "TEC-3842",
          "title": "Enterprise Agentic AI",
          "submitter name": "Leandro Daflon",
          "country": "Brazil"
        },
        {
          "status": "Approved",
          "code": "TEC-3801",
          "title": "Cloud Native Development",
          "submitter name": "Maria Silva",
          "country": "Brazil"
        }
      ]
    }
  }
}
```

**Uso:**
```bash
python3 cli_app.py compare file1.json file2.json -v
```

A aplicação automaticamente:
1. Detecta a estrutura aninhada
2. Navega até `data.chartData.items`
3. Extrai o array de items
4. Processa normalmente

### Exemplo 2: Formato Simplificado

**Arquivo: simple_nested.json**
```json
{
  "items": [
    {"id": 1, "name": "João"},
    {"id": 2, "name": "Maria"}
  ]
}
```

**Uso:** Mesmo comando, detecção automática!

### Exemplo 3: Misturando Formatos

Você pode comparar arquivos com formatos diferentes:

```bash
# file1.json = array direto
# file2.json = estrutura aninhada
python3 cli_app.py compare file1.json file2.json -v
```

A aplicação detecta e processa cada formato corretamente!

## 🔧 Como Funciona Internamente

### Algoritmo de Detecção

```python
def _extract_items_from_nested_json(data):
    # 1. Se já é um array, retorna direto
    if isinstance(data, list):
        return data
    
    # 2. Tenta padrões conhecidos
    patterns = [
        ['data', 'chartData', 'items'],
        ['data', 'items'],
        ['items'],
        # ... outros padrões
    ]
    
    # 3. Navega pela estrutura
    for pattern in patterns:
        current = data
        for key in pattern:
            if key in current:
                current = current[key]
        
        if isinstance(current, list):
            return current  # Encontrou!
    
    # 4. Se não encontrou, retorna erro informativo
    raise ValueError("Formato não suportado")
```

## 📊 Testes Realizados

### Teste 1: Arquivo TechXchange Real
```bash
python3 cli_app.py compare-merge \
  examples/techxchange_file1.json \
  examples/techxchange_file2.json \
  -o merged.json
```

**Resultado:**
```
✓ Successfully loaded 5 items from nested JSON structure
✓ Successfully loaded 5 items from nested JSON structure
✓ Duplicates removed: 2
✓ Unique records after merge: 8
```

### Teste 2: Compatibilidade com Formato Antigo
```bash
python3 test_app.py
```

**Resultado:**
```
✓ All tests passed successfully!
```

### Teste 3: Mistura de Formatos
```bash
python3 cli_app.py compare \
  examples/file1.json \
  examples/techxchange_file1.json -v
```

**Resultado:**
```
✓ Comparison completed successfully
```

## 🎓 Casos de Uso

### Caso 1: Comparar Dados de Conferências
```bash
# Comparar submissões de duas fontes diferentes
python3 cli_app.py compare-merge \
  conference_export_2025.json \
  conference_export_2026.json \
  -o all_sessions.json
```

### Caso 2: Consolidar Dados de APIs
```bash
# APIs geralmente retornam dados aninhados
python3 cli_app.py merge \
  api_response_1.json \
  api_response_2.json \
  -o consolidated_data.json
```

### Caso 3: Limpar Duplicatas em Dados Aninhados
```bash
# Mesmo com estrutura aninhada
python3 cli_app.py merge \
  data_with_duplicates.json \
  data_with_duplicates.json \
  -o clean_data.json
```

## ⚠️ Mensagens de Erro

### Erro: Formato Não Suportado
```
ValueError: Could not find items array in JSON.
Supported formats:
  - Direct array: [...]
  - Nested: {"data": {"chartData": {"items": [...]}}}
  - Nested: {"data": {"items": [...]}}
  - Nested: {"items": [...]}
```

**Solução:** Verifique se seu JSON tem um array em um dos caminhos suportados.

### Erro: Array Vazio
```
ValueError: JSON file contains an empty items array
```

**Solução:** Certifique-se de que há dados no array.

## 🔍 Debugging

Para ver qual caminho foi usado:

```python
from json_comparator import JSONComparator

comparator = JSONComparator()
data = comparator.load_json_file('seu_arquivo.json')
print(f"Loaded {len(data)} items")
```

## 📈 Performance

A detecção automática adiciona overhead mínimo:
- **Tempo adicional:** < 1ms para arquivos típicos
- **Memória:** Sem impacto significativo
- **Complexidade:** O(1) para cada padrão testado

## 🆕 Novos Arquivos de Exemplo

### examples/techxchange_file1.json
Exemplo com 5 sessões no formato TechXchange

### examples/techxchange_file2.json
Exemplo com 5 sessões (2 duplicadas com file1)

### examples/techxchange_merged.json
Resultado do merge (8 sessões únicas)

### examples/techxchange_merged_report.txt
Relatório detalhado da operação

## 🎯 Próximos Passos

### Para Usuários
1. Teste com seus arquivos TechXchange
2. Use a GUI ou CLI normalmente
3. A detecção é automática!

### Para Desenvolvedores
Se precisar adicionar um novo padrão:

```python
# Em json_comparator.py, método _extract_items_from_nested_json
patterns = [
    ['data', 'chartData', 'items'],
    ['seu', 'novo', 'caminho'],  # Adicione aqui
    # ...
]
```

## 📞 Suporte

### Seu formato não é detectado?

1. Verifique a estrutura do JSON
2. Confirme que há um array em algum lugar
3. Abra uma issue com exemplo do formato

### Exemplos de formatos suportados:

✅ `{"data": {"chartData": {"items": [...]}}}`
✅ `{"data": {"items": [...]}}`
✅ `{"items": [...]}`
✅ `{"results": [...]}`
✅ `[...]`

❌ `{"users": {"list": {"data": [...]}}}`  ← Não suportado (ainda)

## 🎉 Conclusão

O suporte a JSON aninhado torna a aplicação muito mais versátil:

- ✅ Funciona com APIs reais
- ✅ Suporta formato TechXchange
- ✅ Mantém compatibilidade com formato antigo
- ✅ Detecção automática
- ✅ Sem configuração necessária

**Basta usar normalmente - a aplicação cuida do resto!**

---

**Versão:** 1.1.0  
**Data:** 2026-05-25  
**Compatibilidade:** Mantém 100% de compatibilidade com v1.0.0
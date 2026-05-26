# 🚀 Guia Rápido - JSON Comparator & Merger

## Início Rápido em 3 Passos

### 1️⃣ Executar a Interface Gráfica (Recomendado)

```bash
python3 gui_app.py
```

**O que fazer:**
1. Clique em "Browse..." ao lado de "File 1" e selecione `examples/file1.json`
2. Clique em "Browse..." ao lado de "File 2" e selecione `examples/file2.json`
3. Clique em "Browse..." ao lado de "Output" e escolha onde salvar (ex: `output.json`)
4. Clique em "Compare & Merge" para executar tudo de uma vez

✅ **Resultado:** Você terá um arquivo mesclado e um relatório detalhado!

---

### 2️⃣ Usar a Linha de Comando (CLI)

#### Comparar dois arquivos:
```bash
python3 cli_app.py compare examples/file1.json examples/file2.json -v
```

#### Mesclar dois arquivos:
```bash
python3 cli_app.py merge examples/file1.json examples/file2.json -o merged.json
```

#### Comparar E mesclar (com relatório):
```bash
python3 cli_app.py compare-merge examples/file1.json examples/file2.json -o merged.json
```

---

### 3️⃣ Testar a Aplicação

```bash
python3 test_app.py
```

Este comando executa todos os testes automatizados e verifica se tudo está funcionando.

---

## 📋 Requisitos

- **Python 3.7+** (verifique com `python3 --version`)
- **tkinter** (já vem com Python na maioria dos sistemas)

### Verificar se tkinter está instalado:

```bash
python3 -c "import tkinter; print('✓ tkinter está instalado')"
```

Se der erro, instale:
- **Ubuntu/Debian:** `sudo apt-get install python3-tk`
- **macOS:** tkinter já vem instalado
- **Windows:** tkinter já vem instalado

---

## 📁 Estrutura dos Arquivos JSON

A aplicação suporta **dois formatos**:

### ✅ Formato 1: Array Direto
```json
[
  {
    "id": 1,
    "name": "João Silva",
    "email": "joao@email.com"
  },
  {
    "id": 2,
    "name": "Maria Santos",
    "email": "maria@email.com"
  }
]
```

### ✅ Formato 2: JSON Aninhado (Detectado Automaticamente!)
```json
{
  "data": {
    "chartData": {
      "items": [
        {
          "id": 1,
          "name": "João Silva"
        }
      ]
    }
  }
}
```

**A aplicação detecta automaticamente e extrai os items!**

Padrões suportados:
- `data.chartData.items` ← Formato TechXchange
- `data.items`
- `chartData.items`
- `items`
- `results`
- Array direto `[...]`

---

## 🎯 Casos de Uso Comuns

### Caso 1: Mesclar listas de clientes de dois sistemas
```bash
python3 cli_app.py merge clientes_sistema1.json clientes_sistema2.json -o clientes_unificados.json
```

### Caso 2: Encontrar diferenças entre duas versões de dados
```bash
python3 cli_app.py compare versao_antiga.json versao_nova.json -v
```

### Caso 3: Limpar duplicatas de um único arquivo
```bash
# Crie uma cópia do arquivo e mescle com o original
cp dados.json dados_copia.json
python3 cli_app.py merge dados.json dados_copia.json -o dados_sem_duplicatas.json
```

---

## 🔍 Entendendo os Resultados

### Relatório de Comparação

```
Total records in File 1: 8        ← Total de registros no primeiro arquivo
Total records in File 2: 7        ← Total de registros no segundo arquivo
Records only in File 1: 5         ← Registros únicos do arquivo 1
Records only in File 2: 4         ← Registros únicos do arquivo 2
Common records (duplicates): 3    ← Registros que aparecem em ambos
```

### Relatório de Merge

```
Duplicates removed: 3             ← Quantos duplicados foram removidos
Unique records after merge: 12    ← Total de registros únicos no resultado
```

**Fórmula:** `Arquivo1 + Arquivo2 - Duplicatas = Resultado`
**Exemplo:** `8 + 7 - 3 = 12` ✓

---

## ⚠️ Solução de Problemas

### Erro: "python: command not found"
**Solução:** Use `python3` em vez de `python`

### Erro: "No module named 'tkinter'"
**Solução:** Instale tkinter:
```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# macOS (usar Homebrew)
brew install python-tk
```

### Erro: "Invalid JSON"
**Solução:** Valide seu JSON em https://jsonlint.com/

### Erro: "JSON file must contain a list/array"
**Solução:** Certifique-se de que o JSON começa com `[` e termina com `]`

---

## 💡 Dicas

1. **Backup:** Sempre faça backup dos arquivos originais antes de mesclar
2. **Validação:** Use o comando `compare` primeiro para ver o que será mesclado
3. **Grandes arquivos:** A aplicação é otimizada, mas para arquivos muito grandes (>100MB), considere dividir em partes menores
4. **Encoding:** Os arquivos são salvos em UTF-8, suportando caracteres especiais

---

## 📞 Ajuda Rápida

### Ver ajuda do CLI:
```bash
python3 cli_app.py --help
python3 cli_app.py compare --help
python3 cli_app.py merge --help
```

### Executar com arquivos de exemplo:
```bash
# Formato array direto
python3 cli_app.py compare-merge examples/file1.json examples/file2.json -o test_output.json

# Formato TechXchange (JSON aninhado)
python3 cli_app.py compare-merge examples/techxchange_file1.json examples/techxchange_file2.json -o techx_output.json

# Misturar formatos também funciona!
python3 cli_app.py compare examples/file1.json examples/techxchange_file1.json -v
```

---

## ✅ Checklist de Verificação

Antes de usar com seus dados reais:

- [ ] Python 3.7+ instalado
- [ ] Testou com arquivos de exemplo
- [ ] Validou que seus arquivos JSON são arrays
- [ ] Fez backup dos arquivos originais
- [ ] Testou primeiro com o comando `compare`

---

## 🎓 Próximos Passos

1. Leia o [README.md](README.md) completo para detalhes técnicos
2. Explore os arquivos de exemplo em `examples/`
3. Execute `python3 test_app.py` para ver todos os testes
4. Adapte para seus casos de uso específicos

---

**Pronto para começar? Execute:**
```bash
python3 gui_app.py
```

🎉 **Divirta-se comparando e mesclando JSONs!**
# 🚀 Como Subir o Projeto no GitHub

## 📋 Pré-requisitos

1. **Conta no GitHub**
   - Acesse https://github.com e crie uma conta (se ainda não tiver)

2. **Git Instalado**
   - Verifique se o Git está instalado:
   ```bash
   git --version
   ```
   - Se não estiver instalado:
     - **macOS:** `brew install git` ou baixe de https://git-scm.com
     - **Linux:** `sudo apt-get install git` ou `sudo yum install git`
     - **Windows:** Baixe de https://git-scm.com

## 🎯 Passo a Passo Completo

### Passo 1: Criar Repositório no GitHub

1. Acesse https://github.com
2. Clique no botão **"+"** no canto superior direito
3. Selecione **"New repository"**
4. Preencha:
   - **Repository name:** `json-comparator` (ou outro nome)
   - **Description:** `Aplicação para comparar e mesclar arquivos JSON com suporte a estruturas aninhadas`
   - **Visibility:** Public ou Private (sua escolha)
   - ⚠️ **NÃO** marque "Initialize this repository with a README" (já temos um)
5. Clique em **"Create repository"**

### Passo 2: Preparar o Projeto Local

Abra o terminal no diretório do projeto:

```bash
cd /Users/albertoegami/Documents/techx/json-compare
```

### Passo 3: Criar .gitignore

Primeiro, vamos criar um arquivo `.gitignore` para não subir arquivos desnecessários:

```bash
cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# IDEs
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Arquivos grandes ou sensíveis
JSON_TCHXCHANGE.json

# Outputs temporários
examples/merged_output.json
examples/test_report.txt
examples/techxchange_merged.json
examples/techxchange_merged_report.txt
EOF
```

### Passo 4: Inicializar Git e Fazer Primeiro Commit

```bash
# Inicializar repositório Git
git init

# Adicionar todos os arquivos
git add .

# Fazer o primeiro commit
git commit -m "Initial commit: JSON Comparator & Merger v1.1.0

- Interface gráfica (GUI) com tkinter
- Interface de linha de comando (CLI)
- Suporte a JSON aninhado (data.chartData.items)
- Comparação profunda usando hash SHA256
- Merge inteligente eliminando duplicatas
- Relatórios detalhados
- Documentação completa em português
- Exemplos de uso incluídos"
```

### Passo 5: Conectar ao GitHub

Substitua `SEU_USUARIO` pelo seu nome de usuário do GitHub:

```bash
# Adicionar repositório remoto
git remote add origin https://github.com/SEU_USUARIO/json-comparator.git

# Verificar se foi adicionado corretamente
git remote -v
```

### Passo 6: Enviar para o GitHub

```bash
# Renomear branch para main (se necessário)
git branch -M main

# Enviar para o GitHub
git push -u origin main
```

**Se pedir autenticação:**
- Use seu nome de usuário do GitHub
- Para senha, use um **Personal Access Token** (não a senha da conta)

### Passo 7: Criar Personal Access Token (se necessário)

Se o GitHub pedir token:

1. Acesse: https://github.com/settings/tokens
2. Clique em **"Generate new token"** → **"Generate new token (classic)"**
3. Dê um nome: `json-comparator-upload`
4. Marque o escopo: **`repo`** (acesso completo aos repositórios)
5. Clique em **"Generate token"**
6. **COPIE O TOKEN** (você não verá novamente!)
7. Use o token como senha quando o Git pedir

## 🎉 Pronto! Projeto no GitHub

Acesse: `https://github.com/SEU_USUARIO/json-comparator`

## 📝 Comandos Úteis para Futuras Atualizações

### Adicionar Mudanças

```bash
# Ver status dos arquivos
git status

# Adicionar arquivos específicos
git add arquivo.py

# Ou adicionar todos os arquivos modificados
git add .

# Fazer commit
git commit -m "Descrição das mudanças"

# Enviar para o GitHub
git push
```

### Exemplo de Workflow Completo

```bash
# 1. Fazer mudanças no código
# 2. Ver o que mudou
git status

# 3. Adicionar mudanças
git add .

# 4. Commit com mensagem descritiva
git commit -m "Adiciona suporte para formato XYZ"

# 5. Enviar para GitHub
git push
```

## 🏷️ Criar Releases (Versões)

### Via GitHub Web Interface

1. Acesse seu repositório no GitHub
2. Clique em **"Releases"** (lado direito)
3. Clique em **"Create a new release"**
4. Preencha:
   - **Tag version:** `v1.1.0`
   - **Release title:** `JSON Comparator v1.1.0 - Nested JSON Support`
   - **Description:**
   ```markdown
   ## 🎉 Nova Versão v1.1.0
   
   ### ✨ Novidades
   - ✅ Suporte automático a JSON aninhado
   - ✅ Compatível com formato IBM TechXchange
   - ✅ Detecção automática de estruturas (data.chartData.items)
   - ✅ Mantém compatibilidade com v1.0.0
   
   ### 📦 Arquivos
   - Interface GUI e CLI
   - Documentação completa em português
   - Exemplos de uso incluídos
   
   ### 🚀 Como Usar
   ```bash
   python3 gui_app.py
   # ou
   python3 cli_app.py compare file1.json file2.json -v
   ```
   ```
5. Clique em **"Publish release"**

### Via Linha de Comando

```bash
# Criar tag
git tag -a v1.1.0 -m "Version 1.1.0 - Nested JSON Support"

# Enviar tag para GitHub
git push origin v1.1.0
```

## 📄 Adicionar Licença

Crie um arquivo `LICENSE`:

```bash
cat > LICENSE << 'EOF'
MIT License

Copyright (c) 2026 [Seu Nome]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
EOF

git add LICENSE
git commit -m "Add MIT License"
git push
```

## 🎨 Melhorar o README no GitHub

O GitHub renderiza o README.md automaticamente. Para melhorar:

### Adicionar Badges

No topo do README.md, adicione:

```markdown
# JSON Comparator & Merger

![Python](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

[Resto do README...]
```

### Adicionar Screenshots

1. Tire screenshots da aplicação
2. Crie uma pasta `screenshots/`
3. Adicione as imagens
4. Referencie no README:

```markdown
## 📸 Screenshots

### Interface Gráfica
![GUI](screenshots/gui.png)

### Interface CLI
![CLI](screenshots/cli.png)
```

## 🔄 Clonar o Projeto em Outro Computador

```bash
# Clonar repositório
git clone https://github.com/SEU_USUARIO/json-comparator.git

# Entrar no diretório
cd json-comparator

# Usar normalmente
python3 gui_app.py
```

## 🐛 Resolver Problemas Comuns

### Erro: "remote origin already exists"

```bash
git remote remove origin
git remote add origin https://github.com/SEU_USUARIO/json-comparator.git
```

### Erro: "failed to push some refs"

```bash
# Puxar mudanças primeiro
git pull origin main --rebase

# Depois enviar
git push origin main
```

### Erro: "Authentication failed"

Use um Personal Access Token em vez da senha da conta.

### Arquivo muito grande

Se o GitHub reclamar de arquivo grande (>100MB):

```bash
# Adicionar ao .gitignore
echo "arquivo_grande.json" >> .gitignore

# Remover do Git (mas manter no disco)
git rm --cached arquivo_grande.json

# Commit e push
git commit -m "Remove large file"
git push
```

## 📊 Estatísticas do Projeto

Após subir, você pode ver:
- **Commits:** Histórico de mudanças
- **Contributors:** Quem contribuiu
- **Languages:** Linguagens usadas (Python)
- **Stars:** Pessoas que favoritaram
- **Forks:** Cópias do projeto

## 🤝 Colaboração

Para permitir que outros contribuam:

1. Aceite Pull Requests
2. Crie Issues para bugs/features
3. Adicione CONTRIBUTING.md com guidelines
4. Use GitHub Actions para CI/CD (opcional)

## 📱 Compartilhar o Projeto

Depois de subir, compartilhe:

```
🚀 Novo projeto no GitHub!

JSON Comparator & Merger - Ferramenta para comparar e mesclar arquivos JSON

✨ Features:
- Interface gráfica e CLI
- Suporte a JSON aninhado
- Comparação profunda
- Documentação em português

🔗 https://github.com/SEU_USUARIO/json-comparator

#Python #JSON #OpenSource
```

## ✅ Checklist Final

- [ ] Repositório criado no GitHub
- [ ] .gitignore configurado
- [ ] Primeiro commit feito
- [ ] Código enviado para GitHub
- [ ] README.md visível no GitHub
- [ ] Licença adicionada
- [ ] Release v1.1.0 criada
- [ ] Projeto testado após clone

## 🎓 Recursos Adicionais

- **GitHub Docs:** https://docs.github.com
- **Git Tutorial:** https://git-scm.com/docs/gittutorial
- **Markdown Guide:** https://guides.github.com/features/mastering-markdown/

---

**Pronto! Seu projeto está no GitHub e disponível para o mundo! 🌍**
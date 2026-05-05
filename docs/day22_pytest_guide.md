# 📚 Dia 22 — Guia de Estudo: Pytest Fundamentals

> Material de leitura prévia para fundamentar os testes do Dia 22.
> Lê este guia ANTES de começar a codar. Total estimado: ~30-45 min.

---

## 🎯 O que você precisa entender antes de codar

Em ordem de prioridade, são **4 conceitos**:

1. **O que é teste unitário** (e por que ele existe)
2. **Como o pytest descobre e roda testes** (convenções de nomes)
3. **Como `assert` funciona em testes** (o motor da validação)
4. **Como testar que uma função lança exceção** (caso específico do que o roadmap pede)

---

## 📖 Material de leitura — ordem recomendada

### Etapa 1 — Visão geral (15 minutos)

**Real Python — Effective Python Testing With Pytest**

🔗 https://realpython.com/pytest-python-testing/

> ⚠️ **Lê só até a seção "Your First Test"**. Não avança pro resto agora.

O que você vai aprender:

- O que é `pytest`
- Como instalar (você já fez)
- Como escrever a primeira função de teste
- Como rodar `pytest -v`

---

### Etapa 2 — Convenções (5 minutos)

**Pytest oficial — Get Started**

🔗 https://docs.pytest.org/en/stable/getting-started.html

> ⚠️ **Lê só "Create your first test"**.

O que você vai entender:

- Por que arquivos começam com `test_`
- Por que funções começam com `test_`
- Como o pytest "descobre" os testes sem você precisar registrar nada

---

### Etapa 3 — `assert` em testes (5 minutos)

**Pytest oficial — How to write and report assertions**

🔗 https://docs.pytest.org/en/stable/how-to/assert.html

> ⚠️ **Lê só "Asserting with the assert statement"** e **"Assertions about expected exceptions"**.

A segunda seção é crítica pro Dia 22 — você vai precisar testar que validators **lançam erro**, e é exatamente o que `pytest.raises` faz.

---

### Etapa 4 — FastAPI testing (lê DEPOIS, no Dia 23)

**FastAPI — Testing**

🔗 https://fastapi.tiangolo.com/tutorial/testing/

> ⚠️ **NÃO lê isso agora**. É Dia 23 (testes de integração com banco). Lê quando o roadmap pedir.

---

## 🧠 Conceitos-chave em uma frase cada

Base mental rápida pra ter contexto enquanto lê:

| Conceito | Definição |
|---|---|
| **Teste unitário** | Uma função que verifica se outra função funciona. Não tem mistério. |
| **Convenção do pytest** | Arquivo `test_*.py`, função `test_*`. O pytest varre essas funções e roda cada uma. |
| **`assert`** | Palavra-chave do Python que diz "isso tem que ser verdade, senão o teste falha". |
| **`pytest.raises`** | Jeito de testar "essa função **deve** lançar tal exceção; se ela passar sem lançar, o teste falha". |

---

## 🦴 Esqueleto de um teste (NÃO copie ainda)

Pra ter onde "ancorar" enquanto lê, olha como **um teste se parece**:

```python
# tests/test_validators.py
import pytest
from pydantic import ValidationError

from schemas.books import BookCreate


def test_year_zero_raises_error():
    with pytest.raises(ValidationError):
        BookCreate(
            title="Test",
            author="Test",
            year=0,                 # ← inválido
            isbn="1234567890",
        )


def test_valid_data_passes():
    book = BookCreate(
        title="The Hobbit",
        author="J.R.R. Tolkien",
        year=1937,
        isbn="9780261103344",
    )
    assert book.title == "The Hobbit"
    assert book.year == 1937
```

Repara em 3 coisas:

1. **Cada teste é uma função** que começa com `test_`
2. **Pra testar erro**, usa `with pytest.raises(...)` — se não lançar dentro do bloco, falha
3. **Pra testar sucesso**, usa `assert` simples comparando com o esperado

> ⚠️ **Não copia esse exemplo ainda** — lê primeiro a doc, entende o porquê, e depois escreve.

---

## ❓ Pergunta-chave para refletir após a leitura

Antes de começar a codar, tenta responder essas 5 perguntas em voz alta:

1. **Por que a função se chama `test_year_zero_raises_error` e não `validate_year_zero`?**
2. **Onde o pytest vai procurar os testes?** (resposta envolve nome do arquivo + nome da função)
3. **Por que `assert book.title == "The Hobbit"` vai falhar se o `title` não for esse?**
4. **Por que precisamos de `pytest.raises` em vez de `try/except`?**
5. **Qual a diferença entre rodar `pytest` e `pytest -v`?**

> Se você responder bem as 5, está pronto pra escrever os testes.

---

## 📁 Estrutura de arquivos que você vai criar

```
library-api/
├── tests/
│   ├── __init__.py             ← arquivo VAZIO
│   └── test_validators.py      ← onde você escreve os testes
└── ...resto
```

> ⚠️ **Detalhe importante sobre `__init__.py`:**
>
> A pasta `tests/` precisa do `__init__.py` (vazio) pra Python tratar como pacote — assim o pytest consegue importar `from schemas.books import BookCreate` corretamente. Sem ele, dependendo do ambiente, vai dar `ModuleNotFoundError`.

---

## 📝 Quantos testes escrever

O roadmap pede **4 testes mínimos**:

| Teste | O que verifica |
|---|---|
| `test_year_zero_raises_error` | year=0 dispara `ValidationError` |
| `test_isbn_too_short_raises_error` | isbn="123" (3 chars) dispara erro |
| `test_title_whitespace_only_raises_error` | title="   " dispara erro |
| `test_valid_data_passes` | dados válidos não disparam erro |

Pode (e deve) escrever **mais variações**: ano negativo, ano futuro, isbn de 14 chars, title vazio (`""`), etc. Mais cobertura = mais aprendizado.

---

## 🚀 Caminho exato pra hoje

1. **Cria a branch** `day22/pytest-fundamentals`

2. **Confirma instalação** — você já tem `pytest`, `httpx`, `pytest-cov`?

   ```bash
   pip show pytest
   ```

   Se não:

   ```bash
   pip install pytest httpx pytest-cov
   pip freeze > requirements.txt
   ```

3. **Lê os 3 links** (etapas 1-3) — total ~30min

4. **Cria a estrutura** `tests/__init__.py` + `tests/test_validators.py`

5. **Escreve UM teste primeiro** (sugiro `test_valid_data_passes`)

6. **Roda** `pytest -v` — confere que passa

7. **Adiciona os 3 testes de erro** um por um, rodando após cada

8. **Quando todos passarem**, manda pra revisão antes do commit

---

## ⚠️ Atenção crítica sobre o ambiente

Quando você rodar `pytest`, ele vai tentar importar `schemas.books`. Pra funcionar, **você precisa rodar o pytest na raiz do projeto**:

```bash
# Na pasta library-api/
cd /Users/chrystopher/Documents/Roudmap-May/March/library-api
pytest -v
```

> Se rodar de fora da pasta, vai dar `ModuleNotFoundError: No module named 'schemas'`.

---

## 🆘 Quando travar, pede ajuda

Não tenta se virar sozinho por horas se algo travar. Tenta primeiro, lê a doc, e se não conseguir em 20-30 min, junta:

- O teste que escreveu
- O comando que rodou
- O erro completo

A gente desencrava em 1-2 mensagens.

---

## ✅ Checklist final antes de fechar o Dia 22

- [ ] Branch `day22/pytest-fundamentals` criada
- [ ] `pytest`, `httpx`, `pytest-cov` instalados
- [ ] `requirements.txt` atualizado
- [ ] Pasta `tests/` com `__init__.py` (vazio)
- [ ] Arquivo `tests/test_validators.py` criado
- [ ] No mínimo 4 testes escritos
- [ ] `pytest -v` mostra todos passando
- [ ] Pergunta de domínio respondida em voz alta
- [ ] Flashcards do dia adicionados
- [ ] Tabela de revisão espaçada atualizada
- [ ] PR aberto com `closes #N`

---

> 📅 **Roadmap:** Dia 22 — Pytest fundamentals
> 🎯 **Próximo dia:** Dia 23 — Pytest fixtures + TestClient + coverage

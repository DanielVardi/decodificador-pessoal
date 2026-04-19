# Decodificador Pessoal Multissistêmico — Documentação do Projeto

## O que é este projeto
Site de autoconhecimento que cruza múltiplos sistemas simbólicos (numerologia, astrologia, cabala, Grabovoi, Tarô, Lenormand e chakras) para gerar um código numérico personalizado a partir do nome, data de nascimento e intenção do usuário.

Desenvolvido por: **Daniel Dominique Vardi / Publigibi 2026**
Stack: **Python + Streamlit**
Status: **v1.0 — deployado e funcionando**

## Links
- **Repositório GitHub:** https://github.com/DanielVardi/decodificador-pessoal
- **App online:** https://decodificador-pessoal.streamlit.app (ou verificar URL atual no share.streamlit.io)
- **Deploy:** Streamlit Cloud — branch `main`, entry point `app.py`

---

## Estrutura de arquivos

```
decoder_prototipo/
├── app.py                  → Interface Streamlit (ponto de entrada)
├── requirements.txt        → streamlit>=1.32.0
├── CLAUDE.md               → este arquivo
├── core/
│   ├── __init__.py
│   ├── perfil.py           → Classe PerfilPessoal (nome, data, pergunta, preferências)
│   ├── sistemas.py         → SistemaNumerologico, SistemaAstrologico, SistemaCabala, AnalisadorPergunta
│   ├── gerador.py          → GeradorCodigo — integra todos os módulos, produz relatorio()
│   ├── grabovoi.py         → 27 códigos Grabovoi + detecção por tema + interpretação dígito a dígito
│   ├── chakras.py          → 7 chakras com frequência Hz, mantra, afirmação, código Grabovoi
│   └── tarot.py            → 22 Arcanos Maiores + Lenormand 36 cartas + leitura de sequência
└── data/
    ├── __init__.py
    └── tabelas.json        → Correspondências cruzadas (elementos, números, chakras, arcanos)
```

---

## Como rodar localmente

```bash
cd "d:\Publigibi 2026\(00) CLAUDECODE\NUMEROLOGIA\site\decoder_prototipo"
python -m streamlit run app.py
```

Abre em: http://localhost:8501

---

## Fluxo de dados

```
Usuário preenche (nome + data + pergunta + pesos)
        ↓
PerfilPessoal — armazena dados brutos
        ↓
GeradorCodigo._calcular_perfil() — chama todos os sistemas
        ↓
┌─ SistemaNumerologico → caminho_vida, numero_nome, alma, personalidade, ano_pessoal, mes_pessoal
├─ SistemaAstrologico  → signo_solar, elemento
├─ SistemaCabala       → gematria, sefira
├─ AnalisadorPergunta  → tema detectado + código do tema
├─ GeradorCodigo.codigo_base() → fórmula ponderada pelos pesos do usuário
├─ GeradorCodigo.variacoes()   → 7 variações contextuais
├─ GeradorCodigo.grabovoi()    → códigos Grabovoi + personalização
├─ GeradorCodigo.chakras()     → chakra principal + ativos + frequências Hz
└─ GeradorCodigo.tarot()       → arcano pessoal + lenormand sugerido
        ↓
app.py exibe em 5 abas: Números / Grabovoi / Tarô & Lenormand / Chakras / Variações
```

---

## Fórmula do código base

```python
codigo = (caminho_vida * 100 * peso_numerologia)
       + (numero_nome  * 10  * peso_numerologia)
       + (elemento_valor * 7 * peso_astrologia)
       + (gematria * 5      * peso_cabala)
       + (tema * 3)
       + ciclo_idade
```

Resultado mantido entre 3 e 7 dígitos.

---

## Sistemas implementados

### Numerologia Pitagórica (`sistemas.py`)
- Caminho de Vida: soma todos os dígitos da data, reduz ao número mestre ou 1-9
- Número do Nome: tabela pitagórica A=1…Z=8, redução
- Alma (vogais) e Personalidade (consoantes)
- Ano Pessoal e Mês Pessoal calculados com data atual (2026)
- Números Mestres preservados: 11, 22, 33

### Astrologia (`sistemas.py`)
- Signo solar por dia/mês
- Elemento: FOGO=9, TERRA=4, AR=7, ÁGUA=3

### Cabala (`sistemas.py`)
- Gematria simplificada adaptada para o alfabeto latino
- Mapeamento para as 10 Sefirot da Árvore da Vida

### Grabovoi (`grabovoi.py`)
- 27 códigos organizados por categoria
- Detecção automática de tema por palavras-chave na pergunta
- Variação pessoal: incorpora o Caminho de Vida no código universal
- Interpretação dígito a dígito de qualquer sequência

### Chakras (`chakras.py`)
- 7 chakras com: nome sânscrito, elemento, cor, frequência Hz, mantra, afirmação, código Grabovoi
- Chakra principal = derivado do Caminho de Vida
- Chakras ativos = detectados por palavras-chave na pergunta

### Tarô (`tarot.py`)
- 22 Arcanos Maiores completos (base para leitura no estilo Hurley & Horler)
- Lenormand: 36 oráculos com temas e palavras-chave
- Leitura de sequência: aceita cartas digitadas, interpreta por blocos de 3, reduz ao Arcano final
- Valores: Valete=11, Dama=12, Rei=13, Ás=1, Joker=22 (ou 0, configurável)

---

## Interface Streamlit (`app.py`)

### Sidebar
- Campos: nome, data (DD/MM/AAAA), pergunta/intenção
- Sliders 0-10 para peso de cada sistema
- Botão "Gerar meu código"

### Área principal
- Código base em destaque (tipografia grande, fundo escuro)
- Barra de orientação geral (explica o fluxo)
- 5 abas, cada uma com parágrafo explicativo no topo:
  - **Números**: numerologia, ciclos, astrologia, cabala
  - **Grabovoi**: códigos por tema, expansíveis, com código personalizado
  - **Tarô & Lenormand**: arcano + lenormand + campo de leitura de sequência manual
  - **Chakras**: chakra principal + ativos + sequência Hz + código Grabovoi
  - **Variações**: 7 variações contextuais + plano de 21 dias

### Tema visual
- Fundo escuro (#0e0e1a), tons roxo/violeta (#c9a0dc), destaque dourado (#f0d080)
- CSS customizado via `st.markdown(..., unsafe_allow_html=True)`

---

## Deploy (Streamlit Cloud) — CONCLUÍDO

- Repositório: https://github.com/DanielVardi/decodificador-pessoal (público)
- Deploy feito em 18/04/2026 via share.streamlit.io
- Entry point: `app.py`, branch `main`
- Para convidar testadores: painel do app → **Settings → Sharing** → adicionar e-mails
- Para atualizar o app após mudanças no código: `git add . && git commit -m "descrição" && git push` — o Streamlit redeploya automaticamente

---

## Próximas melhorias possíveis

- [ ] Adicionar I Ching como sistema opcional
- [ ] Exportar resultado em PDF personalizado
- [ ] Histórico de consultas por usuário (banco de dados simples)
- [ ] Gerador de mandala numérica visual a partir do código
- [ ] Modo "diário": retorna variação do código para o dia atual
- [ ] Integração com Gene Keys
- [ ] Versão em inglês / espanhol

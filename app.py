"""
DECODIFICADOR PESSOAL MULTISSISTÊMICO
Interface Streamlit — Numerologia · Cabala · Grabovoi · Tarô · Chakras
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

import streamlit as st
from core.perfil import PerfilPessoal
from core.gerador import GeradorCodigo
from core.tarot import interpretar_sequencia

# ─────────────────────────────────────────────
#  CONFIGURAÇÃO DA PÁGINA
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Decodificador Pessoal",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    .main { background-color: #0e0e1a; color: #e8e0f0; }
    .stApp { background-color: #0e0e1a; }
    h1, h2, h3 { color: #c9a0dc; }
    .codigo-box {
        background: linear-gradient(135deg, #1a1a2e, #16213e);
        border: 1px solid #c9a0dc;
        border-radius: 12px;
        padding: 24px;
        text-align: center;
        font-size: 2.5rem;
        font-weight: bold;
        color: #f0d080;
        letter-spacing: 8px;
        margin: 16px 0;
    }
    .card {
        background: #1a1a2e;
        border-left: 3px solid #c9a0dc;
        border-radius: 8px;
        padding: 16px;
        margin: 8px 0;
    }
    .numero-destaque {
        font-size: 1.8rem;
        font-weight: bold;
        color: #f0d080;
    }
    .tag {
        display: inline-block;
        background: #2d1b4e;
        color: #c9a0dc;
        border-radius: 20px;
        padding: 4px 12px;
        margin: 4px;
        font-size: 0.85rem;
    }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  SIDEBAR — FORMULÁRIO DE ENTRADA
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("# 🔮 Decodificador\n**Pessoal Multissistêmico**")
    st.markdown("---")

    st.markdown("### Seus dados")
    nome = st.text_input("Nome completo", placeholder="Ex: Maria Silva")
    data = st.text_input("Data de nascimento", placeholder="DD/MM/AAAA")
    pergunta = st.text_area(
        "Sua intenção ou pergunta",
        placeholder="Ex: Como superar bloqueios financeiros herdados da minha família?",
        height=100,
    )

    st.markdown("---")
    st.markdown("### Pesos dos sistemas")
    st.caption("Ajuste o quanto cada sistema influencia seu código")

    pref_num  = st.slider("Numerologia",  0, 10, 9) / 10
    pref_ast  = st.slider("Astrologia",   0, 10, 7) / 10
    pref_cab  = st.slider("Cabala",       0, 10, 6) / 10
    pref_gra  = st.slider("Grabovoi",     0, 10, 8) / 10
    pref_tar  = st.slider("Tarô",         0, 10, 7) / 10
    pref_len  = st.slider("Lenormand",    0, 10, 6) / 10
    pref_cha  = st.slider("Chakras",      0, 10, 6) / 10

    st.markdown("---")
    gerar = st.button("✨ Gerar meu código", use_container_width=True)


# ─────────────────────────────────────────────
#  TELA INICIAL (sem dados ainda)
# ─────────────────────────────────────────────
if not gerar:
    st.markdown("# 🔮 Decodificador Pessoal Multissistêmico")
    st.markdown("""
    > *"Os números são a linguagem em que o universo escreve."*

    Preencha seus dados na barra lateral e clique em **Gerar meu código**.

    Este sistema integra:
    - 🔢 **Numerologia Pitagórica** — caminho de vida, número do nome, alma
    - ⭐ **Astrologia** — signo solar e elemento
    - 🕎 **Cabala** — gematria e Sefirot
    - 🌀 **Grabovoi** — sequências numéricas por intenção
    - 🃏 **Tarô** — Arcanos Maiores e Lenormand (36 oráculos)
    - 🌈 **Chakras** — centros energéticos e frequências Hz

    ---
    ⚠️ *Este é um sistema simbólico para autoconhecimento e foco mental.*
    *Não substitui terapia, medicina ou orientação profissional.*
    """)
    st.stop()


# ─────────────────────────────────────────────
#  VALIDAÇÃO
# ─────────────────────────────────────────────
if not nome or not data or not pergunta:
    st.warning("Preencha nome, data de nascimento e sua pergunta na barra lateral.")
    st.stop()

try:
    dia, mes, ano = data.split("/")
    assert len(dia) == 2 and len(mes) == 2 and len(ano) == 4
except Exception:
    st.error("Data inválida. Use o formato DD/MM/AAAA (ex: 15/08/1990).")
    st.stop()


# ─────────────────────────────────────────────
#  PROCESSAMENTO
# ─────────────────────────────────────────────
preferencias = {
    "numerologia": pref_num,
    "astrologia":  pref_ast,
    "cabala":      pref_cab,
    "grabovoi":    pref_gra,
    "tarot":       pref_tar,
    "lenormand":   pref_len,
    "chakras":     pref_cha,
}

perfil  = PerfilPessoal(nome, data, pergunta, preferencias)
gerador = GeradorCodigo(perfil)

with st.spinner("Calculando sua assinatura multissistêmica..."):
    rel = gerador.relatorio()


# ─────────────────────────────────────────────
#  CABEÇALHO DO RESULTADO
# ─────────────────────────────────────────────
st.markdown(f"# ✨ Decodificação de {rel['perfil']['nome'].title()}")
st.markdown(f"*\"{rel['perfil']['pergunta']}\"*")
st.markdown("---")

# CÓDIGO BASE em destaque
st.markdown(f"""
<div class="codigo-box">
{rel['codigo_base']}
</div>
<p style="text-align:center; color:#9a80b4; font-size:0.9rem;">
Seu código pessoal multissistêmico
</p>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  ORIENTAÇÃO GERAL
# ─────────────────────────────────────────────
st.markdown("""
<div style="background:#1a1a2e; border-radius:10px; padding:16px 20px; margin-bottom:8px; border:1px solid #2d1b4e">
<p style="color:#c9a0dc; margin:0; font-size:0.97rem; line-height:1.7">
🧭 <strong>Como usar este decodificador:</strong>
Seu código pessoal acima foi gerado cruzando múltiplas linguagens simbólicas com base nos dados que você forneceu.
Explore cada aba abaixo para entender o que cada sistema revela sobre sua intenção.
Não existe resposta certa ou errada — use o que ressoar com você como ferramenta de reflexão e foco.
Recomendamos começar pela aba <strong>Números</strong> e seguir em ordem.
</p>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  ABAS PRINCIPAIS
# ─────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🔢 Números", "🌀 Grabovoi", "🃏 Tarô & Lenormand", "🌈 Chakras", "🗂️ Variações"
])


# ── ABA 1: NÚMEROS ──────────────────────────
with tab1:
    st.markdown("""
    <div style="background:#12122a; border-left:4px solid #c9a0dc; border-radius:6px; padding:14px 18px; margin-bottom:20px">
    <strong style="color:#c9a0dc">🔢 Numerologia, Astrologia e Cabala</strong><br>
    <span style="color:#b0a0c8; font-size:0.92rem; line-height:1.7">
    Cada número que aparece aqui foi calculado a partir do seu nome e data de nascimento.
    O <strong>Caminho de Vida</strong> é o número mais importante — ele revela sua missão central nesta existência.
    O <strong>Número do Nome</strong> mostra como você se expressa no mundo; o <strong>Desejo da Alma</strong> aponta o que você busca internamente.
    Os <strong>Ciclos Atuais</strong> (Ano e Mês Pessoal) indicam em que fase de desenvolvimento você está agora.
    A <strong>Gematria</strong> é o equivalente cabalístico do seu nome — cada letra tem um valor numérico que aponta para uma das 10 Sefirot (esferas da Árvore da Vida).
    </span>
    </div>
    """, unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### Numerologia")
        n = rel["numeros"]
        k = rel["significados"]

        st.markdown(f"""
        <div class="card">
            <p>Caminho de Vida</p>
            <p class="numero-destaque">{n['caminho_vida']}</p>
            <p style="color:#9a80b4">{k['caminho_vida']}</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="card">
            <p>Número do Nome</p>
            <p class="numero-destaque">{n['numero_nome']}</p>
            <p style="color:#9a80b4">{k['nome']}</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="card">
            <p>Desejo da Alma</p>
            <p class="numero-destaque">{n['alma']}</p>
            <p style="color:#9a80b4">{k['alma']}</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="card">
            <p>Personalidade</p>
            <p class="numero-destaque">{n['personalidade']}</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("### Ciclos Atuais")

        st.markdown(f"""
        <div class="card">
            <p>Ano Pessoal</p>
            <p class="numero-destaque">{n['ano_pessoal']}</p>
        </div>
        <div class="card">
            <p>Mês Pessoal</p>
            <p class="numero-destaque">{n['mes_pessoal']}</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("### Astrologia")
        st.markdown(f"""
        <div class="card">
            <p>Signo Solar</p>
            <p class="numero-destaque" style="font-size:1.4rem">{rel['perfil']['signo']}</p>
            <p style="color:#9a80b4">Elemento: {rel['perfil']['elemento']}</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("### Cabala")
        st.markdown(f"""
        <div class="card">
            <p>Gematria do Nome</p>
            <p class="numero-destaque">{n['gematria']}</p>
            <p style="color:#9a80b4">{n['sefira']}</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("### Tema da Intenção")
        st.markdown(f"""
        <div class="card">
            <p>Tema detectado</p>
            <p class="numero-destaque" style="font-size:1.2rem">{n['tema'].upper()}</p>
        </div>
        """, unsafe_allow_html=True)


# ── ABA 2: GRABOVOI ─────────────────────────
with tab2:
    st.markdown("""
    <div style="background:#12122a; border-left:4px solid #c9a0dc; border-radius:6px; padding:14px 18px; margin-bottom:20px">
    <strong style="color:#c9a0dc">🌀 Sequências Grabovoi</strong><br>
    <span style="color:#b0a0c8; font-size:0.92rem; line-height:1.7">
    Grigori Grabovoi desenvolveu sequências numéricas que funcionam como <strong>mantras visuais</strong>:
    ao focar a atenção nos números com intenção clara, você direciona sua consciência para o estado desejado.
    O sistema identificou os temas mais relevantes na sua pergunta e selecionou os códigos correspondentes.
    Para cada código, você encontrará também uma <strong>versão personalizada</strong> com o seu número de Caminho de Vida incorporado.
    <br><br>
    <em>Como usar:</em> feche os olhos, respire fundo e visualize cada número acendendo em luz dourada, um a um.
    Repita por 5 minutos ao dia durante 21 dias consecutivos.
    </span>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("### Sequências para sua intenção")
    st.caption("Clique em cada tema para expandir o código e sua interpretação.")

    for item in rel["grabovoi"]:
        with st.expander(f"🌀 {item['tema'].replace('_', ' ').title()} — {item['codigo']}"):
            st.markdown(f"**Descrição:** {item['descricao']}")
            st.markdown(f"**Código universal:** `{item['codigo']}`")
            st.markdown(f"**Código personalizado para você:** `{item['codigo_pessoal']}`")
            st.markdown("**Significado dígito a dígito:**")
            st.code(item["interpretacao"], language=None)


# ── ABA 3: TARÔ & LENORMAND ─────────────────
with tab3:
    st.markdown("""
    <div style="background:#12122a; border-left:4px solid #c9a0dc; border-radius:6px; padding:14px 18px; margin-bottom:20px">
    <strong style="color:#c9a0dc">🃏 Tarô & Oráculo Lenormand</strong><br>
    <span style="color:#b0a0c8; font-size:0.92rem; line-height:1.7">
    O <strong>Arcano Pessoal</strong> é a carta do Tarô que vibra com o seu código numérico — pense nela como um arquétipo
    que descreve a energia predominante na sua situação atual.
    O <strong>Lenormand</strong> é um oráculo de 36 cartas mais direto e concreto que o Tarô tradicional;
    as cartas sugeridas aqui ressoam com as palavras-chave da sua intenção.
    <br><br>
    Você também pode fazer uma <strong>leitura própria</strong>: embaralhe um baralho comum, tire algumas cartas
    e digite a sequência abaixo para receber a interpretação numérica e simbólica da tiragem.
    Valete = 11 · Dama = 12 · Rei = 13 · Ás = 1 · Joker = 22 (O Louco).
    </span>
    </div>
    """, unsafe_allow_html=True)
    col_t, col_l = st.columns(2)

    with col_t:
        st.markdown("### 🃏 Arcano Pessoal")
        arcano = rel["tarot"]["arcano_pessoal"]
        st.markdown(f"""
        <div class="card" style="text-align:center">
            <p class="numero-destaque" style="font-size:3rem">{arcano['numero']}</p>
            <p style="font-size:1.4rem; color:#f0d080">{arcano['nome']}</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("**Palavras-chave:**")
        palavras_html = "".join([f'<span class="tag">{p}</span>' for p in arcano["palavras"]])
        st.markdown(palavras_html, unsafe_allow_html=True)

    with col_l:
        st.markdown("### 🔮 Lenormand — Oráculos sugeridos")
        st.caption("Cartas mais ressonantes com sua intenção")
        for carta in rel["tarot"]["lenormand_sugerido"]:
            st.markdown(f"""
            <div class="card">
                <strong>{carta['numero']} — {carta['nome']}</strong><br>
                <span style="color:#9a80b4">{carta['tema']}</span>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### Leitura de sequência de cartas")
    st.caption("Digite as cartas da sua tiragem separadas por vírgula (ex: 4, 5, valete, as, joker, 2)")

    seq_input = st.text_input("Sequência de cartas", placeholder="4, 5, valete, as, joker, 2")
    joker_valor = st.radio("Valor do Joker:", ["22 (O Louco — Tarô)", "0 (Potencial puro)"], horizontal=True)

    if seq_input:
        cartas = [c.strip().lower() for c in seq_input.split(",") if c.strip()]
        if joker_valor.startswith("0"):
            import core.tarot as t_mod
            t_mod.FIGURAS_VALOR["joker"] = 0

        leitura = interpretar_sequencia(cartas)

        st.markdown(f"**Soma total:** {leitura['soma_total']} → redução: **{leitura['reducao_final']}**")
        st.markdown(f"**Arcano final:** {leitura['arcano_final']['numero']} — {leitura['arcano_final']['nome']}")
        st.markdown(f"**Código Grabovoi sugerido:** `{leitura['codigo_grabovoi_sugerido']}`")

        for i, bloco in enumerate(leitura["blocos"], 1):
            with st.expander(f"Bloco {i}: {bloco['cartas']} → soma {bloco['soma']} — {bloco['arcano']['nome']}"):
                st.markdown(f"**Valores:** {bloco['valores']}")
                palavras = ", ".join(bloco["arcano"]["palavras"])
                st.markdown(f"**Palavras-chave:** {palavras}")


# ── ABA 4: CHAKRAS ──────────────────────────
with tab4:
    st.markdown("""
    <div style="background:#12122a; border-left:4px solid #c9a0dc; border-radius:6px; padding:14px 18px; margin-bottom:20px">
    <strong style="color:#c9a0dc">🌈 Centros Energéticos (Chakras)</strong><br>
    <span style="color:#b0a0c8; font-size:0.92rem; line-height:1.7">
    Os <strong>7 chakras</strong> são centros de energia ao longo da coluna vertebral, cada um responsável por áreas
    específicas da vida física, emocional e espiritual.
    O <strong>Chakra Principal</strong> foi identificado a partir do seu Caminho de Vida;
    os <strong>Chakras Ativos</strong> foram detectados pelas palavras-chave da sua intenção.
    <br><br>
    A <strong>Sequência de Frequências Hz</strong> pode ser usada em meditação: procure no YouTube ou Spotify por
    "binaural beats [frequência] Hz" ou "tigela tibetana [frequência] Hz" e ouça com fones de ouvido.
    O <strong>Código Grabovoi</strong> associado reforça a intenção de equilíbrio do chakra indicado.
    </span>
    </div>
    """, unsafe_allow_html=True)
    ch = rel["chakras"]

    st.markdown("### 🌈 Chakra principal")
    principal = ch["principal"]
    st.markdown(f"""
    <div class="card">
        <p class="numero-destaque" style="color:{principal['cor'].lower() if principal['cor'] in ['Vermelho','Laranja','Amarelo','Verde','Azul'] else '#c9a0dc'}">
            {principal['nome']}
        </p>
        <p>Elemento: <strong>{principal['elemento']}</strong> &nbsp;|&nbsp;
           Frequência: <strong>{principal['frequencia_hz']} Hz</strong> &nbsp;|&nbsp;
           Mantra: <strong>{principal['mantra']}</strong></p>
        <p style="color:#9a80b4; font-style:italic">"{principal['afirmacao']}"</p>
    </div>
    """, unsafe_allow_html=True)

    if ch["ativos"]:
        st.markdown("### Chakras ativados pela sua intenção")
        for c in ch["ativos"]:
            if c["id"] != principal["id"]:
                st.markdown(f"""
                <div class="card">
                    <strong>{c['nome']}</strong> — {c['frequencia_hz']} Hz — Mantra: {c['mantra']}<br>
                    <span style="color:#9a80b4">{c['afirmacao']}</span>
                </div>
                """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown(f"**Sequência de frequências para meditação:**")
    st.markdown(f"### `{ch['sequencia_hz']}`")
    st.caption("Reproduza sons binaurais ou de tigela tibetana nessas frequências durante a prática.")

    st.markdown("### Código Grabovoi do chakra principal")
    st.markdown(f"`{principal['codigo_grabovoi_associado']}`")


# ── ABA 5: VARIAÇÕES ────────────────────────
with tab5:
    st.markdown("""
    <div style="background:#12122a; border-left:4px solid #c9a0dc; border-radius:6px; padding:14px 18px; margin-bottom:20px">
    <strong style="color:#c9a0dc">🗂️ Variações e Plano de 21 Dias</strong><br>
    <span style="color:#b0a0c8; font-size:0.92rem; line-height:1.7">
    O seu <strong>código base</strong> pode ser modulado conforme o momento e o propósito.
    Cada variação é derivada matematicamente do código principal e carrega uma intenção específica:
    use o código de <strong>Meditação</strong> em silêncio, o de <strong>Ação</strong> antes de decisões importantes,
    o de <strong>Proteção</strong> quando sentir necessidade de escudo energético.
    <br><br>
    O <strong>Plano de 21 Dias</strong> ao final desta aba é um protocolo prático:
    21 dias é o tempo mínimo reconhecido pela psicologia comportamental para iniciar a formação de um novo hábito mental.
    Siga as etapas diariamente e anote no seu diário qualquer insight, sonho ou sincronicidade que surgir.
    </span>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("### Variações do seu código para cada contexto")
    var = rel["variacoes"]

    contextos = {
        "meditacao":    ("🧘 Meditação",     "Use em momentos de quietude e contemplação"),
        "acao":         ("⚡ Ação",           "Antes de tomar iniciativas importantes"),
        "cura":         ("💚 Cura",           "Para processos de cura física ou emocional"),
        "protecao":     ("🛡️ Proteção",      "Para criar um campo de proteção energética"),
        "manifestacao": ("✨ Manifestação",   "Para ancorar intenções e objetivos"),
        "manha":        ("🌅 Manhã",          "Ao acordar, para alinhar o dia"),
        "noite":        ("🌙 Noite",          "Antes de dormir, para processar e integrar"),
    }

    col_a, col_b = st.columns(2)
    itens = list(contextos.items())

    for i, (chave, (titulo, descricao)) in enumerate(itens):
        col = col_a if i % 2 == 0 else col_b
        with col:
            st.markdown(f"""
            <div class="card">
                <strong>{titulo}</strong><br>
                <span class="numero-destaque">{var[chave]}</span><br>
                <span style="color:#9a80b4; font-size:0.85rem">{descricao}</span>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### Como usar os 21 dias")
    cv = rel["numeros"]["caminho_vida"]
    st.markdown(f"""
    1. Escreva seu código **{rel['codigo_base']}** em papel e coloque sob o travesseiro
    2. Use o código de **Manhã** (`{var['manha']}`) ao acordar
    3. Use o código de **Ação** (`{var['acao']}`) antes de decisões importantes
    4. Use o código de **Meditação** (`{var['meditacao']}`) por 5 minutos ao dia
    5. Use o código de **Noite** (`{var['noite']}`) antes de dormir
    6. Anote insights e sincronicidades num diário por 21 dias consecutivos

    > *Seu número de Caminho de Vida é **{cv}** — repita-o mentalmente como âncora em momentos de dúvida.*
    """)


# ─────────────────────────────────────────────
#  RODAPÉ
# ─────────────────────────────────────────────
st.markdown("---")
st.caption(
    "⚠️ Este sistema é uma ferramenta simbólica de autoconhecimento e foco mental. "
    "Não substitui terapia, medicina ou qualquer orientação profissional. "
    "| Decodificador Pessoal Multissistêmico • Publigibi 2026"
)

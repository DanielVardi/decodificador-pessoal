"""
MÓDULO GRABOVOI
Sequências numéricas de Grigori Grabovoi organizadas por tema.
Uso: ferramenta de foco mental / meditação simbólica.
"""

CODIGOS_GRABOVOI = {
    # SAÚDE
    "saude_geral":          {"codigo": "8 188 888 8",   "descricao": "Saúde e harmonia geral do organismo"},
    "protecao_geral":       {"codigo": "9 187 948 181", "descricao": "Campo de proteção energética"},
    "ansiedade":            {"codigo": "519 514 319 8", "descricao": "Dissolução de ansiedade e medo"},
    "depressao":            {"codigo": "519 718 14891", "descricao": "Equilíbrio emocional"},
    "insonia":              {"codigo": "514 489 5194",  "descricao": "Sono profundo e restaurador"},
    "dor_fisica":           {"codigo": "4819 019 819", "descricao": "Alívio de dores físicas"},
    "imunidade":            {"codigo": "819 888 14",   "descricao": "Fortalecimento do sistema imunológico"},

    # MENTE E COGNIÇÃO
    "clareza_mental":       {"codigo": "891 012 481",  "descricao": "Foco, clareza e tomada de decisões"},
    "memoria":              {"codigo": "814 991 8181", "descricao": "Melhora da memória e concentração"},
    "criatividade":         {"codigo": "317 214 891",  "descricao": "Desbloqueio criativo e inspiração"},
    "intuicao":             {"codigo": "241 891 531",  "descricao": "Amplificação da intuição e percepção"},

    # PROSPERIDADE E ABUNDÂNCIA
    "prosperidade":         {"codigo": "520 741 8",    "descricao": "Manifestação de abundância material"},
    "dinheiro":             {"codigo": "318 612 518",  "descricao": "Atração de recursos financeiros"},
    "trabalho":             {"codigo": "493 151 489 1","descricao": "Oportunidades profissionais e carreira"},
    "sucesso":              {"codigo": "888 412 108",  "descricao": "Sucesso em projetos e metas"},
    "dividas":              {"codigo": "318 514 314",  "descricao": "Resolução de situações financeiras difíceis"},

    # RELACIONAMENTOS
    "amor":                 {"codigo": "888 412 1289018", "descricao": "Atração e harmonia nos relacionamentos"},
    "familia":              {"codigo": "319 481 4891", "descricao": "Harmonia familiar e cura de laços"},
    "amizade":              {"codigo": "281 491 8",    "descricao": "Relações de amizade verdadeira"},
    "perdao":               {"codigo": "519 118 5183", "descricao": "Libertação de mágoas e perdão"},
    "separacao":            {"codigo": "518 193 5481", "descricao": "Cura após separação ou perda"},

    # ESPIRITUALIDADE
    "proposito":            {"codigo": "914 481 319",  "descricao": "Conexão com propósito de vida e missão"},
    "protecao_espiritual":  {"codigo": "941 818 419",  "descricao": "Proteção contra energias negativas"},
    "meditacao":            {"codigo": "319 819 1319", "descricao": "Aprofundamento da prática meditativa"},
    "despertar":            {"codigo": "891 481 4891", "descricao": "Expansão da consciência"},

    # SITUAÇÕES DE VIDA
    "mudanca":              {"codigo": "198 481 9418", "descricao": "Facilitação de transições e mudanças"},
    "novos_comecos":        {"codigo": "148 198 11",   "descricao": "Abertura de novos caminhos"},
    "padroes_hereditarios": {"codigo": "518 498 1489", "descricao": "Dissolução de padrões familiares herdados"},
    "karma":                {"codigo": "319 418 9841", "descricao": "Equilíbrio e resolução kármica"},
    "protecao_viagem":      {"codigo": "914 812 39",   "descricao": "Proteção em deslocamentos e viagens"},
}

MAPA_TEMAS_PARA_CODIGOS = {
    "amor":         ["amor", "relacionamento", "casamento", "paixao", "afeto", "parceria"],
    "prosperidade": ["dinheiro", "prosperidade", "abundancia", "financeiro", "riqueza", "grana"],
    "saude_geral":  ["saude", "cura", "doenca", "corpo", "bem-estar", "hospital"],
    "clareza_mental":["decisao", "confusao", "clareza", "duvida", "escolha"],
    "trabalho":     ["trabalho", "emprego", "carreira", "profissao", "negocio"],
    "proposito":    ["espiritualidade", "proposito", "missao", "sentido", "evolucao"],
    "familia":      ["familia", "heranca", "parentes", "filhos", "mae", "pai"],
    "mudanca":      ["mudanca", "transicao", "nova fase", "recomeço"],
    "padroes_hereditarios": ["hereditario", "heranca", "geracao", "ancestral", "padrao"],
    "perdao":       ["perdao", "magoa", "raiva", "ressentimento", "trauma"],
    "ansiedade":    ["ansiedade", "medo", "panico", "preocupacao", "nervoso"],
}


def buscar_codigo_por_tema(texto_livre: str) -> list[dict]:
    """Detecta temas no texto e retorna códigos Grabovoi relevantes."""
    texto = texto_livre.lower()
    encontrados = []

    for tema, palavras in MAPA_TEMAS_PARA_CODIGOS.items():
        for palavra in palavras:
            if palavra in texto:
                dados = CODIGOS_GRABOVOI.get(tema, {})
                if dados and tema not in [e["tema"] for e in encontrados]:
                    encontrados.append({
                        "tema": tema,
                        "codigo": dados["codigo"],
                        "descricao": dados["descricao"]
                    })
                break

    if not encontrados:
        encontrados.append({
            "tema": "prosperidade",
            "codigo": CODIGOS_GRABOVOI["prosperidade"]["codigo"],
            "descricao": "Código universal de alinhamento e manifestação"
        })

    return encontrados


def gerar_variacao_pessoal(codigo_base: str, numero_pessoal: int) -> str:
    """Personaliza um código Grabovoi com o número pessoal do usuário."""
    digitos = codigo_base.replace(" ", "")
    return f"{digitos[:3]} {numero_pessoal} {digitos[-3:]}"


def interpretacao_grabovoi(codigo: str) -> str:
    """Interpreta dígito a dígito um código Grabovoi."""
    significados = {
        "0": "Potencial absoluto / Campo divino",
        "1": "Início, vontade criativa, unidade",
        "2": "Equilíbrio, parceria, receptividade",
        "3": "Expressão, crescimento, criatividade",
        "4": "Estrutura, estabilidade, fundação material",
        "5": "Mudança, liberdade, transformação",
        "6": "Harmonia, responsabilidade, cura",
        "7": "Sabedoria, espiritualidade, análise",
        "8": "Abundância infinita, poder, manifestação",
        "9": "Completude, sabedoria universal, fim de ciclo",
    }
    digitos = codigo.replace(" ", "")
    linhas = []
    for d in digitos:
        sig = significados.get(d, "energia neutra")
        linhas.append(f"  {d} → {sig}")
    return "\n".join(linhas)

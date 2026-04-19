"""
MÓDULO TAROT
Dois sistemas integrados:
  1. Tarot Tradicional (78 cartas) — base para leitura no estilo Hurley & Horler
  2. Tarot Lenormand (36 oráculos)

Referências:
  - Hurley & Horler: abordagem psicológica/simbólica dos Arcanos (tradição Jungiana)
  - Lenormand: sistema oracular direto e concreto de Marie Anne Lenormand
"""

# ─────────────────────────────────────────────
#  TAROT TRADICIONAL (78 CARTAS)
#  Base para abordagem Hurley & Horler
# ─────────────────────────────────────────────

ARCANOS_MAIORES = {
    0:  {"nome": "O Louco",         "numero": 0,  "palavras": ["inocência", "início", "salto de fé", "liberdade", "caos criativo"]},
    1:  {"nome": "O Mago",          "numero": 1,  "palavras": ["vontade", "poder", "manifestação", "habilidade", "ação"]},
    2:  {"nome": "A Sacerdotisa",   "numero": 2,  "palavras": ["intuição", "mistério", "conhecimento oculto", "paciência", "receptividade"]},
    3:  {"nome": "A Imperatriz",    "numero": 3,  "palavras": ["fertilidade", "abundância", "natureza", "criação", "maternidade"]},
    4:  {"nome": "O Imperador",     "numero": 4,  "palavras": ["autoridade", "estrutura", "lei", "ordem", "paternidade"]},
    5:  {"nome": "O Hierofante",    "numero": 5,  "palavras": ["tradição", "religião", "ensinamento", "conformidade", "ritual"]},
    6:  {"nome": "Os Enamorados",   "numero": 6,  "palavras": ["amor", "escolha", "harmonia", "união", "valores"]},
    7:  {"nome": "O Carro",         "numero": 7,  "palavras": ["vitória", "controle", "determinação", "movimento", "conquista"]},
    8:  {"nome": "A Força",         "numero": 8,  "palavras": ["coragem", "paciência", "autodomínio", "compaixão", "força interior"]},
    9:  {"nome": "O Eremita",       "numero": 9,  "palavras": ["sabedoria", "introspecção", "solidão", "guia", "busca interior"]},
    10: {"nome": "Roda da Fortuna", "numero": 10, "palavras": ["ciclos", "destino", "sorte", "karma", "mudança de fase"]},
    11: {"nome": "A Justiça",       "numero": 11, "palavras": ["equilíbrio", "verdade", "causa e efeito", "lei", "responsabilidade"]},
    12: {"nome": "O Enforcado",     "numero": 12, "palavras": ["suspensão", "sacrifício", "nova perspectiva", "rendição", "pausa"]},
    13: {"nome": "A Morte",         "numero": 13, "palavras": ["transformação", "fim de ciclo", "mudança radical", "renovação", "passagem"]},
    14: {"nome": "A Temperança",    "numero": 14, "palavras": ["equilíbrio", "moderação", "paciência", "integração", "alquimia"]},
    15: {"nome": "O Diabo",         "numero": 15, "palavras": ["apego", "ilusão", "sombra", "materialismo", "vício", "padrões limitantes"]},
    16: {"nome": "A Torre",         "numero": 16, "palavras": ["ruptura", "revelação", "caos", "destruição do falso", "crise libertadora"]},
    17: {"nome": "A Estrela",       "numero": 17, "palavras": ["esperança", "renovação", "inspiração", "cura", "guia"]},
    18: {"nome": "A Lua",           "numero": 18, "palavras": ["ilusão", "inconsciente", "medo", "intuição profunda", "sonhos"]},
    19: {"nome": "O Sol",           "numero": 19, "palavras": ["alegria", "sucesso", "vitalidade", "clareza", "abundância"]},
    20: {"nome": "O Julgamento",    "numero": 20, "palavras": ["renascimento", "chamado", "avaliação", "absolvição", "decisão maior"]},
    21: {"nome": "O Mundo",         "numero": 21, "palavras": ["completude", "integração", "realização", "ciclo completo", "dança da vida"]},
}

NAIPES = {
    "ouros":   {"elemento": "Terra", "temas": ["trabalho", "dinheiro", "corpo", "materialidade"], "numero": 4},
    "copas":   {"elemento": "Água",  "temas": ["emoções", "amor", "relacionamentos", "intuição"], "numero": 3},
    "espadas": {"elemento": "Ar",    "temas": ["mente", "conflito", "comunicação", "verdade"],    "numero": 7},
    "paus":    {"elemento": "Fogo",  "temas": ["ação", "criatividade", "paixão", "energia"],      "numero": 9},
}

FIGURAS_VALOR = {
    "as":     1,
    "dois":   2,  "tres": 3,  "quatro": 4,  "cinco": 5,
    "seis":   6,  "sete": 7,  "oito":   8,  "nove":  9,  "dez": 10,
    "valete": 11, "dama": 12, "rei":    13,
    "joker":  22,  # O Louco como valor máximo
}


def valor_carta(nome_carta: str) -> int:
    """Converte nome de carta em valor numérico."""
    nome = nome_carta.lower().strip()
    return FIGURAS_VALOR.get(nome, int(nome) if nome.isdigit() else 0)


def arcano_por_numero(numero: int) -> dict:
    """Retorna o Arcano Maior correspondente a um número (com redução se necessário)."""
    if 0 <= numero <= 21:
        return ARCANOS_MAIORES[numero]
    reducao = sum(int(d) for d in str(numero))
    if reducao > 21:
        reducao = sum(int(d) for d in str(reducao))
    return ARCANOS_MAIORES.get(reducao, ARCANOS_MAIORES[0])


def interpretar_sequencia(cartas: list[str]) -> dict:
    """
    Recebe uma lista de nomes de cartas e retorna análise completa.
    Ex: ["4", "5", "valete", "as", "4", "joker", "2"]
    """
    valores = [valor_carta(c) for c in cartas]
    soma_total = sum(valores)

    blocos = []
    i = 0
    while i < len(cartas):
        tamanho = min(3, len(cartas) - i)
        bloco_cartas = cartas[i:i+tamanho]
        bloco_valores = valores[i:i+tamanho]
        soma_bloco = sum(bloco_valores)
        arcano = arcano_por_numero(soma_bloco)
        blocos.append({
            "cartas": bloco_cartas,
            "valores": bloco_valores,
            "soma": soma_bloco,
            "arcano": arcano,
        })
        i += tamanho

    reducao_final = soma_total
    while reducao_final > 21:
        reducao_final = sum(int(d) for d in str(reducao_final))

    return {
        "cartas_originais": cartas,
        "valores": valores,
        "soma_total": soma_total,
        "reducao_final": reducao_final,
        "arcano_final": ARCANOS_MAIORES.get(reducao_final, ARCANOS_MAIORES[0]),
        "blocos": blocos,
        "codigo_grabovoi_sugerido": f"{reducao_final}{soma_total % 9 or 9}0",
    }


# ─────────────────────────────────────────────
#  TAROT LENORMAND (36 ORÁCULOS)
# ─────────────────────────────────────────────

LENORMAND = {
    1:  {"nome": "Cavaleiro",    "tema": "notícias rápidas, mensagens, novidades",       "palavras": ["notícia", "mensagem", "novidade", "velocidade"]},
    2:  {"nome": "Trevo",        "tema": "pequena sorte, oportunidade breve, esperança", "palavras": ["sorte", "chance", "esperança", "oportunidade"]},
    3:  {"nome": "Navio",        "tema": "viagem, movimento, negócios externos, busca",  "palavras": ["viagem", "mudança", "partir", "distância"]},
    4:  {"nome": "Casa",         "tema": "lar, família, segurança, proteção",            "palavras": ["casa", "lar", "família", "segurança", "moradia"]},
    5:  {"nome": "Árvore",       "tema": "saúde, crescimento lento, raízes, karma",      "palavras": ["saúde", "crescimento", "raízes", "ancestral"]},
    6:  {"nome": "Nuvens",       "tema": "confusão, dúvida, situação obscura",           "palavras": ["confusão", "dúvida", "incerteza", "neblina"]},
    7:  {"nome": "Cobra",        "tema": "transformação, perigo velado, inteligência",   "palavras": ["traição", "intriga", "transformação", "perigo"]},
    8:  {"nome": "Caixão",       "tema": "fim, encerramento, doença, transformação",     "palavras": ["fim", "encerramento", "doença", "luto", "término"]},
    9:  {"nome": "Buquê",        "tema": "beleza, presentes, alegria, reconhecimento",   "palavras": ["alegria", "presente", "reconhecimento", "beleza"]},
    10: {"nome": "Foice",        "tema": "corte repentino, decisão, colheita, perigo",   "palavras": ["corte", "separação", "decisão", "acidente"]},
    11: {"nome": "Chicote",      "tema": "conflito, repetição, discussão, padrão",       "palavras": ["conflito", "briga", "discussão", "repetição", "abuso"]},
    12: {"nome": "Pássaros",     "tema": "comunicação, conversas, ansiedade, casal",     "palavras": ["conversa", "ansiedade", "casal", "comunicação"]},
    13: {"nome": "Criança",      "tema": "novo começo, inocência, criança, pequenez",    "palavras": ["início", "inocência", "criança", "novo", "pequeno"]},
    14: {"nome": "Raposa",       "tema": "astúcia, trabalho, cautela, engano",           "palavras": ["trabalho", "astúcia", "engano", "cautela", "profissão"]},
    15: {"nome": "Urso",         "tema": "força, dinheiro, chefe, proteção, poder",      "palavras": ["dinheiro", "chefe", "poder", "força", "finanças"]},
    16: {"nome": "Estrela",      "tema": "esperança, guia, destino, espiritualidade",    "palavras": ["esperança", "destino", "guia", "espiritualidade"]},
    17: {"nome": "Cegonha",      "tema": "mudança positiva, gravidez, evolução",         "palavras": ["mudança", "gravidez", "melhora", "evolução"]},
    18: {"nome": "Cachorro",     "tema": "amizade, lealdade, apoio, confiança",          "palavras": ["amigo", "lealdade", "confiança", "apoio"]},
    19: {"nome": "Torre",        "tema": "solidão, instituições, ambição, isolamento",   "palavras": ["solidão", "isolamento", "empresa", "hospital", "prisão"]},
    20: {"nome": "Jardim",       "tema": "público, eventos sociais, redes, encontros",   "palavras": ["público", "redes", "evento", "social", "comunidade"]},
    21: {"nome": "Montanha",     "tema": "obstáculo, bloqueio, atraso, desafio",         "palavras": ["obstáculo", "bloqueio", "atraso", "dificuldade"]},
    22: {"nome": "Caminhos",     "tema": "escolha, bifurcação, decisão, alternativas",   "palavras": ["escolha", "decisão", "alternativa", "caminho"]},
    23: {"nome": "Camundongos",  "tema": "perda, deterioração, ansiedade, escassez",     "palavras": ["perda", "escassez", "deterioração", "roubo", "doença"]},
    24: {"nome": "Coração",      "tema": "amor, sentimentos, generosidade, paixão",      "palavras": ["amor", "sentimento", "paixão", "generosidade"]},
    25: {"nome": "Anel",         "tema": "compromisso, contrato, aliança, ciclo",        "palavras": ["compromisso", "contrato", "casamento", "aliança"]},
    26: {"nome": "Livro",        "tema": "segredos, conhecimento, estudo, mistério",     "palavras": ["segredo", "conhecimento", "estudo", "mistério", "livro"]},
    27: {"nome": "Carta",        "tema": "comunicação formal, documentos, notícias",     "palavras": ["documento", "carta", "contrato", "notícia formal"]},
    28: {"nome": "Homem",        "tema": "figura masculina, o consultante (H), parceiro","palavras": ["homem", "parceiro", "pai", "chefe masculino"]},
    29: {"nome": "Mulher",       "tema": "figura feminina, a consultante (M), parceira", "palavras": ["mulher", "parceira", "mãe", "chefe feminina"]},
    30: {"nome": "Lírios",       "tema": "paz, maturidade, experiência, sexualidade",    "palavras": ["paz", "maturidade", "harmonia", "experiência"]},
    31: {"nome": "Sol",          "tema": "sucesso, clareza, energia, vitória, verão",    "palavras": ["sucesso", "vitória", "clareza", "energia", "positivo"]},
    32: {"nome": "Lua",          "tema": "emoções, instinto, fama, reconhecimento",      "palavras": ["emoção", "instinto", "fama", "sonho", "ciclo lunar"]},
    33: {"nome": "Chave",        "tema": "solução, revelação, acesso, resposta",         "palavras": ["solução", "resposta", "acesso", "revelação"]},
    34: {"nome": "Peixe",        "tema": "dinheiro fluindo, independência, negócios",    "palavras": ["negócio", "renda", "fluxo", "independência financeira"]},
    35: {"nome": "Âncora",       "tema": "estabilidade, persistência, trabalho longo",   "palavras": ["estabilidade", "persistência", "trabalho", "fixação"]},
    36: {"nome": "Cruz",         "tema": "destino, karma, peso, fé, sofrimento",         "palavras": ["destino", "karma", "fé", "sofrimento", "missão"]},
}


def lenormand_por_pergunta(texto: str) -> list[dict]:
    """Sugere cartas Lenormand mais relevantes para a pergunta do usuário."""
    texto_lower = texto.lower()
    encontradas = []
    for numero, dados in LENORMAND.items():
        for palavra in dados["palavras"]:
            if palavra.lower() in texto_lower:
                encontradas.append({"numero": numero, **dados})
                break
    return encontradas[:5] if encontradas else [
        {"numero": 16, **LENORMAND[16]},
        {"numero": 31, **LENORMAND[31]},
        {"numero": 33, **LENORMAND[33]},
    ]


def tirar_cartas_lenormand(quantidade: int = 3, seed: int = None) -> list[dict]:
    """Tira cartas aleatórias do Lenormand (para uso em geração de código)."""
    import random
    if seed:
        random.seed(seed)
    numeros = random.sample(list(LENORMAND.keys()), min(quantidade, 36))
    return [{"numero": n, **LENORMAND[n]} for n in numeros]

"""
MÓDULO CHAKRAS
7 centros energéticos principais com frequências, cores, números e intenções.
"""

CHAKRAS = {
    1: {
        "nome": "Muladhara (Raiz)",
        "elemento": "Terra",
        "cor": "Vermelho",
        "frequencia_hz": 396,
        "localizacao": "Base da coluna",
        "temas": ["segurança", "sobrevivência", "instinto", "base material", "dinheiro", "corpo"],
        "desequilibrio": ["medo", "insegurança", "instabilidade financeira", "desconexão"],
        "afirmacao": "Estou seguro, enraizado e sustentado pela vida.",
        "numero_vibracional": 1,
        "codigo_grabovoi_associado": "518 498 1489",
        "mantra": "LAM",
    },
    2: {
        "nome": "Svadhisthana (Sacral)",
        "elemento": "Água",
        "cor": "Laranja",
        "frequencia_hz": 417,
        "localizacao": "Abdômen inferior",
        "temas": ["criatividade", "sexualidade", "prazer", "emoções", "relacionamentos íntimos"],
        "desequilibrio": ["culpa", "bloqueio criativo", "dependência emocional"],
        "afirmacao": "Fluo com a vida. Minhas emoções são livres e saudáveis.",
        "numero_vibracional": 2,
        "codigo_grabovoi_associado": "317 214 891",
        "mantra": "VAM",
    },
    3: {
        "nome": "Manipura (Plexo Solar)",
        "elemento": "Fogo",
        "cor": "Amarelo",
        "frequencia_hz": 528,
        "localizacao": "Região do estômago",
        "temas": ["poder pessoal", "autoestima", "vontade", "determinação", "liderança"],
        "desequilibrio": ["vergonha", "passividade", "excesso de controle", "vitimização"],
        "afirmacao": "Sou forte, confiante e capaz de criar minha realidade.",
        "numero_vibracional": 3,
        "codigo_grabovoi_associado": "888 412 108",
        "mantra": "RAM",
    },
    4: {
        "nome": "Anahata (Coração)",
        "elemento": "Ar",
        "cor": "Verde",
        "frequencia_hz": 639,
        "localizacao": "Centro do peito",
        "temas": ["amor", "compaixão", "perdão", "conexão", "cura emocional"],
        "desequilibrio": ["mágoa", "isolamento", "ciúme", "dificuldade de amar"],
        "afirmacao": "Meu coração está aberto. Dou e recebo amor livremente.",
        "numero_vibracional": 6,
        "codigo_grabovoi_associado": "888 412 1289018",
        "mantra": "YAM",
    },
    5: {
        "nome": "Vishuddha (Garganta)",
        "elemento": "Éter",
        "cor": "Azul",
        "frequencia_hz": 741,
        "localizacao": "Garganta",
        "temas": ["comunicação", "expressão", "verdade", "criatividade verbal", "autenticidade"],
        "desequilibrio": ["silêncio forçado", "mentira", "dificuldade de se expressar"],
        "afirmacao": "Falo minha verdade com clareza e compaixão.",
        "numero_vibracional": 5,
        "codigo_grabovoi_associado": "319 819 1319",
        "mantra": "HAM",
    },
    6: {
        "nome": "Ajna (Terceiro Olho)",
        "elemento": "Luz",
        "cor": "Índigo",
        "frequencia_hz": 852,
        "localizacao": "Entre as sobrancelhas",
        "temas": ["intuição", "visão interior", "sabedoria", "percepção", "clarividência"],
        "desequilibrio": ["confusão mental", "ilusões", "falta de foco", "desconexão espiritual"],
        "afirmacao": "Confio na minha intuição. Vejo com clareza a verdade em tudo.",
        "numero_vibracional": 7,
        "codigo_grabovoi_associado": "241 891 531",
        "mantra": "OM",
    },
    7: {
        "nome": "Sahasrara (Coroa)",
        "elemento": "Consciência",
        "cor": "Violeta / Branco",
        "frequencia_hz": 963,
        "localizacao": "Topo da cabeça",
        "temas": ["conexão divina", "propósito", "iluminação", "unidade", "transcendência"],
        "desequilibrio": ["desconexão espiritual", "apego material excessivo", "vazio existencial"],
        "afirmacao": "Estou conectado ao divino. Sou parte do todo.",
        "numero_vibracional": 9,
        "codigo_grabovoi_associado": "891 481 4891",
        "mantra": "AUM",
    },
}

NUMERO_PARA_CHAKRA = {
    1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 4, 7: 6, 8: 3, 9: 7
}


def chakra_por_numero(numero: int) -> dict:
    """Retorna o chakra mais associado a um número de 1-9."""
    chakra_id = NUMERO_PARA_CHAKRA.get(numero % 9 or 9, 4)
    return {**CHAKRAS[chakra_id], "id": chakra_id}


def chakras_por_tema(texto: str) -> list[dict]:
    """Detecta chakras desequilibrados a partir de palavras-chave na pergunta."""
    texto_lower = texto.lower()
    ativados = []
    for chakra_id, dados in CHAKRAS.items():
        for tema in dados["temas"] + dados["desequilibrio"]:
            if tema.lower() in texto_lower:
                if chakra_id not in [c["id"] for c in ativados]:
                    ativados.append({**dados, "id": chakra_id})
                break
    return ativados if ativados else [{**CHAKRAS[4], "id": 4}]


def sequencia_frequencias(chakras_ids: list[int]) -> str:
    """Gera uma sequência de frequências Hz para meditação."""
    freqs = [str(CHAKRAS[c]["frequencia_hz"]) for c in chakras_ids if c in CHAKRAS]
    return " → ".join(freqs) + " Hz"

"""
MÓDULO SISTEMAS
Cálculos de numerologia pitagórica, astrologia simplificada,
cabala (gematria) e análise de intenção/pergunta.
"""


class SistemaNumerologico:

    NUMEROS_MESTRES = {11, 22, 33}

    @staticmethod
    def reduzir(num: int) -> int:
        while num > 9 and num not in SistemaNumerologico.NUMEROS_MESTRES:
            num = sum(int(d) for d in str(num))
        return num

    @classmethod
    def caminho_de_vida(cls, data: str) -> int:
        """Soma todos os dígitos da data de nascimento (DD/MM/AAAA)."""
        digitos = data.replace("/", "")
        return cls.reduzir(sum(int(d) for d in digitos))

    @classmethod
    def numero_do_nome(cls, nome: str) -> int:
        """Tabela pitagórica — soma os valores das letras do nome."""
        tabela = {
            "A": 1, "J": 1, "S": 1,
            "B": 2, "K": 2, "T": 2,
            "C": 3, "L": 3, "U": 3,
            "D": 4, "M": 4, "V": 4,
            "E": 5, "N": 5, "W": 5,
            "F": 6, "O": 6, "X": 6,
            "G": 7, "P": 7, "Y": 7,
            "H": 8, "Q": 8, "Z": 8,
            "I": 9, "R": 9,
        }
        soma = sum(tabela.get(l, 0) for l in nome.upper() if l.isalpha())
        return cls.reduzir(soma)

    @classmethod
    def numero_alma(cls, nome: str) -> int:
        """Apenas vogais — desejo da alma."""
        vogais = "AEIOU"
        tabela = {"A": 1, "E": 5, "I": 9, "O": 6, "U": 3}
        soma = sum(tabela.get(l, 0) for l in nome.upper() if l in vogais)
        return cls.reduzir(soma)

    @classmethod
    def numero_personalidade(cls, nome: str) -> int:
        """Apenas consoantes — face externa."""
        tabela = {
            "B": 2, "C": 3, "D": 4, "F": 6, "G": 7, "H": 8,
            "J": 1, "K": 2, "L": 3, "M": 4, "N": 5, "P": 7,
            "Q": 8, "R": 9, "S": 1, "T": 2, "V": 4, "W": 5,
            "X": 6, "Y": 7, "Z": 8,
        }
        soma = sum(tabela.get(l, 0) for l in nome.upper() if l.isalpha())
        return cls.reduzir(soma)

    @classmethod
    def ano_pessoal(cls, dia: int, mes: int) -> int:
        """Ano pessoal = dia + mês + ano atual."""
        from datetime import datetime
        ano_atual = datetime.now().year
        return cls.reduzir(dia + mes + sum(int(d) for d in str(ano_atual)))

    @classmethod
    def mes_pessoal(cls, ano_pessoal: int) -> int:
        """Mês pessoal = ano pessoal + mês atual."""
        from datetime import datetime
        return cls.reduzir(ano_pessoal + datetime.now().month)


class SistemaAstrologico:

    _SIGNOS = [
        (1, 20, "CAPRICÓRNIO", "TERRA"),
        (2, 19, "AQUÁRIO",     "AR"),
        (3, 21, "PEIXES",      "ÁGUA"),
        (4, 20, "ÁRIES",       "FOGO"),
        (5, 21, "TOURO",       "TERRA"),
        (6, 21, "GÊMEOS",      "AR"),
        (7, 23, "CÂNCER",      "ÁGUA"),
        (8, 23, "LEÃO",        "FOGO"),
        (9, 23, "VIRGEM",      "TERRA"),
        (10, 23, "LIBRA",      "AR"),
        (11, 22, "ESCORPIÃO",  "ÁGUA"),
        (12, 22, "SAGITÁRIO",  "FOGO"),
        (12, 31, "CAPRICÓRNIO","TERRA"),
    ]

    NUMERO_ELEMENTO = {"FOGO": 9, "TERRA": 4, "AR": 7, "ÁGUA": 3}

    @classmethod
    def obter_signo(cls, dia: int, mes: int) -> tuple[str, str]:
        for m, d, signo, elemento in cls._SIGNOS:
            if mes == m and dia >= d:
                return signo, elemento
            if mes == m + 1 and dia < d:
                return signo, elemento
        return "CAPRICÓRNIO", "TERRA"

    @classmethod
    def numero_elemento(cls, elemento: str) -> int:
        return cls.NUMERO_ELEMENTO.get(elemento.upper(), 5)


class SistemaCabala:
    """Gematria simplificada adaptada para o alfabeto latino."""

    _TABELA = {
        "A": 1,  "B": 2,  "C": 3,  "D": 4,  "E": 5,
        "F": 6,  "G": 7,  "H": 8,  "I": 9,  "J": 10,
        "K": 20, "L": 30, "M": 40, "N": 50, "O": 70,
        "P": 80, "Q": 100,"R": 200,"S": 300,"T": 400,
        "U": 6,  "V": 6,  "W": 6,  "X": 60, "Y": 10, "Z": 7,
    }

    SEFIROT = {
        1: "Kether (Coroa) — unidade divina",
        2: "Chokmah (Sabedoria) — revelação",
        3: "Binah (Compreensão) — forma",
        4: "Chesed (Misericórdia) — amor expansivo",
        5: "Gevurah (Severidade) — força e limites",
        6: "Tiferet (Beleza) — equilíbrio central",
        7: "Netzach (Vitória) — emoção e natureza",
        8: "Hod (Esplendor) — intelecto e comunicação",
        9: "Yesod (Fundação) — inconsciente e luna",
        0: "Malkuth (Reino) — manifestação no plano físico",
    }

    @classmethod
    def gematria(cls, texto: str) -> int:
        soma = sum(cls._TABELA.get(l, 0) for l in texto.upper() if l.isalpha())
        while soma > 9 and soma not in {11, 22}:
            soma = sum(int(d) for d in str(soma))
        return soma

    @classmethod
    def sefira(cls, numero: int) -> str:
        return cls.SEFIROT.get(numero % 10, "Tiferet (Beleza)")


class AnalisadorPergunta:

    _TEMAS = {
        "amor":        {"codigo": 2,  "palavras": ["amor", "relacionamento", "casamento", "afeto", "paixão", "parceiro", "namorad"]},
        "prosperidade":{"codigo": 8,  "palavras": ["dinheiro", "prosperidade", "abundância", "financeiro", "riqueza", "emprego", "trabalho", "carreira"]},
        "saude":       {"codigo": 7,  "palavras": ["saúde", "cura", "doença", "corpo", "bem-estar", "dor", "hospital"]},
        "familia":     {"codigo": 4,  "palavras": ["família", "herança", "parentes", "filhos", "mãe", "pai", "ancestral"]},
        "espiritualidade":{"codigo": 9,"palavras": ["espiritual", "propósito", "missão", "karma", "evolução", "consciência"]},
        "criatividade":{"codigo": 3,  "palavras": ["criatividade", "arte", "expressão", "projeto", "criar", "inspiração"]},
        "mudanca":     {"codigo": 5,  "palavras": ["mudança", "transição", "decisão", "caminho", "novo", "recomeço"]},
        "paz":         {"codigo": 6,  "palavras": ["paz", "harmonia", "equilíbrio", "conflito", "briga", "ansiedade"]},
        "autoconhecimento":{"codigo": 1,"palavras": ["eu", "identidade", "quem sou", "autoconhecimento", "propósito pessoal"]},
    }

    @classmethod
    def analisar(cls, pergunta: str) -> dict:
        texto = pergunta.lower()
        detectados = []
        for tema, dados in cls._TEMAS.items():
            for palavra in dados["palavras"]:
                if palavra in texto:
                    detectados.append({"tema": tema, "codigo": dados["codigo"]})
                    break
        return detectados[0] if detectados else {"tema": "geral", "codigo": 5}

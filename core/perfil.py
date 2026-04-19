"""
MÓDULO PERFIL
Classe central que armazena os dados do usuário e os resultados calculados.
"""
from datetime import datetime


class PerfilPessoal:
    def __init__(self, nome: str, data_nascimento: str, pergunta: str, preferencias: dict = None):
        self.nome = nome.upper().strip()
        self.data_nascimento = data_nascimento  # formato DD/MM/AAAA
        self.pergunta = pergunta.strip()
        self.preferencias = preferencias or {
            "numerologia": 1.0,
            "astrologia":  0.8,
            "cabala":      0.7,
            "chakras":     0.6,
            "grabovoi":    0.9,
            "tarot":       0.7,
            "lenormand":   0.6,
        }

        # Resultados calculados (preenchidos pelo Gerador)
        self.signo_solar = None
        self.elemento = None
        self.numeros_chave = {}
        self.assinatura = {}

    @property
    def idade(self) -> int:
        nasc = datetime.strptime(self.data_nascimento, "%d/%m/%Y")
        hoje = datetime.now()
        return hoje.year - nasc.year - ((hoje.month, hoje.day) < (nasc.month, nasc.day))

    @property
    def dia_nasc(self) -> int:
        return int(self.data_nascimento.split("/")[0])

    @property
    def mes_nasc(self) -> int:
        return int(self.data_nascimento.split("/")[1])

    @property
    def ano_nasc(self) -> int:
        return int(self.data_nascimento.split("/")[2])

    def __str__(self):
        return f"{self.nome} | {self.data_nascimento} | \"{self.pergunta[:60]}...\""

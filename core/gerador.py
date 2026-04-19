"""
MÓDULO GERADOR
Integra todos os sistemas (numerologia, astrologia, cabala, grabovoi,
chakras, tarot) e produz o código pessoal unificado + interpretação.
"""
from core.perfil import PerfilPessoal
from core.sistemas import SistemaNumerologico, SistemaAstrologico, SistemaCabala, AnalisadorPergunta
from core.grabovoi import buscar_codigo_por_tema, gerar_variacao_pessoal, interpretacao_grabovoi
from core.chakras import chakra_por_numero, chakras_por_tema, sequencia_frequencias
from core.tarot import arcano_por_numero, lenormand_por_pergunta


SIGNIFICADOS = {
    1: "início, liderança, vontade criativa",
    2: "parceria, equilíbrio, receptividade",
    3: "expressão, criatividade, comunicação",
    4: "estrutura, trabalho, estabilidade",
    5: "mudança, liberdade, transformação",
    6: "harmonia, responsabilidade, cura",
    7: "espiritualidade, análise, sabedoria",
    8: "abundância, poder, manifestação",
    9: "completude, humanitarismo, sabedoria universal",
    11: "iluminação espiritual, intuição elevada",
    22: "construção em grande escala, potencial máximo",
    33: "amor universal, serviço, cura",
}


class GeradorCodigo:
    def __init__(self, perfil: PerfilPessoal):
        self.perfil = perfil
        self._calcular_perfil()

    # ──────────────────────────────────────────
    #  CÁLCULO INICIAL DO PERFIL
    # ──────────────────────────────────────────
    def _calcular_perfil(self):
        num = SistemaNumerologico
        p = self.perfil

        p.numeros_chave["caminho_vida"]    = num.caminho_de_vida(p.data_nascimento)
        p.numeros_chave["numero_nome"]     = num.numero_do_nome(p.nome)
        p.numeros_chave["alma"]            = num.numero_alma(p.nome)
        p.numeros_chave["personalidade"]   = num.numero_personalidade(p.nome)
        p.numeros_chave["ano_pessoal"]     = num.ano_pessoal(p.dia_nasc, p.mes_nasc)
        p.numeros_chave["mes_pessoal"]     = num.mes_pessoal(p.numeros_chave["ano_pessoal"])

        p.signo_solar, p.elemento = SistemaAstrologico.obter_signo(p.dia_nasc, p.mes_nasc)
        p.numeros_chave["elemento_valor"]  = SistemaAstrologico.numero_elemento(p.elemento)

        p.numeros_chave["gematria"]        = SistemaCabala.gematria(p.nome)
        p.numeros_chave["sefira"]          = SistemaCabala.sefira(p.numeros_chave["gematria"])

        tema_info = AnalisadorPergunta.analisar(p.pergunta)
        p.numeros_chave["tema"]            = tema_info["codigo"]
        p.numeros_chave["tema_nome"]       = tema_info["tema"]

        ciclo_idade = p.idade % 9 or 9
        p.numeros_chave["ciclo_idade"]     = ciclo_idade

    # ──────────────────────────────────────────
    #  GERAÇÃO DO CÓDIGO BASE
    # ──────────────────────────────────────────
    def codigo_base(self) -> int:
        k = self.perfil.numeros_chave
        pref = self.perfil.preferencias

        # Cada sistema contribui com peso relativo
        contribuicoes = {
            "numerologia": k["caminho_vida"] * 100 * pref.get("numerologia", 1.0),
            "nome":        k["numero_nome"]  * 10  * pref.get("numerologia", 1.0),
            "astrologia":  k["elemento_valor"] * 7 * pref.get("astrologia",  0.8),
            "cabala":      k["gematria"] * 5       * pref.get("cabala",       0.7),
            "tema":        k["tema"] * 3,
            "ciclo":       k["ciclo_idade"],
        }

        total = int(sum(contribuicoes.values()))
        # Mantém entre 3 e 7 dígitos
        s = str(total)
        if len(s) > 7:
            s = s[:7]
        return int(s)

    # ──────────────────────────────────────────
    #  VARIAÇÕES CONTEXTUAIS
    # ──────────────────────────────────────────
    def variacoes(self) -> dict:
        base = self.codigo_base()
        s = str(base)
        cv = self.perfil.numeros_chave["caminho_vida"]
        return {
            "meditacao":   int(s[::-1]),
            "acao":        int(s + str(cv)),
            "cura":        int("7".join(list(s))),
            "protecao":    int(s + "918"),
            "manifestacao":int(s + "11"),
            "manha":       base + 1,
            "noite":       base + 7,
        }

    # ──────────────────────────────────────────
    #  GRABOVOI PERSONALIZADO
    # ──────────────────────────────────────────
    def grabovoi(self) -> list[dict]:
        codigos = buscar_codigo_por_tema(self.perfil.pergunta)
        cv = self.perfil.numeros_chave["caminho_vida"]
        for item in codigos:
            item["codigo_pessoal"] = gerar_variacao_pessoal(item["codigo"], cv)
            item["interpretacao"] = interpretacao_grabovoi(item["codigo"])
        return codigos

    # ──────────────────────────────────────────
    #  CHAKRA E FREQUÊNCIAS
    # ──────────────────────────────────────────
    def chakras(self) -> dict:
        cv = self.perfil.numeros_chave["caminho_vida"]
        chakra_principal = chakra_por_numero(cv)
        chakras_ativos = chakras_por_tema(self.perfil.pergunta)
        ids = list({chakra_principal["id"]} | {c["id"] for c in chakras_ativos})
        ids.sort()
        return {
            "principal": chakra_principal,
            "ativos": chakras_ativos,
            "sequencia_hz": sequencia_frequencias(ids),
        }

    # ──────────────────────────────────────────
    #  TAROT E LENORMAND
    # ──────────────────────────────────────────
    def tarot(self) -> dict:
        base = self.codigo_base()
        arcano = arcano_por_numero(base % 22)
        lenormand = lenormand_por_pergunta(self.perfil.pergunta)
        return {
            "arcano_pessoal": arcano,
            "lenormand_sugerido": lenormand,
        }

    # ──────────────────────────────────────────
    #  RELATÓRIO COMPLETO
    # ──────────────────────────────────────────
    def relatorio(self) -> dict:
        k = self.perfil.numeros_chave
        base = self.codigo_base()

        return {
            "perfil": {
                "nome":          self.perfil.nome,
                "data":          self.perfil.data_nascimento,
                "pergunta":      self.perfil.pergunta,
                "signo":         self.perfil.signo_solar,
                "elemento":      self.perfil.elemento,
                "idade":         self.perfil.idade,
            },
            "numeros": {
                "caminho_vida":  k["caminho_vida"],
                "numero_nome":   k["numero_nome"],
                "alma":          k["alma"],
                "personalidade": k["personalidade"],
                "ano_pessoal":   k["ano_pessoal"],
                "mes_pessoal":   k["mes_pessoal"],
                "gematria":      k["gematria"],
                "sefira":        k["sefira"],
                "tema":          k["tema_nome"],
            },
            "codigo_base":  base,
            "variacoes":    self.variacoes(),
            "grabovoi":     self.grabovoi(),
            "chakras":      self.chakras(),
            "tarot":        self.tarot(),
            "significados": {
                "caminho_vida": SIGNIFICADOS.get(k["caminho_vida"], "energia única"),
                "nome":         SIGNIFICADOS.get(k["numero_nome"], "energia única"),
                "alma":         SIGNIFICADOS.get(k["alma"], "energia única"),
            },
        }

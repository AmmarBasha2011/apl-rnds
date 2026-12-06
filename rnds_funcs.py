"""مولّد تلقائياً — مكتبة rnds لـ APL.

مكتبة rnds للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rnds، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RNDS_FUNCS = {
    "رندس_سيستيماس_بارا_وفيسيال": "rnds.sistemas.para_oficial",
    "رندس_سيستيماس_دي_وفيسيال": "rnds.sistemas.de_oficial",
    "رندس_سيستيماس_يدينتيفيكادور_دوكومينتو": "rnds.sistemas.identificador_documento",
    "رندس_فاليداكاو_اتشادو": "rnds.validacao.Achado",
    "رندس_فاليداكاو_فاليدار": "rnds.validacao.validar",
    "رندس_كبف_فاليدو": "rnds.cpf.valido",
    "رندس_كبف_نورماليزار": "rnds.cpf.normalizar",
    "رندس_كبف_يدينتيفيكا_بيسو": "rnds.cpf.identifica_pessoa",
    "رندس_كلينت_بوندل_ينفاليدو": "rnds.cliente.BundleInvalido",
    "رندس_كلينت_توكين": "rnds.cliente.Token",
    "رندس_كلينت_توكين_يكسبيرادو": "rnds.cliente.Token.expirado",
    "رندس_كلينت_ريديريسيونامينتو_ريكوسادو": "rnds.cliente.RedirecionamentoRecusado",
    "رندس_كلينت_ريسولتادو_ينسيرتو": "rnds.cliente.ResultadoIncerto",
    "رندس_كلينت_ريكويسيكاو_ريكوسادا": "rnds.cliente.RequisicaoRecusada",
    "رندس_كلينت_سيم_بيرميساو": "rnds.cliente.SemPermissao",
    "رندس_كلينت_كلينت_يهر": "rnds.cliente.ClienteEhr",
    "رندس_كلينت_كلينت_يهر_أغلق": "rnds.cliente.ClienteEhr.close",
    "رندس_كلينت_كلينت_يهر_باسينت": "rnds.cliente.ClienteEhr.paciente",
    "رندس_كلينت_كلينت_يهر_بروفيسيونال": "rnds.cliente.ClienteEhr.profissional",
    "رندس_كلينت_كلينت_يهر_كاباسيداديس": "rnds.cliente.ClienteEhr.capacidades",
    "رندس_كلينت_كلينت_يهر_كونتيكستو_اتينديمينتو": "rnds.cliente.ClienteEhr.contexto_atendimento",
    "رندس_كلينت_كلينت_يهر_لوتاكويس": "rnds.cliente.ClienteEhr.lotacoes",
    "رندس_كلينت_كلينت_يهر_يستابيليسيمينتو": "rnds.cliente.ClienteEhr.estabelecimento",
    "رندس_كلينت_كلينت_يهر_ينفيار": "rnds.cliente.ClienteEhr.enviar",
    "رندس_كلينت_كونتيكستو_متلس": "rnds.cliente.contexto_mtls",
    "رندس_كلينت_ناو_اوتينتيكادو": "rnds.cliente.NaoAutenticado",
    "رندس_كلينت_ناو_ينكونترادو": "rnds.cliente.NaoEncontrado",
    "رندس_كلينت_وبتير_توكين": "rnds.cliente.obter_token",
    "رندس_كلينت_يرو_دي_كونيكساو": "rnds.cliente.ErroDeConexao",
    "رندس_كلينت_يرو_رندس": "rnds.cliente.ErroRnds",
    "رندس_كلينت_ينفيو": "rnds.cliente.Envio",
    "رندس_كنس_فاليدو": "rnds.cns.valido",
    "رندس_كنس_نورماليزار": "rnds.cns.normalizar",
    "رندس_كنس_يدينتيفيكا_بيسو": "rnds.cns.identifica_pessoa",
    "رندس_كنيس_فاليدو": "rnds.cnes.valido",
    "رندس_كنيس_نورماليزار": "rnds.cnes.normalizar",
    "رندس_كوديجوس_بوسكا": "rnds.codigos.busca",
    "رندس_كوديجوس_سيستيما": "rnds.codigos.Sistema",
    "رندس_كوديجوس_سيستيماس": "rnds.codigos.sistemas",
    "رندس_كوديجوس_فاليدو": "rnds.codigos.valido",
    "رندس_كوديجوس_كونسيتو": "rnds.codigos.Conceito",
    "رندس_كوديجوس_كونسيتوس": "rnds.codigos.conceitos",
}

RNDS_CONSTS = {
    "رندس_سيستيماس_CNES": "rnds.sistemas.CNES",
    "رندس_سيستيماس_CNS": "rnds.sistemas.CNS",
    "رندس_سيستيماس_CPF": "rnds.sistemas.CPF",
    "رندس_سيستيماس_LOCAL_CNES": "rnds.sistemas.LOCAL_CNES",
    "رندس_سيستيماس_LOCAL_CNS": "rnds.sistemas.LOCAL_CNS",
    "رندس_سيستيماس_LOCAL_CPF": "rnds.sistemas.LOCAL_CPF",
    "رندس_فاليداكاو_ليميت_BYTES": "rnds.validacao.LIMITE_BYTES",
    "رندس_فاليداكاو_ليميت_بروفونديداد": "rnds.validacao.LIMITE_PROFUNDIDADE",
}

IMPORT_MODULES = ['rnds', 'rnds.cliente', 'rnds.cnes', 'rnds.cns', 'rnds.codigos', 'rnds.cpf', 'rnds.sistemas', 'rnds.validacao']
IMPORT_CHECK = r"(?<![\w.])(?:rnds)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RNDS_HELP = [
    "# rnds - مكتبة rnds للغة APL",
]

_RNDS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rnds_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RNDS_CONSTS:
        return RNDS_CONSTS[word]
    if word in RNDS_FUNCS:
        return RNDS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RNDS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RNDS_TOKEN.sub(_rnds_replace, text)

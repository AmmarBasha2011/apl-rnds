# مكتبة rnds للغة APL

مكتبة rnds للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rnds`.

## التثبيت

```
عمار مكتبة تحميل rnds
```

أو من داخل مشروعك:

```apl
استورد rnds
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rnds`، فلازم تكون متسطبة:

```
pip install rnds
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 42، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رندس_سيستيماس_بارا_وفيسيال` | `rnds.sistemas.para_oficial` | دالة |
| `رندس_سيستيماس_دي_وفيسيال` | `rnds.sistemas.de_oficial` | دالة |
| `رندس_سيستيماس_يدينتيفيكادور_دوكومينتو` | `rnds.sistemas.identificador_documento` | دالة |
| `رندس_فاليداكاو_اتشادو` | `rnds.validacao.Achado` | دالة |
| `رندس_فاليداكاو_فاليدار` | `rnds.validacao.validar` | دالة |
| `رندس_كبف_فاليدو` | `rnds.cpf.valido` | دالة |
| `رندس_كبف_نورماليزار` | `rnds.cpf.normalizar` | دالة |
| `رندس_كبف_يدينتيفيكا_بيسو` | `rnds.cpf.identifica_pessoa` | دالة |
| `رندس_كلينت_بوندل_ينفاليدو` | `rnds.cliente.BundleInvalido` | دالة |
| `رندس_كلينت_توكين` | `rnds.cliente.Token` | دالة |
| `رندس_كلينت_توكين_يكسبيرادو` | `rnds.cliente.Token.expirado` | دالة |
| `رندس_كلينت_ريديريسيونامينتو_ريكوسادو` | `rnds.cliente.RedirecionamentoRecusado` | دالة |
| `رندس_كلينت_ريسولتادو_ينسيرتو` | `rnds.cliente.ResultadoIncerto` | دالة |
| `رندس_كلينت_ريكويسيكاو_ريكوسادا` | `rnds.cliente.RequisicaoRecusada` | دالة |
| `رندس_كلينت_سيم_بيرميساو` | `rnds.cliente.SemPermissao` | دالة |
| `رندس_كلينت_كلينت_يهر` | `rnds.cliente.ClienteEhr` | دالة |
| `رندس_كلينت_كلينت_يهر_أغلق` | `rnds.cliente.ClienteEhr.close` | دالة |
| `رندس_كلينت_كلينت_يهر_باسينت` | `rnds.cliente.ClienteEhr.paciente` | دالة |
| `رندس_كلينت_كلينت_يهر_بروفيسيونال` | `rnds.cliente.ClienteEhr.profissional` | دالة |
| `رندس_كلينت_كلينت_يهر_كاباسيداديس` | `rnds.cliente.ClienteEhr.capacidades` | دالة |
| `رندس_كلينت_كلينت_يهر_كونتيكستو_اتينديمينتو` | `rnds.cliente.ClienteEhr.contexto_atendimento` | دالة |
| `رندس_كلينت_كلينت_يهر_لوتاكويس` | `rnds.cliente.ClienteEhr.lotacoes` | دالة |
| `رندس_كلينت_كلينت_يهر_يستابيليسيمينتو` | `rnds.cliente.ClienteEhr.estabelecimento` | دالة |
| `رندس_كلينت_كلينت_يهر_ينفيار` | `rnds.cliente.ClienteEhr.enviar` | دالة |
| `رندس_كلينت_كونتيكستو_متلس` | `rnds.cliente.contexto_mtls` | دالة |
| `رندس_كلينت_ناو_اوتينتيكادو` | `rnds.cliente.NaoAutenticado` | دالة |
| `رندس_كلينت_ناو_ينكونترادو` | `rnds.cliente.NaoEncontrado` | دالة |
| `رندس_كلينت_وبتير_توكين` | `rnds.cliente.obter_token` | دالة |
| `رندس_كلينت_يرو_دي_كونيكساو` | `rnds.cliente.ErroDeConexao` | دالة |
| `رندس_كلينت_يرو_رندس` | `rnds.cliente.ErroRnds` | دالة |
| `رندس_كلينت_ينفيو` | `rnds.cliente.Envio` | دالة |
| `رندس_كنس_فاليدو` | `rnds.cns.valido` | دالة |
| `رندس_كنس_نورماليزار` | `rnds.cns.normalizar` | دالة |
| `رندس_كنس_يدينتيفيكا_بيسو` | `rnds.cns.identifica_pessoa` | دالة |
| `رندس_كنيس_فاليدو` | `rnds.cnes.valido` | دالة |
| `رندس_كنيس_نورماليزار` | `rnds.cnes.normalizar` | دالة |
| `رندس_كوديجوس_بوسكا` | `rnds.codigos.busca` | دالة |
| `رندس_كوديجوس_سيستيما` | `rnds.codigos.Sistema` | دالة |
| `رندس_كوديجوس_سيستيماس` | `rnds.codigos.sistemas` | دالة |
| `رندس_كوديجوس_فاليدو` | `rnds.codigos.valido` | دالة |
| `رندس_كوديجوس_كونسيتو` | `rnds.codigos.Conceito` | دالة |
| `رندس_كوديجوس_كونسيتوس` | `rnds.codigos.conceitos` | دالة |
| `رندس_سيستيماس_CNES` | `rnds.sistemas.CNES` | ثابت |
| `رندس_سيستيماس_CNS` | `rnds.sistemas.CNS` | ثابت |
| `رندس_سيستيماس_CPF` | `rnds.sistemas.CPF` | ثابت |
| `رندس_سيستيماس_LOCAL_CNES` | `rnds.sistemas.LOCAL_CNES` | ثابت |
| `رندس_سيستيماس_LOCAL_CNS` | `rnds.sistemas.LOCAL_CNS` | ثابت |
| `رندس_سيستيماس_LOCAL_CPF` | `rnds.sistemas.LOCAL_CPF` | ثابت |
| `رندس_فاليداكاو_ليميت_BYTES` | `rnds.validacao.LIMITE_BYTES` | ثابت |
| `رندس_فاليداكاو_ليميت_بروفونديداد` | `rnds.validacao.LIMITE_PROFUNDIDADE` | ثابت |

"""Catálogo do acervo de conteúdo (lido por acervo.py).

Cada post: id, titulo, produto (nexa | sales-coach | atlas), editoria, formato, pasta (origem no
repositório), telas (padrões glob a partir da raiz do repositório), video (opcional), capa
(opcional), legenda e texto (('arquivo', caminho) ou ('secao', caminho, título do cabeçalho[, n])
ou um texto literal), serie, medida e nota. Conteúdo novo entra aqui, com a legenda no .md da pasta.
"""
import os, re

S = 'social/'


def _sec(arquivo, titulo, n=1):
    return ('secao', S + arquivo, titulo, n)


def _arq(arquivo):
    return ('arquivo', S + arquivo)


POSTS = []
add = POSTS.append

# ── NEXA ──────────────────────────────────────────────────────────────────
add(dict(id='nexa-prazer', titulo='Prazer, NEXA (vídeo de lançamento)', produto='nexa', editoria='Institucional', formato='Vídeo',
         pasta=S + 'nexa-showreel', video=S + 'nexa-showreel/out/nexa-showreel.mp4', poster=11, medida='16:9 · 58s',
         legenda=_arq('nexa-showreel/legenda.md'),
         nota='Capa do vídeo: o frame do logo em cromo, por volta do segundo 11.'))
add(dict(id='ia-outubro', titulo='O que rolou na IA em outubro (1ª quinzena)', produto='nexa', editoria='Notícias', formato='Carrossel',
         pasta=S + 'carrossel-ia-outubro', telas=[S + 'carrossel-ia-outubro/saida/IA-outubro-*.jpg'], medida='4:5 · 8 telas',
         legenda=_arq('carrossel-ia-outubro/legenda.md'), serie='IA sem tecniquês'))
add(dict(id='anuncios-sites', titulo='Sites e landing pages a partir de R$ 1.500 (9 anúncios)', produto='nexa', editoria='Comercial', formato='Anúncio',
         pasta=S + 'anuncio-sites', telas=[S + 'anuncio-sites/out/*-feed.jpg', S + 'anuncio-sites/out/*-story.jpg'], medida='4:5 e 9:16 · 18 peças',
         legenda=_arq('anuncio-sites/anuncios.md'),
         nota='Destino: nexatech.ia.br/sites, com utm_content = id do anúncio. Marcas dos sites de exemplo fictícias; fotos do Unsplash.'))
add(dict(id='destaque-fabrica', titulo='Destaque · Fábrica de soluções', produto='nexa', editoria='Institucional', formato='Destaque',
         pasta=S + 'instagram-nexa/destaques', capa=S + 'instagram-nexa/jpg/capas/c9-fabrica.jpg',
         telas=[S + 'instagram-nexa/jpg/stories/d9-*.jpg'], medida='9:16 · 6 stories', serie='Destaques do perfil',
         texto=_sec('instagram-nexa/destaques/roteiro.md', '## 9 · Fábrica')))
add(dict(id='service-as-software', titulo='Você não precisa de mais um software (Service-as-a-Software)', produto='nexa', editoria='Conteúdo', formato='Carrossel',
         pasta=S + 'carrossel-service-as-software', telas=[S + 'carrossel-service-as-software/out/carrossel-*.jpg'], medida='4:5 · 6 telas',
         legenda=_sec('carrossel-service-as-software/legenda.md', '## Carrossel'), serie='Fábrica de soluções'))
add(dict(id='sc-reunioes-ouvidas', titulo='Quantas reuniões do seu time você ouviu esta semana?', produto='sales-coach', editoria='Comercial', formato='Carrossel',
         pasta=S + 'carrossel-sales-coach', telas=[S + 'carrossel-sales-coach/out/sc-*.jpg'], medida='4:5 · 8 telas',
         legenda=_sec('carrossel-sales-coach/legenda.md', '## Instagram'), serie='Fábrica de soluções',
         nota='Telas reais do produto (extensão e visual novo do app) com dados de exemplo. PDF para o LinkedIn em out/.'))
add(dict(id='case-clinica', titulo='Case ilustrativo: 1 em cada 4 pacientes faltava', produto='nexa', editoria='Conteúdo', formato='Carrossel',
         pasta=S + 'carrossel-case-clinica', telas=[S + 'carrossel-case-clinica/out/case-*.jpg'], medida='4:5 · 6 telas',
         legenda=_sec('carrossel-case-clinica/legenda.md', '## Instagram'), serie='Fábrica de soluções',
         nota='Case ilustrativo: clínica e números fictícios, de um cenário típico. PDF para o LinkedIn em out/.'))
add(dict(id='muse-brasil', titulo='Muse chega ao Brasil: o que muda na IA agêntica', produto='nexa', editoria='Conteúdo', formato='Carrossel',
         pasta=S + 'post-muse-brasil', telas=[S + 'post-muse-brasil/out/muse-*.jpg'], medida='4:5 · 6 telas',
         legenda=_sec('post-muse-brasil/legenda.md', '## Instagram'), serie='IA agêntica',
         nota='Comentário sobre o lançamento do Muse (Meta) no Brasil em 03/12/2026, sem logo da Meta. Tela 3 é ilustração NEXA. PDF para o LinkedIn em out/.'))
add(dict(id='muse-marcas', titulo='As maiores marcas do país dentro de um agente de IA', produto='nexa', editoria='Conteúdo', formato='Carrossel',
         pasta=S + 'post-muse-marcas', telas=[S + 'post-muse-marcas/out/marcas-*.jpg'], medida='4:5 · 8 telas',
         legenda=_sec('post-muse-marcas/legenda.md', '## Instagram'), serie='IA agêntica',
         nota='Hype do Muse (Meta) no Brasil e adoção de agentes de IA nas empresas. Telas 1 e 4 usam a campanha do @muse como reprodução, com crédito. Números com fonte. PDF para o LinkedIn em out/.'))
add(dict(id='nexa-quem-somos', titulo='Quem nós somos (post fixado)', produto='nexa', editoria='Institucional', formato='Post',
         pasta=S + 'nexa-quem-somos', telas=[S + 'nexa-quem-somos/out/quem-somos.jpg'], medida='4:5 · 1 tela',
         legenda=_sec('nexa-quem-somos/legenda.md', '## Quem nós somos'),
         nota='Para fixar na grade, par do "O que fazemos?". Teclas em lima geradas e repetidas, com as letras aplicadas por cima.'))
add(dict(id='nexa-o-que-fazemos', titulo='O que fazemos? (post fixado)', produto='nexa', editoria='Institucional', formato='Post',
         pasta=S + 'nexa-quem-somos', telas=[S + 'nexa-quem-somos/out/o-que-fazemos.jpg'], medida='4:5 · 1 tela',
         legenda=_sec('nexa-quem-somos/legenda.md', '## O que fazemos'),
         nota='Para fixar na grade, par do "Quem nós somos" e na mesma linguagem: pincel, seta à mão e a tecla em lima com o ponto de interrogação.'))
add(dict(id='claude-nao-resolve', titulo='5 problemas da empresa que o Claude não resolve', produto='nexa', editoria='Conteúdo', formato='Carrossel',
         pasta=S + 'carrossel-claude-nao-resolve', telas=[S + 'carrossel-claude-nao-resolve/out/card-*.jpg'], medida='4:5 · 7 telas',
         legenda=_sec('carrossel-claude-nao-resolve/legenda.md', '## Instagram'),
         nota='Capa com fios de poste emaranhados. Em cada problema, uma sessão do Claude.ai recriada ao lado de uma foto P&B do que ele não faz. Capa com a borda direita no tom da borda esquerda do post da planilha. CTA com a palavra SISTEMA.'))
add(dict(id='seguranca-01-rosto', titulo='O risco tem rosto.', produto='nexa', editoria='Conteúdo', formato='Post',
         pasta=S + 'posts-seguranca-ia', telas=[S + 'posts-seguranca-ia/out/01-rosto.jpg', S + 'posts-seguranca-ia/out/01-rosto-pincel.jpg'], medida='4:5 · 1 tela',
         legenda=_sec('posts-seguranca-ia/legendas.md', '## 1 · O risco tem rosto.'), serie='Segurança e IA',
         nota='Dark: fundo tinta, homem ao telefone em P&B dentro de ROSTO (lima). 62% das violações envolvem o fator humano (Verizon DBIR 2026).'))
add(dict(id='seguranca-02-controle', titulo='IA sem controle é o risco.', produto='nexa', editoria='Conteúdo', formato='Post',
         pasta=S + 'posts-seguranca-ia', telas=[S + 'posts-seguranca-ia/out/02-controle.jpg', S + 'posts-seguranca-ia/out/02-controle-pincel.jpg'], medida='4:5 · 1 tela',
         legenda=_sec('posts-seguranca-ia/legendas.md', '## 2 · IA sem controle é o risco.'), serie='Segurança e IA',
         nota='Light: ficha técnica em osso com grade, mão com chave atravessando CONTROLE, checklist permissão/limite/registro. 97% sem controle de acesso à IA (IBM 2025).'))
add(dict(id='seguranca-03-protege', titulo='A IA também protege.', produto='nexa', editoria='Conteúdo', formato='Post',
         pasta=S + 'posts-seguranca-ia', telas=[S + 'posts-seguranca-ia/out/03-protege.jpg', S + 'posts-seguranca-ia/out/03-protege-pincel.jpg'], medida='4:5 · 1 tela',
         legenda=_sec('posts-seguranca-ia/legendas.md', '## 3 · A IA também protege.'), serie='Segurança e IA',
         nota='Oliva: analista em duotone lima com interface de monitoramento (cantoneiras, varredura, painel). US$ 1,9 mi a menos por vazamento com IA na segurança (IBM 2026).'))
add(dict(id='seguranca-04-time-usa-ia', titulo='Seu time já usa IA. Só não te contou.', produto='nexa', editoria='Conteúdo', formato='Post',
         pasta=S + 'posts-seguranca-ia', telas=[S + 'posts-seguranca-ia/out/04-time-usa-ia.jpg', S + 'posts-seguranca-ia/out/04-time-usa-ia-pincel.jpg'], medida='4:5 · 1 tela',
         legenda=_sec('posts-seguranca-ia/legendas.md', '## 4 · Seu time já usa IA.'), serie='Segurança e IA',
         nota='Lima: mãos digitando no celular com a conversa de uma IA pessoal desenhada na tela (planilha de clientes sendo colada). 78% de quem usa IA leva a própria ferramenta (Microsoft e LinkedIn 2024). Versão com pincel: Só não te contou.'))
add(dict(id='seguranca-05-planilha', titulo='Sua empresa roda em planilha?', produto='nexa', editoria='Conteúdo', formato='Post',
         pasta=S + 'posts-seguranca-ia', telas=[S + 'posts-seguranca-ia/out/05-planilha.jpg', S + 'posts-seguranca-ia/out/05-planilha-pincel.jpg'], medida='4:5 · 1 tela',
         legenda=_sec('posts-seguranca-ia/legendas.md', '## 5 · Sua empresa roda em planilha?'), serie='Segurança e IA',
         nota='Dark: planilha impressa amassada atravessando PLANILHA?, etiquetas de erro em lima. 9 em 10 planilhas auditadas tinham erro (Panko).'))
add(dict(id='carrossel-5-perguntas-sistema-ia', titulo='5 perguntas antes de contratar um sistema feito com IA', produto='nexa', editoria='Conteúdo', formato='Carrossel',
         pasta=S + 'carrossel-perguntas-sistema-ia', telas=[S + 'carrossel-perguntas-sistema-ia/out/card-*.jpg', S + 'carrossel-perguntas-sistema-ia/out-pincel/card-*.jpg'], medida='4:5 · 7 telas',
         legenda=_sec('carrossel-perguntas-sistema-ia/legenda.md', '## Instagram'), serie='Segurança e IA',
         nota='Capa dark com uma mão segurando a caneta sobre um contrato desenhado, prestes a assinar (versão com pincel: antes de assinar escrito na folha); perguntas alternando osso (ficha técnica) e tinta, com a resposta esperada e a da NEXA; fecho lima: se a resposta for confia, desconfie.'))
add(dict(id='carrossel-plano-de-ia', titulo='Todo mundo quer IA. Quase ninguém tem plano.', produto='nexa', editoria='Conteúdo', formato='Carrossel',
         pasta=S + 'carrossel-plano-de-ia', telas=[S + 'carrossel-plano-de-ia/out/card-*.jpg', S + 'carrossel-plano-de-ia/out-pincel/card-*.jpg'], medida='4:5 · 7 telas',
         legenda=_sec('carrossel-plano-de-ia/legenda.md', '## Instagram'), serie='Segurança e IA',
         nota='Work Trend Index 2024: 79%, 60%, 75%, 39%, um número por tela com barra, cada tela num fundo (oliva, lima, tinta, osso); plano em 3 passos; fecho lima.'))
add(dict(id='seguranca-sem-ia', titulo='Sem IA. Invadido mesmo assim.', produto='nexa', editoria='Conteúdo', formato='Post',
         pasta=S + 'post-seguranca-ia', telas=[S + 'post-seguranca-ia/out/post-sem-ia.jpg'], medida='4:5 · 1 tela',
         legenda=_sec('post-seguranca-ia/legenda.md', '## Instagram (versão "Sem IA. Invadido mesmo assim.")'),
         nota='Segunda versão do post de segurança: o foco é que sistemas feitos do jeito tradicional, sem IA, também foram invadidos. Mesmo cadeado entrelaçado com o título e registro de incidentes reais em fade.'))
add(dict(id='seguranca-quem-invadiu', titulo='Quem invadiu foi a IA?', produto='nexa', editoria='Conteúdo', formato='Post',
         pasta=S + 'post-seguranca-ia', telas=[S + 'post-seguranca-ia/out/post.jpg'], medida='4:5 · 1 tela',
         legenda=_sec('post-seguranca-ia/legenda.md', '## Instagram'),
         nota='Fábrica de soluções: tira o medo de segurança em sistemas feitos com IA. Título em Anton. Cadeado arrombado recortado, em duotone tinta e lima, na frente de INVADIU com a palavra em contorno por cima; FOI A IA? sobre fundo liso. Versão minimalista: logo com Fábrica de soluções embaixo, título e texto; fundo lima com registro de incidentes reais em fade (JPMorgan, Capital One, Equifax, Yahoo, Banco Inter...), névoa e granulado.'))
add(dict(id='cinza-ponte', titulo='IA é a ponte entre a sua empresa e o resultado.', produto='nexa', editoria='Conteúdo', formato='Post',
         pasta=S + 'serie-cinza-ia', telas=[S + 'serie-cinza-ia/out/01-ponte.jpg'], medida='3:4 · 1 tela',
         legenda=_sec('serie-cinza-ia/legendas.md', '## 1 · IA é a ponte'), serie='Fileira cinza',
         nota='Primeiro da fileira cinza (passagem do grid claro para o escuro). Dois penhascos gerados, com uma barra de prompt de IA como ponte. Dado da IDC (2024, encomendado pela Microsoft): 3,7× de retorno médio por dólar investido em IA generativa.'))
add(dict(id='cinza-ctrl-c-ctrl-v', titulo='Seu time ainda vive de Ctrl C, Ctrl V?', produto='nexa', editoria='Conteúdo', formato='Post',
         pasta=S + 'serie-cinza-ia', telas=[S + 'serie-cinza-ia/out/02-ctrl-c-ctrl-v.jpg'], medida='3:4 · 1 tela',
         legenda=_sec('serie-cinza-ia/legendas.md', '## 2 · Seu time'), serie='Fileira cinza',
         nota='Segundo da fileira cinza, na estética dos posts fixados: giz, setas a lápis e teclas em lima.'))
add(dict(id='cinza-cliente-23h', titulo='Seu cliente chamou às 23h. Quem respondeu?', produto='nexa', editoria='Conteúdo', formato='Post',
         pasta=S + 'serie-cinza-ia', telas=[S + 'serie-cinza-ia/out/03-cliente-23h.jpg'], medida='3:4 · 1 tela',
         legenda=_sec('serie-cinza-ia/legendas.md', '## 3 · Seu cliente'), serie='Fileira cinza',
         nota='Terceiro da fileira cinza e transição para o preto, que entra pela esquerda. Conversa fictícia num celular desenhado em CSS.'))
add(dict(id='planilha-sistema', titulo='A planilha da sua empresa já virou pilha?', produto='nexa', editoria='Comercial', formato='Post',
         pasta=S + 'post-planilha-sistema', telas=[S + 'post-planilha-sistema/out/post.jpg'], medida='3:4 · 1 tela',
         legenda=_sec('post-planilha-sistema/legenda.md', '## Instagram'), serie='Fábrica de soluções',
         nota='Releitura de um post trazido pronto: sem o degradê preto, título inteiro no topo e um dashboard de sistema, com dados fictícios, encaixado por perspectiva no notebook da foto. A legenda é uma sugestão.'))
add(dict(id='serie-referencias-fabrica', titulo='Série fábrica: 8 releituras do topo ao fundo do funil', produto='nexa', editoria='Conteúdo', formato='Post',
         pasta=S + 'serie-referencias-fabrica', telas=[S + 'serie-referencias-fabrica/out/p*.jpg'], medida='4:5 · 8 posts avulsos',
         legenda=_sec('serie-referencias-fabrica/legenda.md', '## Instagram'), serie='Fábrica de soluções',
         nota='Oito posts avulsos, cada um no layout de uma referência (banquinho, mar e rua, escanteio, panfleto, teclas, pilha de papéis, teclado, homem no móvel). Imagens geradas no Higgsfield; textos em HTML. Legendas por post.'))
add(dict(id='fabrica-aviso', titulo='Aviso: pare de fazer tudo na mão', produto='nexa', editoria='Conteúdo', formato='Post',
         pasta=S + 'post-fabrica-aviso', telas=[S + 'post-fabrica-aviso/out/post.jpg'], medida='4:5 · 1 tela',
         legenda=_sec('post-fabrica-aviso/legenda.md', '## Instagram'), serie='Fábrica de soluções',
         nota='Releitura fiel de uma referência: janela de aviso nítida sobre monitor desfocado, fundo escuro com brilho lima, botões "Fazer depois" e "Automatizar". Tudo em HTML, dados fictícios.'))
add(dict(id='talita-processo', titulo='Talita no front: se nem você entende o seu processo', produto='nexa', editoria='Conteúdo', formato='Post',
         pasta=S + 'post-talita-processo', telas=[S + 'post-talita-processo/out/post.jpg', S + 'post-talita-processo/out/neutro.jpg'], medida='4:5 · 2 versões',
         legenda=_arq('post-talita-processo/legenda.md'), serie='Fábrica de soluções',
         nota='Primeiro post da linha com a Talita no front, para humanizar o perfil. Retrato real dela em preto e branco (e versão neutra); texto em branco sobre a gola alta e marca-texto lima.'))
add(dict(id='talita-primeira-coisa', titulo='Talita no front: a primeira coisa que eu peço', produto='nexa', editoria='Conteúdo', formato='Post',
         pasta=S + 'post-talita-opcoes', telas=[S + 'post-talita-opcoes/out/b.jpg', S + 'post-talita-opcoes/out/r.jpg', S + 'post-talita-opcoes/out/a.jpg', S + 'post-talita-opcoes/out/c.jpg'], medida='4:5 · 4 opções',
         legenda=_arq('post-talita-opcoes/legenda.md'), serie='Fábrica de soluções',
         nota='Fundo escuro em P&B com texto à esquerda e pincel lima (a escolhida), versão com foto real, e duas alternativas (estúdio e fluxograma).'))
add(dict(id='talita-serie-escura', titulo='Talita no front: série escura (sistemas e IA)', produto='nexa', editoria='Conteúdo', formato='Post',
         pasta=S + 'post-talita-escuro', telas=[S + 'post-talita-escuro/out/e*.jpg'], medida='4:5 · 6 posts avulsos',
         legenda=_arq('post-talita-escuro/legenda.md'), serie='Fábrica de soluções',
         nota='Talita sempre em P&B, fundo escuro, texto à esquerda com rótulo, título em dois pesos e pincel lima. Tom positivo, vendendo sistemas e IA.'))
add(dict(id='talita-prompt', titulo='Talita no front: prompt', produto='nexa', editoria='Conteúdo', formato='Post',
         pasta=S + 'post-talita-prompt', telas=[S + 'post-talita-prompt/out/feed.jpg', S + 'post-talita-prompt/out/story.jpg'], medida='4:5 e 9:16',
         legenda=_arq('post-talita-prompt/legenda.md'), serie='Fábrica de soluções',
         nota='Releitura fiel: Talita parada no meio da multidão em movimento, P&B, com o bloco PROMPT e o texto da fábrica.'))
add(dict(id='talita-nao-prometo', titulo='Talita no front: não prometo resolver o mundo com IA', produto='nexa', editoria='Conteúdo', formato='Post',
         pasta=S + 'post-talita-cenas', telas=[S + 'post-talita-cenas/out/final-diagnostico.jpg'], medida='4:5 · 1 tela',
         legenda=_sec('post-talita-cenas/legenda.md', '# Legenda com CTA · Não prometo resolver o mundo com IA'), serie='Fábrica de soluções',
         nota='Cena gerada por IA com o rosto e a mão reais da Talita: ative o rótulo "Conteúdo feito com IA" ao publicar. CTA pede comentário "diagnóstico" ou mensagem: responder no direct no mesmo dia.'))
add(dict(id='vazamentos', titulo='Carrossel: todo mundo manda pôr IA no negócio, ninguém diz por onde começar', produto='nexa', editoria='Comercial', formato='Carrossel',
         pasta=S + 'carrossel-vazamentos', telas=[S + 'carrossel-vazamentos/out/0*.jpg'], medida='4:5 · 5 telas',
         legenda=_arq('carrossel-vazamentos/legenda.md'), serie='Fábrica de soluções',
         nota='O cano emenda de um card para o outro: publicar na ordem. Render 3D próprio. CTA pede comentário "diagnóstico" ou mensagem: responder no direct no mesmo dia.'))
add(dict(id='casamento-ia', titulo='Carrossel: colocaram 17 IAs pra trabalhar, elas se casaram', produto='nexa', editoria='Comercial', formato='Carrossel',
         pasta=S + 'carrossel-casamento-ia', telas=[S + 'carrossel-casamento-ia/out-editorial/0*.jpg'], medida='4:5 · 7 telas',
         legenda=_arq('carrossel-casamento-ia/legenda.md'), serie='Fábrica de soluções',
         nota='Cenas geradas por IA: ative o rótulo "Conteúdo feito com IA" ao publicar. Gancho de notícia de dez/2026, fontes no README. CTA pede comentário "diagnóstico" ou mensagem: responder no direct no mesmo dia.'))
add(dict(id='historias-fabrica', titulo='Carrossel história: a Carla e a planilha de segunda', produto='nexa', editoria='Conteúdo', formato='Carrossel',
         pasta=S + 'carrossel-historias', telas=[S + 'carrossel-historias/out/fabrica-*.jpg'], medida='4:5 · 8 telas',
         legenda=_sec('carrossel-historias/legenda.md', '## Fábrica · a Carla e a planilha de segunda'), serie='Fábrica de soluções',
         nota='Formato post de texto com avatar da Talita. História ilustrativa, personagem fictícia.'))
add(dict(id='historias-sistemas', titulo='Carrossel história: o Marcelo e a planilha na unha', produto='nexa', editoria='Conteúdo', formato='Carrossel',
         pasta=S + 'carrossel-historias', telas=[S + 'carrossel-historias/out/sistemas-*.jpg'], medida='4:5 · 8 telas',
         legenda=_sec('carrossel-historias/legenda.md', '## Fábrica · o Marcelo e a planilha na unha'), serie='Fábrica de soluções',
         nota='Comercial preenche tudo à mão, financeiro com planilha paralela. Formato post de texto com avatar da Talita. História ilustrativa, personagem fictício.'))
add(dict(id='historias-natal', titulo='Carrossel história: o Marcelo e o fechamento do ano', produto='nexa', editoria='Conteúdo', formato='Carrossel',
         pasta=S + 'carrossel-historias', telas=[S + 'carrossel-historias/out-premium/natal-c-*.jpg'], medida='4:5 · 8 telas',
         legenda=_sec('carrossel-historias/legenda.md', '## Fábrica · o Marcelo e o fechamento do ano (24/12)'), serie='Fábrica de soluções',
         nota='Para publicar em 24/12. História ilustrativa, personagem fictício.'))
add(dict(id='historias-salescoach', titulo='Carrossel história: o Rafael e a venda que escapou', produto='sales-coach', editoria='Conteúdo', formato='Carrossel',
         pasta=S + 'carrossel-historias', telas=[S + 'carrossel-historias/out/salescoach-*.jpg'], medida='4:5 · 8 telas',
         legenda=_sec('carrossel-historias/legenda.md', '## Sales Coach · o Rafael e a venda que escapou'),
         nota='Formato post de texto com avatar da Talita. História ilustrativa, personagem fictício.'))
add(dict(id='podem-coexistir', titulo='Sim, tudo isso pode existir na sua empresa ao mesmo tempo', produto='nexa', editoria='Conteúdo', formato='Carrossel',
         pasta=S + 'carrossel-coexistir', telas=[S + 'carrossel-coexistir/out/*.jpg'], medida='3:4 · 10 cards',
         legenda=_arq('carrossel-coexistir/legenda.md')))
add(dict(id='implementar-ia', titulo='Implementar IA: a diferença é decisão', produto='nexa', editoria='Conteúdo', formato='Carrossel',
         pasta=S + 'carrossel-implementar-ia', telas=[S + 'carrossel-implementar-ia/out-colagem/*.jpg'], medida='3:4 · 6 cards',
         legenda=_arq('carrossel-implementar-ia/legenda.md')))
add(dict(id='skydive', titulo='OpenAI Skydive: vai matar o teclado e o mouse?', produto='nexa', editoria='Notícias', formato='Carrossel',
         pasta=S + 'carrossel-skydive', telas=[S + 'carrossel-skydive/out/*.jpg'], medida='3:4 · 11 cards (6 em vídeo)',
         legenda=_arq('carrossel-skydive/legenda.md'), serie='IA sem tecniquês',
         nota='Cards 02, 04, 05, 07, 09 e 10 são vídeos (MP4 em out/). Capa com foto gerada no Higgsfield.'))
add(dict(id='2020-2026', titulo='2020 e 2026: as ferramentas que mudaram tudo', produto='nexa', editoria='Conteúdo', formato='Post',
         pasta=S + 'post-2020-2026', telas=[S + 'post-2020-2026/out/post.jpg'], medida='4:5 · 1 tela',
         legenda=_sec('post-2020-2026/legenda.md', '## Instagram'), serie='Fábrica de soluções',
         nota='Réplica da referência "2020 x 2026" com menino e homem. Silhuetas geradas e vetorizadas; logos das ferramentas.'))
add(dict(id='case-cotacao', titulo='Case ilustrativo: 3 dias pra sair uma cotação', produto='nexa', editoria='Conteúdo', formato='Carrossel',
         pasta=S + 'carrossel-case-cotacao', telas=[S + 'carrossel-case-cotacao/out/case-*.jpg'], medida='4:5 · 8 telas',
         legenda=_sec('carrossel-case-cotacao/legenda.md', '## Instagram'), serie='Fábrica de soluções',
         nota='Case ilustrativo: distribuidora e números fictícios, de um cenário típico. PDF para o LinkedIn em out/.'))
add(dict(id='service-as-software-estaticos', titulo='Fluxograma honesto e estáticos com foto (A e B)', produto='nexa', editoria='Conteúdo', formato='Post',
         pasta=S + 'carrossel-service-as-software', telas=[S + 'carrossel-service-as-software/out/estatico-*.jpg'], medida='4:5 · 3 peças',
         legenda=_arq('carrossel-service-as-software/legenda.md'), serie='Fábrica de soluções',
         nota='O fluxograma é o estático principal; os dois com foto são alternativas (A pergunta, B afirma a solução).'))

# Série editorial na pegada do @nowdays (social/serie-nowdays)
NOWDAYS = [
    ('n1', 'dado-sem-conversa', 'Dado sem conversa é só planilha', 'nexa', 'Educativo'),
    ('n2', 'quantas-conversas', 'Quantas conversas do seu time você ouviu esta semana?', 'nexa', 'Conteúdo'),
    ('n3', 'cinco-livros', '5 livros para quem lidera pessoas', 'nexa', 'Conteúdo'),
    ('n4', 'ecossistema', 'Decidir sobre pessoas com dados', 'nexa', 'Comercial'),
    ('n5', 'dolar-e-ia', 'O dólar bateu R$ 6. Sua margem sentiu?', 'nexa', 'Conteúdo'),
    ('s1', 'reuniao-boa', 'Como saber se uma reunião de venda foi boa', 'sales-coach', 'Educativo'),
    ('s2', 'objecoes', 'O que responder quando o cliente diz "tá caro"', 'sales-coach', 'Conteúdo'),
    ('s3', 'melhor-vendedor-saiu', 'Seu melhor vendedor saiu. E o método dele?', 'sales-coach', 'Conteúdo'),
    ('s4', 'um-coach-em-cada-reuniao', 'Um coach em cada reunião do seu time', 'sales-coach', 'Comercial'),
    ('a1', 'clima-ou-360', 'Clima ou 360: qual pesquisa o seu time precisa?', 'atlas', 'Educativo'),
    ('a2', 'sinais-do-clima', 'O clima do seu time está pior do que parece?', 'atlas', 'Conteúdo'),
    ('a3', 'nr1-risco-psicossocial', 'NR-1: seu RH já mede risco psicossocial?', 'atlas', 'Educativo'),
    ('a4', 'trinta-reais', 'Ouvir o seu time custa R$ 30 por pessoa', 'atlas', 'Comercial'),
]
for cod, slug, titulo, produto, editoria in NOWDAYS:
    add(dict(id=f'serie-{cod}', titulo=titulo, produto=produto, editoria=editoria, formato='Carrossel',
             pasta=S + 'serie-nowdays', telas=[S + f'serie-nowdays/out/{cod}-{slug}/tela-*.jpg'], medida='4:5',
             legenda=_sec('serie-nowdays/legendas.md', f'## {cod} ·'), serie='Série editorial (pegada @nowdays)'))

# ── Sales Coach ───────────────────────────────────────────────────────────
add(dict(id='ponto-cego', titulo='O ponto cego dos gestores de vendas', produto='sales-coach', editoria='Conteúdo', formato='Carrossel',
         pasta=S + 'carrossel-ponto-cego', telas=[S + 'carrossel-ponto-cego/out/carrossel/card-*.jpg'], medida='4:5 · 11 telas',
         legenda=_arq('carrossel-ponto-cego/legenda.md')))
add(dict(id='sc-comparativo', titulo='Sales Coach x outros sistemas', produto='sales-coach', editoria='Comercial', formato='Carrossel',
         pasta=S + 'carrossel-sc-comparativo', telas=[S + 'carrossel-sc-comparativo/out/sc-comparativo-*.jpg'], medida='4:5 · 8 telas',
         legenda=_arq('carrossel-sc-comparativo/legenda.md')))
add(dict(id='delegue-carrossel', titulo='412 reuniões. Quantas você ouviu? (carrossel do anúncio)', produto='sales-coach', editoria='Comercial',
         formato='Carrossel', pasta=S + 'post-salescoach-delegue', telas=[S + 'post-salescoach-delegue/out/carrossel/card-*.jpg'],
         medida='4:5 · 11 telas', legenda=_sec('post-salescoach-delegue/legenda.md', '# Legenda · carrossel')))
add(dict(id='delegue-post', titulo='Seu time vende. O Sales Coach faz o resto.', produto='sales-coach', editoria='Comercial', formato='Post',
         pasta=S + 'post-salescoach-delegue', telas=[S + 'post-salescoach-delegue/out/post-*.jpg'], medida='4:5 e 1:1 · 2 versões',
         legenda=_sec('post-salescoach-delegue/legenda.md', '# Legenda · post'),
         nota='Duas versões (homem e mulher), cada uma em 4:5 e 1:1.'))
add(dict(id='reel-sc-claro', titulo='Reel: E se alguém estivesse ouvindo? (versão clara)', produto='sales-coach', editoria='Produto', formato='Reel',
         pasta=S + 'reel-lancamento-sales-sprint', video=S + 'reel-lancamento-sales-sprint/out/reel-sales-coach-versao-clara-narrado.mp4',
         poster=26.5, medida='9:16 · 1min56 · narrado', legenda=_arq('reel-lancamento-sales-sprint/legenda-reel.md'),
         nota='Também há a versão só com trilha: out/reel-sales-coach-versao-clara.mp4.'))
add(dict(id='lancamento-sales-sprint', titulo='Lançamento do Sales Coach no Sales Sprint', produto='sales-coach', editoria='Institucional',
         formato='Vídeo', pasta=S + 'reel-lancamento-sales-sprint', video=S + 'reel-lancamento-sales-sprint/out/lancamento-sales-coach-sales-sprint-narrado.mp4',
         poster=20, medida='16:9 · 1min30 · narrado',
         nota='Vídeo para o telão do evento, sem legenda de post. Versões: sem narração e para locução (out/).'))
add(dict(id='lancamento-claro', titulo='Lançamento do Sales Coach (versão clara narrada)', produto='sales-coach', editoria='Produto', formato='Vídeo',
         pasta=S + 'reel-lancamento-sales-sprint', video=S + 'reel-lancamento-sales-sprint/out/lancamento-sales-coach-versao-clara-narrado.mp4',
         poster=26, medida='16:9 · 2min04 · narrado', nota='Versão horizontal, base do reel claro. Sem legenda de post registrada.'))
add(dict(id='reel-sc-walkthrough', titulo='Reel: o Sales Coach por dentro', produto='sales-coach', editoria='Produto', formato='Reel',
         pasta=S + 'reel-salescoach', video='site-nexa-v2/assets/media/sales-coach.mp4', poster=19, medida='9:16 · 44,5s',
         legenda=_arq('reel-salescoach/legenda.md')))
add(dict(id='reel-sc-cards', titulo='Reel: do Google Agenda ao CRM (cards)', produto='sales-coach', editoria='Produto', formato='Reel',
         pasta=S + 'reel-salescoach-cards', video=S + 'reel-salescoach-cards/out/reel-sales-coach.mp4', poster=27, medida='9:16 · 53s',
         legenda=_arq('reel-salescoach-cards/legenda.md')))
add(dict(id='reel-sc-filme', titulo='Reel: a call de R$ 184 mil', produto='sales-coach', editoria='Produto', formato='Reel',
         pasta=S + 'reel-sc-filme', video=S + 'reel-sc-filme/out/reel-sales-coach-filme.mp4', poster=32, medida='9:16 · 60s',
         legenda=_sec('reel-sc-filme/legenda.md', '## Instagram'),
         nota='A mesma call contada duas vezes, sem e com o Sales Coach, com rebobinada e clímax no "Fechado". História ilustrativa; fotos do Unsplash.'))
add(dict(id='video-sc-light', titulo='Sales Coach em 22 segundos (light)', produto='sales-coach', editoria='Produto', formato='Vídeo',
         pasta=S + 'reel-salescoach-light', video=S + 'reel-salescoach-light/out/video-sales-coach-light.mp4', poster=8, medida='16:9 · 22s',
         legenda=_arq('reel-salescoach-light/legenda.md')))
add(dict(id='sc-40-por-cento', titulo='Seu time só vende 40% do tempo', produto='sales-coach', editoria='Conteúdo', formato='Carrossel',
         pasta=S + 'post-sc-40-por-cento', telas=[S + 'post-sc-40-por-cento/out/post-*.jpg'], medida='4:5 · 3 telas',
         legenda=_sec('post-sc-40-por-cento/legenda.md', '## Instagram'),
         nota='Foto enviada pela Talita, com a tela do monitor trocada para "ATUALIZAR CRM". A tela 2 explica o dado (Salesforce, State of Sales 2026: 4.050 profissionais, 22 países). A tela 3 chama para o Sales Coach, com uma captura real do produto no visual novo.'))
add(dict(id='post-coach', titulo='Um coach de vendas em cada reunião', produto='sales-coach', editoria='Comercial', formato='Post',
         pasta=S + 'feed-salescoach', telas=[S + 'feed-salescoach/saida/post-coach.jpg'], medida='4:5',
         legenda=_sec('feed-salescoach/legendas.md', '## Post "Um coach')))
add(dict(id='post-guia-objecoes', titulo='Guia das objeções em vendas B2B', produto='sales-coach', editoria='Educativo', formato='Post',
         pasta=S + 'feed-salescoach', telas=[S + 'feed-salescoach/saida/post-guia-objecoes.jpg'], medida='4:5',
         legenda=_sec('feed-salescoach/legendas.md', '## Post "Guia'),
         nota='O post promete o guia com 12 objeções a quem comentar GUIA: o material precisa estar pronto antes de publicar.'))
add(dict(id='anuncio-sc-feed', titulo='Seu time merece um coach em cada reunião (feed)', produto='sales-coach', editoria='Comercial', formato='Post',
         pasta=S + 'story-anuncio', telas=[S + 'story-anuncio/out/feed-sales-coach.jpg'], medida='4:5',
         legenda=_sec('story-anuncio/legendas.md', '### Feed · `feed-sales-coach.jpg`')))
add(dict(id='anuncio-sc-story', titulo='Um coach de vendas em cada reunião (anúncio)', produto='sales-coach', editoria='Comercial', formato='Anúncio',
         pasta=S + 'story-anuncio', telas=[S + 'story-anuncio/out/story-sales-coach.jpg'], medida='9:16',
         legenda=_sec('story-anuncio/legendas.md', '### Anúncio (Stories e feed)', 1)))
add(dict(id='form-leads-sc', titulo='Formulário de leads do Sales Coach', produto='sales-coach', editoria='Comercial', formato='Anúncio',
         pasta=S + 'form-leads-salescoach', telas=[S + 'form-leads-salescoach/out/*.jpg', S + 'form-leads-salescoach/out/*.png'],
         nota='Imagens do formulário de cadastro (anúncio de geração de leads). Sem legenda registrada.'))
add(dict(id='chrome-web-store', titulo='Sales Coach na Chrome Web Store', produto='sales-coach', editoria='Produto', formato='Loja',
         pasta=S + 'chrome-web-store', telas=[S + 'chrome-web-store/saida/sales-coach-loja-*.jpg'], medida='1280×800 · 5 telas',
         nota='Imagens da página da extensão na loja do Chrome.'))

# Instagram da NEXA: 42 posts do Sales Coach (social/instagram-nexa)
SERIES = [(1, 5, 'Produto', 'Série desdobrada'), (6, 10, 'Conteúdo', 'Série manchete'), (11, 20, 'Produto', 'Série tela'),
          (21, 33, 'Dados', 'Série dados'), (34, 40, 'Conteúdo', 'Série argumento'), (41, 41, 'Produto', 'Série conversa'),
          (42, 42, 'Institucional', 'Série animada')]
COMERCIAIS = {5, 10}
_pasta = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), S + 'instagram-nexa/jpg/posts')
_leg = open(os.path.join(os.path.dirname(_pasta), '..', 'legendas.md'), encoding='utf-8').read()
for arq in sorted(os.listdir(_pasta)):
    m = re.match(r'(\d\d)-(.+)\.jpg$', arq)
    if not m:
        continue
    n = int(m.group(1))
    ed, serie = next((e, s) for a, b, e, s in SERIES if a <= n <= b)
    cab = re.search(rf'^### {n:02d} · `[^`]+`(?: — (.+))?$', _leg, re.M)
    sub = cab.group(1) if cab and cab.group(1) else ''
    titulo = m.group(2).replace('-', ' ')
    titulo = titulo[0].upper() + titulo[1:]
    add(dict(id=f'insta-{n:02d}', titulo=f'{n:02d} · {titulo}', produto='sales-coach',
             editoria='Comercial' if n in COMERCIAIS else ed, formato='Post', pasta=S + 'instagram-nexa',
             telas=[S + f'instagram-nexa/jpg/posts/{arq}'], medida='4:5' + (f' · {sub}' if sub else ''),
             legenda=_sec('instagram-nexa/legendas.md', f'### {n:02d} ·'), serie=f'Instagram NEXA · {serie}'))

DESTAQUES = [('d1', 'c1-como-funciona', 'Como funciona', 1), ('d2', 'c2-na-pratica', 'Na prática', 2), ('d3', 'c3-integracoes', 'Integrações', 3),
             ('d4', 'c4-planos', 'Planos', 4), ('d5', 'c5-assistente', 'Assistente', 5), ('d6', 'c6-analise', 'Análise', 6)]
for d, capa, nome, k in DESTAQUES:
    add(dict(id=f'destaque-{d}', titulo=f'Destaque · {nome}', produto='sales-coach', editoria='Comercial' if d == 'd4' else 'Produto',
             formato='Destaque', pasta=S + 'instagram-nexa/destaques', capa=S + f'instagram-nexa/jpg/capas/{capa}.jpg',
             telas=[S + f'instagram-nexa/jpg/stories/{d}-*.jpg'], medida='9:16 · 6 stories', serie='Destaques do perfil',
             texto=_sec('instagram-nexa/destaques/roteiro.md', f'## {k} · {nome}')))

add(dict(id='noticia-itau-neospace', titulo='Notícia: Itaú compra a NeoSpace por R$ 2,9 bi', produto='nexa', editoria='Notícias', formato='Carrossel',
         pasta=S + 'serie-frases-cena', telas=[S + 'serie-frases-cena/out/itau-neospace/*.jpg'], medida='4:5 · 9 telas',
         legenda=_arq('serie-frases-cena/legenda-itau-neospace.md'),
         nota='Imagens geradas por IA (ative o rótulo). Logo do Itaú oficial, aplicado em montagem/nx-n1.html.'))
add(dict(id='sc-robo-extensao', titulo='Robô e extensão: quem anota não escuta', produto='sales-coach', editoria='Produto', formato='Carrossel',
         pasta=S + 'serie-frases-cena', telas=[S + 'serie-frases-cena/out/robo-extensao/*.jpg'], medida='4:5 · 8 telas',
         legenda=_arq('serie-frases-cena/legenda-robo-extensao.md'),
         nota='Cenas e pessoas geradas por IA (ative o rótulo). Telas reais do app e da extensão, com dados de demonstração.'))
add(dict(id='sc-frase-pergunta', titulo='Frase: toda venda começa numa boa pergunta.', produto='sales-coach', editoria='Conteúdo', formato='Post',
         pasta=S + 'post-frase-sc-blur', telas=[S + 'post-frase-sc-blur/out/sc-frase-pergunta.jpg'], medida='4:5 · 1 tela', serie='Silhueta em movimento',
         legenda=_sec('post-frase-sc-blur/legenda.md', '## Versão 1'),
         nota='Foto gerada por IA (ative o rótulo).'))
add(dict(id='sc-frase-escuta', titulo='Frase: quem escuta melhor, vende melhor.', produto='sales-coach', editoria='Conteúdo', formato='Post',
         pasta=S + 'post-frase-sc-blur', telas=[S + 'post-frase-sc-blur/out/sc-frase-escuta.jpg'], medida='4:5 · 1 tela', serie='Silhueta em movimento',
         legenda=_sec('post-frase-sc-blur/legenda.md', '## Versão 2'),
         nota='Foto gerada por IA (ative o rótulo).'))
add(dict(id='sc-estagios', titulo='Time comercial em 3 estágios', produto='sales-coach', editoria='Conteúdo', formato='Post',
         pasta=S + 'post-sc-estagios', telas=[S + 'post-sc-estagios/out/sc-estagios.jpg'], medida='4:5 · 1 tela',
         legenda=_arq('post-sc-estagios/legenda.md')))
# ── Atlas ─────────────────────────────────────────────────────────────────
add(dict(id='atlas-fofos', titulo='Verdades duras sobre RH com imagens fofas', produto='atlas', editoria='Conteúdo', formato='Carrossel',
         pasta=S + 'carrossel-atlas-fofos', telas=[S + 'carrossel-atlas-fofos/out/carrossel/card-*.jpg'], medida='4:5 · 8 telas',
         legenda=_arq('carrossel-atlas-fofos/legenda.md')))
add(dict(id='atlas-verdades', titulo='Verdades que o RH precisa ouvir', produto='atlas', editoria='Conteúdo', formato='Carrossel',
         pasta=S + 'carrossel-atlas-verdades', telas=[S + 'carrossel-atlas-verdades/out/atlas-verdades-*.jpg'], medida='4:5 · 7 telas',
         legenda=_arq('carrossel-atlas-verdades/legenda.md')))
add(dict(id='atlas-saude-mental', titulo='Saúde mental passou o câncer (NR-1 e riscos psicossociais)', produto='atlas', editoria='Educativo', formato='Carrossel',
         pasta=S + 'carrossel-atlas-saude-mental', telas=[S + 'carrossel-atlas-saude-mental/out/atlas-saude-mental-*.jpg'], medida='4:5 · 8 telas',
         legenda=_arq('carrossel-atlas-saude-mental/legenda.md'),
         nota='Fontes no rodapé de cada tela e no README da pasta (Ipsos 2026, Previdência Social 2025, NR-1).'))
add(dict(id='atlas-saude-mental-v2', titulo='Saúde mental passou o câncer (estilo Ponto cego)', produto='atlas', editoria='Educativo', formato='Carrossel',
         pasta=S + 'carrossel-atlas-saude-mental-v2', telas=[S + 'carrossel-atlas-saude-mental-v2/out/carrossel/card-*.jpg'], medida='4:5 · 10 telas',
         legenda=_arq('carrossel-atlas-saude-mental-v2/legenda.md'),
         nota='Pessoas geradas por IA: ative o rótulo "Conteúdo feito com IA" ao publicar. Fontes no rodapé dos cards e no README.'))
add(dict(id='reel-atlas-pulso', titulo='Reel: Como sua equipe está, de verdade? (NR-1)', produto='atlas', editoria='Educativo', formato='Reel',
         pasta=S + 'reel-atlas', video=S + 'reel-atlas/out/reel-atlas-clima-pulso.mp4', poster=2, medida='9:16 · 40s',
         legenda=_arq('reel-atlas/legenda.md'), nota='Pessoas geradas por IA: ative o rótulo "Conteúdo feito com IA" ao publicar.'))
add(dict(id='reel-atlas-clima', titulo='Reel: o Atlas Clima por dentro', produto='atlas', editoria='Produto', formato='Reel',
         pasta=S + 'reel-atlas-clima', video='site-nexa-v2/assets/media/atlas-clima.mp4', poster=22, medida='9:16 · 44,5s',
         legenda=_arq('reel-atlas-clima/legenda.md')))
add(dict(id='reel-atlas-360', titulo='Reel: o Atlas 360 por dentro', produto='atlas', editoria='Produto', formato='Reel',
         pasta=S + 'reel-atlas-360', video='site-nexa-v2/assets/media/atlas-360.mp4', poster=20, medida='9:16 · 41s',
         legenda=_arq('reel-atlas-360/legenda.md')))
add(dict(id='anuncio-atlas-feed', titulo='Sua empresa merece ouvir o time de verdade (feed)', produto='atlas', editoria='Comercial', formato='Post',
         pasta=S + 'story-anuncio', telas=[S + 'story-anuncio/out/feed-atlas.jpg'], medida='4:5',
         legenda=_sec('story-anuncio/legendas.md', '### Feed · `feed-atlas.jpg`')))
add(dict(id='anuncio-atlas-story', titulo='Clima e feedback 360 em uma só plataforma (anúncio)', produto='atlas', editoria='Comercial',
         formato='Anúncio', pasta=S + 'story-anuncio', telas=[S + 'story-anuncio/out/story-atlas.jpg'], medida='9:16',
         legenda=_sec('story-anuncio/legendas.md', '### Anúncio (Stories e feed)', 2)))
for d, capa, nome, k in [('d7', 'c7-atlas-clima', 'Atlas Clima', 7), ('d8', 'c8-atlas-360', 'Atlas 360', 8)]:
    add(dict(id=f'destaque-{d}', titulo=f'Destaque · {nome}', produto='atlas', editoria='Produto', formato='Destaque',
             pasta=S + 'instagram-nexa/destaques', capa=S + f'instagram-nexa/jpg/capas/{capa}.jpg',
             telas=[S + f'instagram-nexa/jpg/stories/{d}-*.jpg'], medida='9:16 · 6 stories', serie='Destaques do perfil',
             texto=_sec('instagram-nexa/destaques/roteiro.md', f'## {k} · {nome}')))

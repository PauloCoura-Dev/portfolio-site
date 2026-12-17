#!/usr/bin/env python3
"""Gera todas as páginas do site a partir de tools/partes/ e da lista PROJETOS.
Uso (na raiz do repositório): python3 tools/gerar_site.py
Para ver o resultado: python3 -m http.server 8000 e abrir http://localhost:8000"""
import html, os, urllib.parse

SITE = "https://www.paulocoura.com.br/"
WA = "https://wa.me/5527995307532?text="
GH = "https://github.com/PauloCoura-Dev/"
MSG_ORC = "Ol%C3%A1%2C%20Paulo!%20Vi%20seu%20portf%C3%B3lio%20e%20quero%20pedir%20um%20or%C3%A7amento."
MSG_OI = "Ol%C3%A1%2C%20Paulo!%20Vim%20pelo%20seu%20site%20e%20quero%20conversar."

PROJETOS = [
 dict(slug="sapiens", nome="SAPIENS", selo="", tags=["Gestão", "Painel", "Responsivo"],
  resumo="Sistema web para gestão de cadastros e pagamentos de pesquisadores bolsistas, com painel, filtros e exportação.",
  desafio="Acompanhar dezenas de pesquisadores bolsistas significa lidar com muitos dados pessoais, documentos e datas de pagamento. Em planilhas e e-mails, isso se perde com facilidade.",
  solucao="Um sistema em que o próprio bolsista preenche o cadastro em etapas, pelo computador ou pelo celular, e a equipe acompanha tudo em uma listagem única, com busca, filtros e exportação.",
  itens=[("Cadastro em etapas", "Onze passos guiados, com rascunho salvo automaticamente."),
         ("Busca e filtros", "Pesquisa por nome ou CPF e filtros que se combinam."),
         ("Ferramentas da tabela", "Seleção em lote, exportação e escolha de colunas."),
         ("Calendário de pagamentos", "Datas de ingresso, relatórios e pagamentos em um só lugar."),
         ("Dados protegidos", "CPF mascarado na listagem e fora do perfil."),
         ("Feito para o celular", "Todas as telas se adaptam a telas pequenas.")],
  telas=[("sapiens-desktop", "Listagem de bolsistas com busca e filtros"), ("sapiens-tabela", "Tabela com paginação e ferramentas"),
         ("sapiens-formulario", "Cadastro em etapas"), ("sapiens-painel", "Painel inicial com calendário de pagamentos")],
  celulares=[("sapiens-mobile", "Listagem no celular"), ("sapiens-tabela-mobile", "Tabela no celular"), ("sapiens-formulario-mobile", "Cadastro no celular")],
  nota="As telas usam dados fictícios.", links=[]),
 dict(slug="barbearia-vila-navalha", nome="Barbearia Vila Navalha", selo="Demonstração", tags=["Site", "Agendamento", "Responsivo"],
  resumo="Site de exemplo para um negócio fictício, com agendamento online que funciona: serviço, barbeiro, dia e horário.",
  desafio="Quem marca horário por mensagem perde tempo respondendo um cliente por vez, e o cliente desiste quando a resposta demora.",
  solucao="Um site em que o cliente escolhe o serviço, o profissional e o horário em menos de um minuto, vê o que está livre e recebe a confirmação na hora.",
  itens=[("Agendamento em 4 passos", "Serviço, barbeiro, dia e horário, depois os dados."),
         ("Horários reais", "O que já foi marcado aparece como ocupado."),
         ("Confirmação com código", "O cliente vê o resumo e pode cancelar."),
         ("Tabela de preços e equipe", "Tudo o que o cliente precisa antes de marcar."),
         ("Identidade própria", "Cores, letras e detalhes pensados para o negócio."),
         ("Feito para o celular", "É onde a maioria dos clientes agenda.")],
  telas=[("barbearia-full", "Página completa")],
  celulares=[("barbearia-mobile", "Escolha do dia e do horário"), ("barbearia-confirmacao-mobile", "Confirmação do agendamento")],
  nota="Negócio, preços e endereço são fictícios. Os agendamentos ficam só no navegador de quem testa.",
  links=[("Ver funcionando", "/demos/barbearia/")]),
 dict(slug="camaleo-desk", nome="Camaleo Desk", selo="Em desenvolvimento", tags=["Chamados", "SLA", "Equipes"],
  resumo="Sistema de chamados com prazos (SLA), filtros por equipe e painel de acompanhamento.",
  desafio="Quando os pedidos de suporte chegam por vários canais, é difícil saber quem está cuidando de quê e quais estão perto de estourar o prazo.",
  solucao="Uma central única de chamados, com prioridade, responsável e prazo em cada um, e um painel que mostra o que está em aberto e o que precisa de atenção.",
  itens=[("Chamados organizados", "Número, assunto, prioridade, status e responsável."),
         ("Prazos (SLA)", "Indica o que está no prazo, pausado, perto de vencer ou violado."),
         ("Filtros", "Por categoria e por equipe."),
         ("Painel", "Totais em aberto e situação dos prazos no período."),
         ("Acompanhamento ao vivo", "Indicador de atualização e notificações.")],
  telas=[("camaleo-full", "Lista de chamados"), ("camaleo-painel", "Painel com a situação dos prazos")], celulares=[],
  nota="Projeto em desenvolvimento. As telas usam dados fictícios.", links=[("Ver no GitHub", GH + "camaleo-desk")]),
 dict(slug="sheetmind", nome="SheetMind", selo="", tags=["Planilhas", "Gráficos", "PDF"],
  resumo="Envie uma planilha e receba insights, gráficos e a qualidade dos dados, com exportação em PDF.",
  desafio="Planilhas guardam informação valiosa, mas transformar linhas e colunas em respostas exige tempo e conhecimento de fórmulas e gráficos.",
  solucao="A pessoa envia o arquivo e recebe um relatório pronto: os pontos de atenção, os gráficos que fazem sentido para aqueles dados e uma nota de qualidade.",
  itens=[("Insights automáticos", "Aponta valores em branco e linhas duplicadas."),
         ("Gráficos prontos", "Evolução no tempo, distribuições e relações entre colunas."),
         ("Nota de qualidade", "Pontuação de 0 a 100 com sugestões de correção."),
         ("Exportação em PDF", "Relatório pronto para compartilhar.")],
  telas=[("sheetmind-full", "Relatório gerado a partir de uma planilha")], celulares=[],
  nota="As telas usam uma planilha fictícia.", links=[("Ver no GitHub", GH + "sheetmind")]),
 dict(slug="teste-meu-patrimonio", nome="Teste Meu Patrimônio", selo="", tags=["Mercado", "Mapa de calor", "Notícias"],
  resumo="Mapa de calor da B3 com cotações e notícias por ação, num painel só.",
  desafio="Acompanhar a bolsa costuma exigir várias abas abertas: uma para as cotações, outra para as notícias de cada empresa.",
  solucao="Um painel único com o mapa de calor das ações da B3 por setor e, ao lado, as notícias da ação selecionada.",
  itens=[("Mapa de calor por setor", "Tamanho e cor mostram o peso e a variação de cada ação."),
         ("Notícias por ação", "Clique em um papel e veja as manchetes mais recentes."),
         ("Transparência dos dados", "Mostra o horário dos dados e avisa quando uma fonte falha."),
         ("Visual de terminal", "Tema escuro, pensado para leitura rápida.")],
  telas=[("patrimonio-desktop", "Mapa de calor e notícias")], celulares=[],
  nota="Projeto de estudo. Não é recomendação de investimento.", links=[("Ver no GitHub", GH + "teste-meu-patrimonio")]),
]

e = html.escape
parte = lambda nome: open(f"tools/partes/{nome}").read().strip()
ICO = parte("whatsapp.svg")
MENU = [("Sobre", "/sobre/"), ("Serviços", "/servicos/"), ("Portfólio", "/portfolio/"), ("Contato", "/contato/")]
REDES = [("@paulocoura_dev", "https://instagram.com/paulocoura_dev"), ("GitHub", "https://github.com/PauloCoura-Dev"),
         ("LinkedIn", "https://www.linkedin.com/in/paulo-coura-barbosa/")]


def layout(caminho, titulo, desc, corpo, atual="", ld=(), tipo="website", msg=MSG_ORC, cta=True):
    url = SITE + caminho
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == atual else ""}>{t}</a>' for t, h in MENU)
    lds = "".join(f'<script type="application/ld+json">{x}</script>\n' for x in ld)
    bloco = parte("cta.html") if cta else ""
    redes = "".join(f'<a href="{h}" target="_blank" rel="noopener">{t}</a>' for t, h in REDES)
    return f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#1B1F3B">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{tipo}">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Paulo Coura">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
{lds}<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/SpaceGrotesk-700.ttf" as="font" type="font/ttf" crossorigin>
<link rel="stylesheet" href="/styles.css">
<script>document.documentElement.classList.add("js")</script>
<script src="/script.js" defer></script></head>
<body>
<div class="bg" aria-hidden="true"><i class="orb a"></i><i class="orb b"></i><i class="orb c"></i></div>
<div class="progress" aria-hidden="true"></div>
<header><div class="wrap"><a class="logo" href="/" aria-label="Paulo Coura, página inicial"><b>&lt;/&gt;</b> <span>paulocoura_dev</span></a>
<nav aria-label="Principal">{nav}</nav></div></header>
<main id="top">
{corpo}
{f'<section class="tight"><div class="wrap">{bloco}</div></section>' if cta else ''}
</main>
<footer><div class="wrap">
<div class="foot-top"><a class="logo" href="/"><b>&lt;/&gt;</b> paulocoura_dev</a><div class="foot-nav">{nav}</div><div class="foot-nav">{redes}</div></div>
<div class="foot"><span>© 2026 Paulo Coura · Grande Vitória, ES</span><a href="#top">Voltar ao topo ↑</a></div>
</div><div class="ghost-sym" aria-hidden="true">&lt;/&gt;</div></footer>
<a class="fab" href="{WA}{msg}" target="_blank" rel="noopener" aria-label="Pedir orçamento no WhatsApp">{ICO}</a>
</body></html>
'''


def topo(tag, titulo, lead=""):
    """Cabeçalho de página interna."""
    return f'<section class="phero"><div class="wrap"><p class="tag">// {tag}</p><h1>{titulo}</h1>{f"<p class=pitch>{lead}</p>" if lead else ""}</div></section>'


def secao(conteudo, classe="tight", wrap="wrap"):
    return f'<section class="{classe}"><div class="{wrap}">\n{conteudo}\n</div></section>'


def sem_titulo(trecho):
    """Remove a etiqueta, o h2 e a linha de apoio de uma parte (a página já tem o próprio título)."""
    import re
    trecho = re.sub(r'<p class="tag rv">.*?</p>', "", trecho, count=1)
    trecho = re.sub(r'<h2 class="rv">.*?</h2>', "", trecho, count=1, flags=re.S)
    return re.sub(r'<p class="lead rv">.*?</p>', "", trecho, count=1)


def escreve(caminho, conteudo):
    pasta = caminho.rstrip("/")
    if pasta:
        os.makedirs(pasta, exist_ok=True)
    open(os.path.join(pasta, "index.html"), "w").write(conteudo)


cards = [parte(f"proj{i}.html") for i in range(1, len(PROJETOS) + 1)]
mais = lambda texto, href: f'<p class="more rv"><a class="btn ghost" href="{href}">{texto} <span aria-hidden="true">→</span></a></p>'

# Início
escreve("", layout("", "Paulo Coura — Desenvolvedor Full Stack em Vitória, ES",
    "Desenvolvedor full stack freelance na Grande Vitória, ES. Sites e sistemas sob medida em Vitória, Vila Velha, Serra e Cariacica. Peça seu orçamento.",
    "\n".join([parte("hero.html"), parte("marquee.html"),
        secao(parte("servicos.html") + mais("Como funciona e dúvidas", "/servicos/"), classe="", wrap="wrap"),
        secao('<p class="tag rv">// portfólio</p><h2 class="rv">Projetos em <span class="grad">destaque</span></h2><p class="lead rv">Alguns trabalhos e projetos próprios.</p>\n'
              + "\n".join(cards[:3]) + mais("Ver todos os projetos", "/portfolio/"), classe="", wrap="wrap")]),
    ld=[parte("person.json")]))

# Sobre
escreve("sobre/", layout("sobre/", "Sobre — Paulo Coura, desenvolvedor full stack",
    "Conheça Paulo Coura, desenvolvedor full stack na Grande Vitória, ES, que cria sites e sistemas sob medida do início ao fim.",
    topo("sobre mim", 'Prazer, sou o <span class="grad">Paulo</span>') +
    secao('<div class="about-photo rv"><div class="avatar-wrap"><img src="/assets/paulo.webp" alt="Foto de Paulo Coura" width="240" height="240"></div></div>\n'
          + sem_titulo(parte("sobre.html")), wrap="wrap about about-page") +
    secao(parte("processo.html")), atual="/sobre/", msg=MSG_OI))

# Serviços
escreve("servicos/", layout("servicos/", "Serviços — sites e sistemas sob medida | Paulo Coura",
    "Site simples, site com agendamento ou pedidos, sistema sob medida, hospedagem e manutenção. Veja como funciona e tire suas dúvidas.",
    topo("serviços", 'Como posso <span class="grad">ajudar</span>', "Do site simples ao sistema completo.") +
    secao(sem_titulo(parte("servicos.html"))) + secao(parte("processo.html")) + secao(parte("duvidas.html"), wrap="wrap narrow"),
    atual="/servicos/", ld=[parte("faq.json")]))

# Portfólio
escreve("portfolio/", layout("portfolio/", "Portfólio — projetos de Paulo Coura",
    "Sistemas e sites criados por Paulo Coura: SAPIENS, Barbearia Vila Navalha, Camaleo Desk, SheetMind e Teste Meu Patrimônio.",
    topo("portfólio", 'Meus <span class="grad">projetos</span>', "Toque em um projeto para ver os detalhes e as telas.") +
    secao("\n".join(cards)), atual="/portfolio/"))

# Contato
botoes = f'<a class="btn" href="{WA}{MSG_OI}" target="_blank" rel="noopener">{ICO} WhatsApp (27) 99530-7532</a>' + "".join(
    f'<a class="btn ghost" href="{h}" target="_blank" rel="noopener">{t}</a>' for t, h in REDES)
escreve("contato/", layout("contato/", "Contato — Paulo Coura",
    "Fale com Paulo Coura pelo WhatsApp (27) 99530-7532, Instagram, GitHub ou LinkedIn e peça seu orçamento.",
    topo("contato", 'Vamos <span class="grad">conversar?</span>', "O jeito mais rápido é pelo WhatsApp. Conte sua ideia e eu respondo com os próximos passos.") +
    secao(f'<div class="links rv">{botoes}</div>\n<ul class="stats contact-info"><li class="card rv"><b>Grande Vitória, ES</b><span>Vitória, Vila Velha, Serra, Cariacica e região</span></li>'
          '<li class="card rv" style="--d:.08s"><b>Orçamento pelo WhatsApp</b><span>conte o que precisa e receba uma proposta</span></li></ul>'
          + mais("Ver perguntas frequentes", "/servicos/#duvidas")),
    atual="/contato/", msg=MSG_OI, cta=False))


def projeto(i, p):
    ant, prox = PROJETOS[i - 1], PROJETOS[(i + 1) % len(PROJETOS)]
    msg = urllib.parse.quote(f"Olá, Paulo! Vi o projeto {p['nome']} no seu portfólio e quero algo parecido.")
    selo = f' <span class="badge">{p["selo"]}</span>' if p["selo"] else ""
    tags = "".join(f"<li>{t}</li>" for t in p["tags"])
    links = "".join(f'<a class="btn ghost" href="{h}" target="_blank" rel="noopener">{t}</a>' for t, h in p["links"])
    itens = "".join(f'<li class="card rv" style="--d:{k * .06:.2f}s"><h3>{a}</h3><p>{b}</p></li>\n' for k, (a, b) in enumerate(p["itens"]))
    telas = "".join(f'<figure class="shot rv"><a href="/assets/screens/{f}.webp" target="_blank" rel="noopener"><div class="chrome"><i></i><i></i><i></i></div><img src="/assets/screens/{f}.webp" alt="{e(c)} — {e(p["nome"])}" loading="lazy"></a><figcaption>{c}</figcaption></figure>\n' for f, c in p["telas"])
    cel = ""
    if p["celulares"]:
        cel = '<div class="phones">' + "".join(f'<figure class="rv" style="--d:{k * .08:.2f}s"><div class="handset"><img src="/assets/screens/{f}.webp" alt="{e(c)} — {e(p["nome"])}" loading="lazy"></div><figcaption>{c}</figcaption></figure>\n' for k, (f, c) in enumerate(p["celulares"])) + "</div>"
    corpo = f'''<section class="phero"><div class="wrap">
<a class="crumb" href="/portfolio/"><span aria-hidden="true">←</span> Todos os projetos</a>
<p class="tag">// projeto 0{i + 1} / 0{len(PROJETOS)}</p>
<h1>{p['nome']}{selo}</h1>
<p class="pitch">{p['resumo']}</p>
<ul class="tags">{tags}</ul>
<div class="actions"><a class="btn" href="{WA}{msg}" target="_blank" rel="noopener">{ICO} Quero algo parecido</a>{links}</div>
</div></section>
<section class="tight"><div class="wrap duo">
<div class="card rv"><p class="tag">// o desafio</p><p>{p['desafio']}</p></div>
<div class="card rv" style="--d:.08s"><p class="tag">// a solução</p><p>{p['solucao']}</p></div>
</div></section>
<section class="tight"><div class="wrap">
<p class="tag rv">// o que tem</p><h2 class="rv">Principais <span class="grad">recursos</span></h2>
<ul class="feats">{itens}</ul>
</div></section>
<section class="tight"><div class="wrap">
<p class="tag rv">// telas</p><h2 class="rv">Como <span class="grad">ficou</span></h2><p class="lead rv">{p['nota']} Toque em uma tela para ampliar.</p>
<div class="shots">{telas}</div>
{cel}
<div class="cta rv"><h3>Quer algo parecido?</h3><p>Conte sua ideia e receba uma proposta.</p><a class="btn" href="{WA}{msg}" target="_blank" rel="noopener">{ICO} Pedir orçamento no WhatsApp</a></div>
<nav class="pager" aria-label="Outros projetos"><a href="/projetos/{ant['slug']}/"><small>← Anterior</small>{ant['nome']}</a><a href="/projetos/{prox['slug']}/"><small>Próximo →</small>{prox['nome']}</a></nav>
</div></section>'''
    return layout(f"projetos/{p['slug']}/", f"{p['nome']} — projeto de Paulo Coura", p["resumo"], corpo,
                  atual="/portfolio/", tipo="article", msg=msg, cta=False)


for i, p in enumerate(PROJETOS):
    escreve(f"projetos/{p['slug']}/", projeto(i, p))

urls = [SITE] + [SITE + c for c in ("sobre/", "servicos/", "portfolio/", "contato/")] + [f"{SITE}projetos/{p['slug']}/" for p in PROJETOS]
open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>\n")
print("ok:", len(urls), "páginas")

#!/usr/bin/env python3
"""Gera as páginas de detalhe em projetos/<slug>/index.html e o sitemap.xml.
Uso: python3 tools/gerar_projetos.py (na raiz do repositório)."""
import html, os, re, urllib.parse

SITE = "https://www.paulocoura.com.br/"
WA = "https://wa.me/5527995307532?text="
GH = "https://github.com/PauloCoura-Dev/"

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
  links=[("Ver funcionando", "../../demos/barbearia/")]),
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

ICO = re.search(r'<svg viewBox="0 0 24 24" aria-hidden="true">.*?</svg>', open("index.html").read(), re.S).group(0)
e = html.escape


def pagina(i, p):
    ant, prox = PROJETOS[i - 1], PROJETOS[(i + 1) % len(PROJETOS)]
    url = f"{SITE}projetos/{p['slug']}/"
    titulo = f"{p['nome']} — projeto de Paulo Coura"
    msg = urllib.parse.quote(f"Olá, Paulo! Vi o projeto {p['nome']} no seu portfólio e quero algo parecido.")
    selo = f' <span class="badge">{p["selo"]}</span>' if p["selo"] else ""
    tags = "".join(f"<li>{t}</li>" for t in p["tags"])
    links = "".join(f'<a class="btn ghost" href="{h}" target="_blank" rel="noopener">{t}</a>' for t, h in p["links"])
    itens = "".join(f'<li class="card rv" style="--d:{k * .06:.2f}s"><h3>{a}</h3><p>{b}</p></li>\n' for k, (a, b) in enumerate(p["itens"]))
    telas = "".join(f'<figure class="shot rv"><a href="../../assets/screens/{f}.webp" target="_blank" rel="noopener"><div class="chrome"><i></i><i></i><i></i></div><img src="../../assets/screens/{f}.webp" alt="{e(c)} — {e(p["nome"])}" loading="lazy"></a><figcaption>{c}</figcaption></figure>\n' for f, c in p["telas"])
    cel = ""
    if p["celulares"]:
        cel = '<div class="phones">' + "".join(f'<figure class="rv" style="--d:{k * .08:.2f}s"><div class="handset"><img src="../../assets/screens/{f}.webp" alt="{e(c)} — {e(p["nome"])}" loading="lazy"></div><figcaption>{c}</figcaption></figure>\n' for k, (f, c) in enumerate(p["celulares"])) + "</div>"
    return f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(p['resumo'])}">
<meta name="theme-color" content="#1B1F3B">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Paulo Coura">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(p['resumo'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../../assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../../styles.css">
<script>document.documentElement.classList.add("js")</script>
<script src="../../script.js" defer></script></head>
<body>
<div class="bg" aria-hidden="true"><i class="orb a"></i><i class="orb b"></i><i class="orb c"></i></div>
<div class="progress" aria-hidden="true"></div>
<header><div class="wrap"><a class="logo" href="../../"><b>&lt;/&gt;</b> <span>paulocoura_dev</span></a>
<nav><a href="../../#servicos">Serviços</a><a href="../../#portfolio">Portfólio</a><a href="../../#contato">Contato</a></nav></div></header>
<main>
<section class="phero"><div class="wrap">
<a class="crumb" href="../../#portfolio"><span aria-hidden="true">←</span> Todos os projetos</a>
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
<nav class="pager" aria-label="Outros projetos"><a href="../{ant['slug']}/"><small>← Anterior</small>{ant['nome']}</a><a href="../{prox['slug']}/"><small>Próximo →</small>{prox['nome']}</a></nav>
</div></section>
</main>
<footer><div class="wrap"><div class="foot"><span>© 2026 Paulo Coura · Grande Vitória, ES</span><a href="../../">Voltar ao início ↑</a></div></div></footer>
<a class="fab" href="{WA}{msg}" target="_blank" rel="noopener" aria-label="Pedir orçamento no WhatsApp">{ICO}</a>
</body></html>
'''


for i, p in enumerate(PROJETOS):
    os.makedirs(f"projetos/{p['slug']}", exist_ok=True)
    open(f"projetos/{p['slug']}/index.html", "w").write(pagina(i, p))

urls = [SITE] + [f"{SITE}projetos/{p['slug']}/" for p in PROJETOS]
open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>\n")
print("ok", len(PROJETOS), "páginas")

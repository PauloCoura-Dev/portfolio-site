# Site pessoal — Paulo Coura

Site estático (HTML + CSS, sem build). Para ver: abra `index.html` no navegador
ou rode `python3 -m http.server 8000` e acesse http://localhost:8000.

## Trocar as telas dos projetos
Em `assets/screens/` ficam `<projeto>-desktop` (16:10) e `<projeto>-mobile` (9:19).
SAPIENS já usa prints reais (.webp, dados fictícios); os demais também (.webp). Para usar prints reais, coloque os .png
ali e troque a extensão nos `<img>` do `index.html`.
Projetos: sapiens, camaleo, sheetmind, patrimonio.

## Hospedagem (Vercel)
Projeto estático, pronto para a Vercel: sem build, sem pasta de saída (raiz do repositório).
`vercel.json` define cache longo para `assets/` e cabeçalhos básicos de segurança.
Ao importar o repositório na Vercel: Framework Preset = **Other**, Build Command e
Output Directory em branco. Domínio: www.paulocoura.com.br (o domínio sem www redireciona para ele).

## Demonstrações
`demos/barbearia/` — site fictício com agendamento online (HTML, CSS e JS puros; os
agendamentos ficam só no navegador, via localStorage). Fica em `/demos/barbearia/`
e está marcado como `noindex`.

## Páginas de projeto
`projetos/<slug>/index.html` são geradas por `python3 tools/gerar_projetos.py`
(textos e telas ficam na lista `PROJETOS` do script). O script também reescreve o `sitemap.xml`.
Depois de editar o script, rode-o e faça commit do resultado.

## Medição de visitas
Vercel Web Analytics (sem cookies). O `script.js` carrega `/_vercel/insights/script.js`
só no site publicado e registra o evento `clique_whatsapp`. Precisa estar ativado no
painel da Vercel (aba Analytics do projeto).

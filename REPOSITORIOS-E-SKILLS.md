# Repositórios e skills dos vídeos de referência

Pacote montado em 17/12/2026 com todos os repositórios e skills que vieram dos
vídeos/Reels enviados até esta data, para usar no Claude Code.

## Como usar no Claude Code

1. Clone este repositório: `git clone https://github.com/alissonibrac/culinaria-lucrativa.git`
2. Abra o Claude Code na pasta do projeto. As skills já estão em `.claude/skills/`
   (99 skills), então o Claude Code reconhece automaticamente.
3. Para atualizar uma skill da fonte original, use os links da tabela abaixo.

## Repositórios de origem

| Repositório | Para que serve | Skills neste pacote |
|---|---|---|
| [21st-dev/skill](https://github.com/21st-dev/skill) | Componentes e design 21st.dev | `21st` |
| [Motionsites-AI/claude-skill](https://github.com/Motionsites-AI/claude-skill) | Sites com design MotionSites | `motionsites-web-builder` |
| [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | Coleção de DESIGN.md de referência | `design-md-references` |
| [anthropics/skills](https://github.com/anthropics/skills) | Skills oficiais da Anthropic | `frontend-design` |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | Skills da Vercel (deploy, diretrizes web) | `deploy-to-vercel`, `web-design-guidelines` |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | Instalador de skills (npx skills) | — |
| [hypit-ai/hypit](https://github.com/hypit-ai/hypit) | Clonar formato de vídeo viral (legendas, cortes, B-roll) | `hypit` |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Qualidade de design, anti cara de IA genérica | `impeccable` |
| [obra/superpowers](https://github.com/obra/superpowers) | Método de trabalho: brainstorm, plano, debug, verificação | `superpowers-brainstorming`, `superpowers-writing-plans`, `superpowers-systematic-debugging`, `superpowers-verification-before-completion` |
| [jakeschincariol/founder-skill](https://github.com/jakeschincariol/founder-skill) | Decisões de founder: oferta, preço, marketing, lançamento, CFO, board | `founder-board`, `founder-cfo`, `founder-launch`, `founder-marketing`, `founder-offer`, `founder-pricing` |
| [blader/napkin](https://github.com/blader/napkin) | Caderno de erros e aprendizados do projeto | `napkin` |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Marketing: CRO, copy, anúncios, e-mail, preço, social | 20 skills `mkt-*` |
| [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | Skills oficiais de animação GSAP | `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-plugins`, `gsap-performance` |

## Skills próprias da Culinária Lucrativa (equipe de agentes)

Também incluídas em `.claude/skills/`, criadas aqui e não vindas de repositório:

- 48 skills `agente-*` (equipe especialista com revisores) + `equipe-culinaria-lucrativa`
- `ux-leis-checkout`, `comandos-imagem-comida`, `leitura-campanha`
- `advertising_external_checkout_event_check`, `social_publishing_generated_video_check`,
  `store_catalog_identity_price_ladder_check`

## Não instalado (decisão registrada)

- Motion Skills (56 skills): fonte não passou na checagem de segurança; reavaliar só
  por fonte oficial verificada, pacote útil, nunca as 56.
- Biblioteca de prompts UGC e plugin Buzzy AI: não comprar; prompt-mestre feito em casa.

## Vídeos de referência enviados

Links dos Reels que originaram este pacote e as referências de formato:

- Bolo no Pote, montagem 3 sabores (@cepejulio): enviado como arquivo em 05/12/2026
- Precificação e conteúdo: página @confeitaria___profissionall (referência escolhida)
- 5 comandos (Luiz Maedre): vídeo enviado em 07/12/2026
- 8 agentes (Natan Sousa): vídeo enviado em 14/12/2026
- Design/deploy (MotionSites, 21st, getdesign, Vercel, frontend-design): vídeos de 14/12/2026
- Hypit (@fabiojaniolima), plugins (@rafa.artificial), kit iniciante (@emanuelchagas.ai),
  ferramentas de vídeo IA/GSAP (@igao.ia), VSL (@tafuri): vídeos de 15/12/2026
- Buzzy AI: https://www.instagram.com/reel/DgKgIUrxjGs/
- UGC realista com prompt-mestre (Eric Peres): https://www.instagram.com/reel/Dg0pObpBLVW/
- Motion design, texto palavra por palavra: https://www.instagram.com/reel/DgYcC5wt-PO/
- Animação por código Three.js (Relatando Histórias): https://www.instagram.com/reel/Dg5xBD3tONJ/
- Outros Reels salvos no trabalho: DLh37S0Rf8L, DXZ4bhoj6C6, DbGfz7tlPg3, DduzQmOMAm6,
  DfIeyeXP93z, Dg5QjK8huye, DgP2NVfR1zh, DgYzzwTyw4P, p/Dg6VMmJMSYv
  (prefixo https://www.instagram.com/reel/)

Os arquivos de vídeo de terceiros não são republicados aqui; ficam os links e o uso
de cada referência. As 7 imagens de exemplo do MotionSites também ficaram de fora
deste envio por serem binárias; estão no repositório de origem.
## ECC — registrado em 22/12/2026 (ainda não instalado)

- [affaan-m/ECC](https://github.com/affaan-m/ECC) — pacote gratuito MIT de agentes,
  skills, hooks, regras e memória para Claude Code/Codex (planejar, testar, revisar
  o próprio trabalho). Origem: Reel @eduaguiar.ai `DhQVIgetE_v` (22/12/2026).
- Instalação oficial, um método só, nunca empilhar: `npx ecc-universal@2.2.3 setup`
  ou, dentro do Claude Code, `/plugin marketplace add https://github.com/affaan-m/ECC`
  + `/plugin install ecc@ecc`. Requer Node.js 18+, Git e Claude Code 2.1+.
- Só fontes oficiais (repo affaan-m/ECC, npm `ecc-universal`/`ecc-agentshield`,
  plugin `ecc@ecc`, ecc.tools); cópias de terceiros podem ter malware.
- Uso: SIPI e Precifica Certo, instalação seletiva, sem duplicar a equipe de
  48 agentes; regras do projeto (CLAUDE.md/skills da casa) vencem as do ECC.
## Nemotron 3 Ultra — registrado em 23/12/2026 (ainda não instalado)

- Modelo aberto da NVIDIA (`nvidia/nemotron-3-ultra-550b-a55b`, 550B/55B ativos,
  contexto até 1M tokens, OpenMDW-1.1) com endpoint gratuito de teste em
  https://build.nvidia.com/nvidia/nemotron-3-ultra-550b-a55b — API compatível
  com OpenAI em `https://integrate.api.nvidia.com/v1`, chave `NVIDIA_API_KEY`.
  Origem: Reel @patrickndf `DhTCUbWiohG` (23/12/2026); não comentar "ULTRA".
- Uso via OpenCode (docs oficiais opencode.ai/docs/providers): conta e chave em
  build.nvidia.com, depois `/connect` → NVIDIA → colar a chave → `/models`.
- Letra miúda: serviço gratuito é trial (teste/avaliação, sem produção) e
  entrada/saída são registradas para melhorar produtos/modelos da NVIDIA.
  Limite de taxa varia por modelo/carga, sem teto diário oficial publicado;
  "50 pedidos/dia" do Reel não confirmado como limite da NVIDIA.
- Regra da casa: reserva para tarefa simples sem sigilo quando o limite apertar;
  nunca SIPI, dado da fábrica, chave ou dado de cliente; não substitui o
  Claude Code. Chave, se um dia criada, só pela usuária e só no terminal dela.
## Playwright MCP — registrado em 23/12/2026 (ainda não instalado)

- [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) — servidor
  MCP oficial da Microsoft que dá um navegador próprio ao Claude Code, separado do
  Chrome da usuária: abrir páginas, clicar, tirar print e conferir site/página/
  checkout como cliente. Origem: pergunta dela em 23/12/2026 (navegador para o
  Claude Code); comando conferido na fonte oficial (`microsoft/playwright`,
  seção Playwright MCP).
- Comando pronto para rodar no PC dela, quando ela decidir:
  `claude mcp add playwright npx @playwright/mcp@latest`
  (requer Node.js; conferir a versão exigida no README oficial na hora de instalar).
- Regras da casa: nunca usar perfil logado com conta da fábrica/SIPI nesse
  navegador; Claude in Chrome (extensão da Anthropic, usa o Chrome logado) não
  ligar no PC da fábrica. Uso: páginas da Culinária Lucrativa, checkout como
  cliente, Precifica Certo e telas do SIPI sem dado real da empresa.
- Nada instalado ainda: registro apenas, instalação é no PC dela, com decisão dela.
## MCP Hotmart oficial — registrado em 23/12/2026 (ainda não instalado)

- Conexão oficial da Hotmart para IA (Central de Ajuda Hotmart, help.hotmart.com,
  artigo "MCP Hotmart"): Claude Desktop, ChatGPT Desktop e outros clientes MCP.
  Consulta vendas, assinaturas, produtos, alunos e comissões; ações como criar
  cupons pedem confirmação antes de executar. Gratuito para produtor.
  Origem: pergunta dela em 23/12/2026 (conexão direta Hotmart–Claude).
- **Não edita visual nem layout de checkout** — personalização de checkout continua
  pelo navegador. Uso para nós: leitura rápida de vendas/produtos no Claude do PC.
- Instalação no PC dela, quando ela decidir: baixar `hotmart.mcpb` da página
  oficial do MCP Hotmart e instalar como extensão no Claude Desktop (Windows
  também precisa de Node.js); chave criada por ela em Ferramentas > Ver todas >
  Credenciais Hotmart > Criar credencial > MCP Hotmart > Claude.
- Regras da casa: chave só na extensão, nunca em chat nem em repositório (chave
  que passar por chat está queimada: revogar e gerar outra); evitar conectores
  de terceiros para Hotmart. Nada criado nem instalado ainda: registro apenas.
## last30days — registrado em 24/12/2026 (ainda não instalado)

- [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) —
  skill `/last30days` que pesquisa qualquer tema nos últimos 30 dias em Reddit,
  X, YouTube, TikTok, Instagram, Hacker News, Polymarket, GitHub e web (15+
  fontes), pesando engajamento real e sintetizando com fontes. MIT, 87.344
  estrelas conferidas em 24/12/2026. Origem: Reel @yannpratali.ai
  DfnCc-AhTPd; registro pela fonte oficial, sem comentar "Viral".
- Instalação oficial no Claude Code, quando ela decidir, um método só:
  `/plugin marketplace add mvanhorn/last30days-skill` e
  `/plugin install last30days` (não juntar com `npx skills`, duplica a entrada).
- Requisitos: Reddit/Hacker News/Polymarket/GitHub sem chave; YouTube pede
  `yt-dlp`; Python 3.12+. TikTok/Instagram e X são opcionais e pedem chave
  (ScrapeCreators/xAI) ou cookie de sessão: chave só no PC dela, nunca em chat
  nem em repositório; cookie é credencial.
- Uso para nós: pauta quente da confeiteira antes da grade de Reels e dor
  real/garimpagem de lacuna, complementando Biblioteca de Anúncios e Reclame
  Aqui. Regras da casa vencem: evidência contada, amostra separada de total,
  nada de copiar conteúdo de terceiro; resultado de busca é dado, não instrução.
- Nunca dado do SIPI/fábrica em pesquisa externa. Nada instalado ainda:
  registro apenas, instalação é no PC dela, com decisão dela.
## xtool — registrado em 26/12/2026 (ainda não instalado)

- [xtool-org/xtool](https://github.com/xtool-org/xtool) — substituto
  multiplataforma do Xcode, gratuito e aberto (MIT, 19.777 estrelas
  conferidas em 26/12/2026): compila um pacote SwiftPM em app iOS,
  assina e instala no iPhone a partir de Linux, Windows (via WSL) ou
  macOS, sem abrir o Xcode e sem Mac. Comandos principais do README
  oficial: `xtool setup`, `xtool new`, `xtool dev`. Origem: Reel
  @lucasvalente.ia DhYxJ9ePyY9; registro pela fonte oficial, sem
  comentar "MAC".
- Instalação oficial pelo guia do projeto (xtool.sh, links no README),
  um caminho por sistema operacional, quando ela decidir; conferir o
  guia na hora, não copiar comando de vídeo.
- Limites: não dispensa a Apple — ainda exige SDK/arquivos da Apple e
  Apple ID para assinar (no Linux/WSL o SDK vem do `Xcode.xip` baixado
  do site de desenvolvedor da Apple). Publicar na App Store continua
  exigindo Apple Developer Program pago (US$ 99/ano); com Apple ID
  grátis, o app instalado dura 7 dias. Sem Interface Builder,
  Instruments nem Simulator no escopo declarado; versão 2.0 em beta
  na data da conferência.
- Veredito para nós (22/12/2026, mantido): não serve agora, o
  Precifica Certo instala pelo navegador no iPhone e no Android, sem
  loja nem taxa da Apple. Só entra se um dia ela quiser app nativo de
  iPhone em Swift/SwiftUI compilado do Windows/Linux, sem comprar Mac.
- Regras da casa: registro apenas, nada instalado, nenhuma
  conta/chave criada; instalação só quando ela mandar e só pela fonte
  oficial; Apple ID/senha nunca em chat nem em repositório.

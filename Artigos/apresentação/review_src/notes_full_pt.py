"""Review comments per slide: problem, how to rewrite (slide-ready text), what to include.

NOTES[slide] = (anchor text on the slide, problem, rewrite, include).
Numbers are from Ewens & Farre-Mensa (2022) and its Table 1 (checked).
"""

NOTES = {
    1: ("Private or Public Equity?",
        "Os números dos slides batem com o paper (só arredondamentos). Faltam: oferta no estágio inicial; a "
        "evidência da Figura 1a (só o estágio avançado ≈ todo o capital público); números do Painel G; a conta "
        "dos '30% mais equity'; um slide de conexões com o curso; referências. Algumas frases são mais fortes "
        "que o paper (slides 6, 12, 13, 20). Layout: legendas sobre os dados (17-18), decimais '.' e ',' "
        "misturados, babel 'brazil' obsoleto, overfull de 4pt (19).",
        "Estrutura sugerida: Fatos (com períodos) → Pergunta + resposta em 3 forças → Arcabouço (4 diferenças "
        "+ decisão de abrir capital) → Mudanças: mercado público, regulação privada, oferta institucional, "
        "NOVO 'Oferta no estágio inicial', não tradicionais, demanda → Privado substitui público (Figura 1a) "
        "→ Contratos pró-fundador (conta dos 30%) → Por quê → NOVO 'Conexões com o curso' → Conclusões → "
        "Avaliação crítica → Referências completas.\n"
        "Preâmbulo: \\usepackage[brazilian]{babel} e, para vírgula decimal nos gráficos, "
        "\\pgfplotsset{/pgf/number format/use comma} (mantenham '1000 sep={}' nos eixos de anos).",
        "Slide NOVO 'Conexões com o curso' (tabela de 2 colunas, Paper → Modelo do curso):\n"
        "- Liquidez e custo de capital → CAPM: dono privado carrega risco idiossincrático (Tópico 2A)\n"
        "- Underpricing e SEO −2% → seleção adversa, pecking order (Tópico 3)\n"
        "- Duas audiências → custo de divulgação sob assimetria de informação (Tópico 3)\n"
        "- Separação propriedade-controle, curto-prazismo → risco moral e monitoramento (Tópico 4A; "
        "Holmström e Tirole 1993)\n"
        "- Controle do fundador, redemption rights → alocação de direitos de controle (Tirole cap. 10)\n"
        "- Venda para firma grande → fusões e aquisições"),
    2: ("Os fatos",
        "'Os fatos: 2002 a 2019' não bate com o slide 3 (IPOs de 1991-2020). As etiquetas cinzas não são "
        "explicadas.",
        "1. Os fatos (1991–2020)\n"
        "... (se criarem o slide) 6. Conexões com o curso\n"
        "Abaixo do 'Tipo de paper': {\\small\\color{cinza}[cinza] = conexão com o curso (nossa leitura, não "
        "afirmação do paper)}",
        "Um item para o slide novo 'Conexões com o curso', se for incluído."),
    3: ("IPOs por ano",
        "Períodos sem rótulo (IPOs comparam décadas; o resto é 2002→2019). Faltam os dois destaques do "
        "abstract e os números de 'IPOs mais tardios'.",
        "- IPOs por ano: 436 (média 1991–2000) → 113 (média 2001–2020)\n"
        "- Capital levantado por startups com VC: US$ 28,9 bi (2002) → US$ 118,2 bi (2019)\n"
        "- Estágio avançado (Série C+): 50% → 68% do capital privado\n"
        "- Rodadas > US$ 99 mi: 6 → 189 (em 2019 houve só 112 IPOs)\n"
        "- Série A: fatia vendida 46% → 30% ⇒ fundador fica com ~30% mais equity\n"
        "- Board controlado pelo VC após a Série A: 37% (2002) → 10% (2017)\n"
        "- No IPO: 3,8 → 6,3 anos desde a 1ª rodada; capital privado prévio US$ 81 mi → 149 mi\n"
        "Rodapé: {\\small\\color{cinza} 2002→2019 salvo indicação; dólares reais de 2012.}",
        "Se faltar espaço, tirem 'Rodadas > US$ 99 mi' daqui (ele volta no slide 17). Cuidado ao falar: a "
        "idade no IPO teve pico de 8,2 anos em 2008, então 'mais velhas' vale contra 2002, não contra 2008."),
    4: ("Mensagem:",
        "Bom enquadramento, mas a resposta do paper (3 forças) só aparece no slide 20.",
        "Depois dos dois passos, antes da 'Mensagem':\n"
        "\\textbf{Resposta do paper: três forças}\n"
        "1. Oferta de capital privado avançado cresceu ⇒ o IPO deixou de ser necessário para crescer\n"
        "2. Fundadores têm mais controle ⇒ podem adiar a saída\n"
        "3. Divulgar ficou mais caro (P&D, intangíveis) ⇒ ficar privado vale mais",
        "Nada além disso; o slide 20 passa a 'fechar o ciclo' retomando as três forças."),
    5: ("Semipública:",
        "A definição de semipública está vaga, e o viés de seleção não é ligado à evidência que vem depois.",
        "- Semipública: não listada, mas obrigada a reportar à SEC (ações em OTC, dívida listada, ou "
        "> US$ 10 mi em ativos e ≥ 2.000 acionistas)\n"
        "- Cuidado: firmas escolhem o status ⇒ comparar público × privado tem viés de seleção; a evidência dos "
        "próximos slides é correlacional",
        "Nota oral: o paper levanta o viés de seleção ao tentar medir o custo de capital (p. 276)."),
    6: ("investidores qualificados",
        "IMPRECISO: 'Só investidores qualificados' é falso para a 506(b), que aceita até 35 não qualificados. "
        "Na coluna pública faltam o S-1 e os requisitos da bolsa.",
        "Coluna Privada:\n"
        "- Reg D 506(b): qualificados + até 35 não qualificados; sem publicidade\n"
        "- Reg D 506(c): só qualificados (verificados); publicidade permitida\n"
        "- Qualificado: patrimônio > US$ 1 mi (sem a residência) ou renda > US$ 200 mil\n"
        "- Ações restritas: carência de 1 ano (Rule 144); revenda depende do emissor\n"
        "- Via fundos de VC/PE (GPs e LPs); preferenciais conversíveis\n"
        "Coluna Pública:\n"
        "- IPO, direct listing ou SPAC\n"
        "- Registro (Form S-1) + requisitos de listagem da bolsa\n"
        "- 10-K, 10-Q e 8-K; Reg FD; SOX",
        "Emissores da 506 ficam isentos das leis estaduais (blue sky) - é o que a NSMIA trouxe (slide 13). "
        "Uma linha basta."),
    7: ("Spread de empr",
        "O spread de 26-60 bps é do Reino Unido e o slide não diz. Faltam a fonte do desconto e dois "
        "benefícios da liquidez.",
        "- Sem fricções, listar seria irrelevante [MM]; com iliquidez e dono pouco diversificado, o privado "
        "exige prêmio [CAPM]\n"
        "- Privadas vendidas com desconto de 15–30% (múltiplos de aquisição; Officer 2007)\n"
        "- Reino Unido: privadas pagam spread 26–60 bps maior (Saunders e Steffen 2011)\n"
        "- Ação listada serve de moeda para aquisições\n"
        "- IPO: saída de fundadores e do VC antes do fim do fundo, com ganho de reputação (Gompers 1996)",
        "Nota oral: no Reino Unido as privadas publicam balanços, então ficam mais próximas das "
        "'semipúblicas' dos EUA."),
    8: ("Privada: abre",
        "Falta a segunda metade do argumento (preço agrega informação), e 'abre só ao VC' subestima o "
        "acesso do investidor privado.",
        "- Pública: divulga a todos (Reg FD)\n"
        "- Problema das duas audiências: divulgar ao investidor informa o concorrente (Bhattacharya e Ritter "
        "1983)\n"
        "- Privada: VC tem acesso quase irrestrito à informação proprietária - mais que o acionista de uma "
        "pública\n"
        "- Preço da ação agrega informação em tempo real ⇒ melhora decisões de investimento (Dow e Gorton "
        "1997), mas pode distrair se o mercado erra",
        "Opcional: a segunda frase da carta do Google - 'we will not unnecessarily disclose all of our "
        "strengths, strategies and intentions'."),
    9: ("Preço da ação",
        "Bom slide. O contraponto do preço não tem autor, e falta a ligação entre duas audiências e agência.",
        "- Preço da ação ajuda a monitorar o gestor (Holmström e Tirole 1993) [Tirole]\n"
        "- Acrescentar: duas audiências agravam a agência - o gestor não pode abrir informação ao acionista",
        "Nada além disso; o slide está no tamanho certo."),
    10: ("SEO:",
         "Falta a taxa do SEO; o lado privado não diz o ponto do paper sobre taxas.",
         "Público:\n"
         "- IPO: taxa de 7% (IPOs médios; menor nos grandes)\n"
         "- Underpricing: 17% no 1º dia (2001–2020)\n"
         "- SEO: taxa de 4,5%; retorno de −2% no anúncio\n"
         "Privado:\n"
         "- Sem estudos diretos\n"
         "- Taxas de VC/PE (≈2% + 20%) podem ser ordens de grandeza maiores que as de fundos mútuos - e a "
         "startup paga no fim",
         "Mantenham as etiquetas [seleção adversa] e [pecking order]: são leitura de vocês, e a legenda do "
         "slide 2 deixa isso claro."),
    11: ("Evid",
         "Falta a evidência mais forte da seção (Aghamolla e Thakor 2022) e os números de Kim e Weisbach.",
         "Evidência:\n"
         "- IPO financia P&D: +78 centavos de P&D e +20 de capex por dólar captado (Kim e Weisbach 2008) "
         "[pledgeable income]\n"
         "- Divulgação obrigatória de ensaios clínicos ⇒ firmas afetadas abrem mais capital (Aghamolla e "
         "Thakor 2022)\n"
         "- Controladores pouco diversificados abrem mais capital (Bodnaruk et al. 2008)\n"
         "- Survey: controle e diluição são os 2 motivos para ficar privado (Brau e Fawcett 2006)\n"
         "- Market timing: abre-se capital quando valuations estão altos (Lowry 2003)",
         "Para caber, ponham a tabela à esquerda e a evidência à direita (columns). Nota oral: a maioria das "
         "privadas é pequena demais para um IPO; o IPO mediano nos EUA tem 8 anos vs 26 na Itália."),
    12: ("Conclus",
         "Exagerado: o paper diz que a regulação pública 'provavelmente não é fator principal', e aponta "
         "também as economias de escopo (vender para firma grande) - que não são mercado privado.",
         "\\textbf{Conclusão:} a regulação pública não é o principal fator da queda dos IPOs (Doidge, "
         "Karolyi e Stulz; Gao, Ritter e Zhu). Sobram duas explicações: o mercado privado ficou mais atraente "
         "e vender para uma firma grande ficou mais vantajoso (economias de escopo).",
         "Opcional: '2008: shelf registration para firmas pequenas ⇒ +49% na chance de emitir ações'."),
    13: ("NSMIA",
         "Faltam provisões importantes (blue sky na NSMIA, Volcker Rule, 506(c)), e '401(k) pode investir em "
         "PE' é forte demais.",
         "Linhas da tabela:\n"
         "1996 | NSMIA: isenta emissores da 506 das leis estaduais; fundos de VC/PE maiores | +\n"
         "2006 | Pension Protection Act: fundos públicos de pensão investem em VC/PE com menos custo | +\n"
         "2010 | Dodd-Frank: residência fora do patrimônio (menos anjos); Volcker Rule (bancos fora de VC) | −\n"
         "2012 | JOBS Act: limite 500 → 2.000 acionistas; cria a 506(c) | +\n"
         "2016 | Reg CF: crowdfunding (até US$ 1 mi; US$ 5 mi desde 2021) | +\n"
         "2020 | 401(k) pode oferecer fundos com componente de PE | +",
         "Nota oral: a Volcker Rule sobre VC foi revertida em 2020; crowdfunding captou US$ 244 mi em 2020."),
    14: ("Capta",
         "Falta o canal PE → startups (growth equity), o retorno fraco não é quantificado, e nenhum slide cobre "
         "a oferta no estágio inicial.",
         "- Captação VC: US$ 15 bi → 52 bi; PE: US$ 68 bi → 304 bi (5,8× o VC)\n"
         "- PE em growth equity de startups: US$ 6,6 bi → 51,8 bi (×7,8) ≈ toda a captação de VC em 2019\n"
         "- Alocação em VC/PE: pensões 2% → 7%; endowments 5,5% → 20%\n"
         "- Déficit das pensões: ≈0 (2001) → US$ 1,25 tri (2019); esperam 12% em PE vs. Treasury de 10 anos "
         "de 5,2% (2001) → 1,5% (2020)\n"
         "- VC pós-2000: safras 1999–2006 abaixo do S&P 500 (exceto 2003); 2007–2014: 1,26× o S&P (PME) ⇒ "
         "returns chasing?",
         "Slide NOVO 'Oferta no estágio inicial':\n"
         "- Aceleradoras e incubadoras (meados dos 2000): capital com pouca diluição + mentoria\n"
         "- Plataformas (AngelList, Carta, Aumni): menos atrito de busca e de informação\n"
         "- Mais riqueza no topo (inclusive ex-funcionários da bolha pontocom) ⇒ mais anjos\n"
         "- Crowdfunding: US$ 244 mi em 2020\n"
         "- Gestoras de VC ativas +84%; fundo mediano menor desde 2008"),
    15: ("VC: 54",
         "Números OK. 'Não tradicionais' não é definido, falta a ressalva do paper e a fonte da última linha.",
         "- Rodadas com fundos mútuos/hedge funds: 91 → 593\n"
         "- Não tradicionais (PE, corporações, fundos mútuos, hedge funds): 54% → 73% do capital avançado\n"
         "Por quê?\n"
         "- As firmas que eles comprariam na bolsa estão privadas\n"
         "- Concorrência dos passivos: privadas ficam fora dos índices e ajudam a bater o índice - ao menos "
         "sem ajuste ao risco\n"
         "⇒ possivelmente menor custo de capital e menos interesse em controle (Chernenko, Lerner e Zeng 2021)",
         "Nota oral: fundos soberanos também investem, mas são difíceis de medir."),
    16: ("For",
         "Falta a evidência mista sobre o número de startups, o 'spray and pray' e os números do mercado "
         "secundário; a força contrária não é nomeada.",
         "- Número de startups: evidência mista - menos de alto crescimento desde 2000 (Decker et al.), alta "
         "desde 2010 (Guzman e Stern); 1ª rodada de VC: 672 → 2.769\n"
         "- Nuvem (2006) barateou o início: rodadas menores ⇒ menos diluição e investimento 'spray and pray'\n"
         "- Mais intangíveis e P&D: divulgar custa mais [intangíveis]\n"
         "- Mercado secundário privado: 2 → 223 transações (SharesPost, Nasdaq Private Market) - ainda pequeno\n"
         "- Força contrária: economias de escopo ⇒ vender para firma grande ficou mais atraente (Gao, Ritter "
         "e Zhu 2013)",
         "Opcional: CRISPR como a 'nuvem' da biotecnologia."),
    17: ("Unic",
         "Falta a comparação-chave da Figura 1a; o '+230%' vem sem a ressalva; anos dos unicórnios sem rótulo; "
         "legenda apertada; decimais com ponto.",
         "Gráfico: barra do privado empilhada em inicial/avançado (ybar stacked) + IPO+SEO como linha.\n"
         "Dados aprox. (fatia avançada × total), US$ bi de 2012:\n"
         "inicial: 14,5 / 17,7 / 22,9 / 37,8; avançado: 14,4 / 21,2 / 44,4 / 80,4; "
         "IPO+SEO: 76,1 / 47,1 / 87,6 / 90,7 (2002/2008/2014/2019)\n"
         "Legenda abaixo do eixo: legend style={at={(0.5,-0.2)}, anchor=north, legend columns=2}\n"
         "Tópicos:\n"
         "- Desde 2017: capital privado > IPO + SEO\n"
         "- Só o estágio avançado ≈ todo o capital público\n"
         "- Rodadas > US$ 99 mi: 6 → 189 vs. 112 IPOs (2019)\n"
         "- Unicórnios: 0 (2002) → 130 (2019)\n"
         "- Valuation pré-money da Série A: +231%*\n"
         "{\\scriptsize *supondo firmas e termos comparáveis; preço da preferencial superestima o valor}",
         "US$ 99 mi = percentil 90 do tamanho dos IPOs com VC em 1990–2000 (expliquem oralmente). O texto do "
         "paper diz '0 em 2012' para unicórnios, mas a Tabela 1 mostra 0 em 2002."),
    18: ("Valuation maior",
         "A legenda cobre a linha da Série A; falta a Série C; a conta dos '30% mais equity' não aparece; "
         "dividendos cumulativos não caem sempre (17% em 2014, 18% em 2019).",
         "Gráfico: legenda abaixo - legend style={at={(0.5,-0.22)}, anchor=north}; nova linha 'Fatia vendida na "
         "Série C': (2002,33) (2008,26) (2014,22) (2019,22).\n"
         "Tabela: Pref. participante 68% → 12,2%.\n"
         "Tópicos:\n"
         "- Fundador fica com 54% → 70% após a Série A: 0,70/0,54 = 1,30 ⇒ '30% mais equity'\n"
         "- Valuation maior com menos proteção ao investidor\n"
         "- Menos redemption rights (direito de forçar a saída) [direitos de controle]",
         "Opcional: após Séries A e C juntas, o fundador fica com 36% (2002) vs 55% (2019)."),
    19: ("Dry powder",
         "O diagrama está certo, mas não diz por que as duas curvas se deslocam; rótulo do eixo y encosta em "
         "O0; overfull de 4pt.",
         "Coluna direita:\n"
         "1. Demanda ↑ (estágio avançado, intangíveis), oferta ↑↑ (LPs, novos investidores, regulação)\n"
         "- Resultado: mais volume e 'preço' menor para o fundador (= valuations maiores)\n"
         "- Money chasing deals (Gompers e Lerner 2000); dry powder US$ 123 bi → 233 bi\n"
         "2. Novos investidores: menor custo de capital, menos exigência de controle\n"
         "Técnico: colunas 0.48 + 0.48 (somam menos que 1); rótulo do eixo y como node[above right].",
         "Nada além disso."),
    20: ("Controle",
         "Não diz contra quem o fundador decide; a etiqueta [moral hazard] está trocada (no curso, B é benefício "
         "de fazer corpo mole, não de controle).",
         "1. Capital disponível: não precisa de IPO para crescer\n"
         "2. Fundador com mais poder: adia a saída, mesmo contra o VC, que precisa sair antes do fim do fundo "
         "(Black e Gilson 1998)\n"
         "3. Divulgar ficou caro: intangíveis protegidos\n"
         "- Controle é benefício privado do fundador [direitos de controle]\n"
         "- Menos redemption rights e menos boards do VC ⇒ fundador decide a saída",
         "Se o slide 4 apresentar as três forças, abram este com 'Retomando as três forças:'."),
    21: ("Quest",
         "Cobre 4 das 7 questões do paper; falta justamente a que conversa com uma plateia brasileira.",
         "Questões em aberto:\n"
         "- Retornos do private equity vão cair?\n"
         "- Como fica o modelo tradicional de VC?\n"
         "- Quem passa a empreender?\n"
         "- Efeitos sobre investimento e inovação?\n"
         "- Regulador deve reagir à menor transparência?\n"
         "- Como outros países financiam o estágio avançado? (UE: 'later-stage financing in particular remains "
         "restricted')",
         "Fechem com uma pergunta para a turma: 'E no Brasil? O que falta para o estágio avançado?' - sem "
         "números que vocês não tenham fonte."),
    22: ("Limita",
         "Faltam limitações importantes: ano-base 2002, amostra selecionada.",
         "Limitações:\n"
         "- Descritivo: choques simultâneos, sem causalidade\n"
         "- Ano-base 2002 (vale pós-bolha) infla o crescimento: IPO+SEO caiu 38% até 2008\n"
         "- Só EUA e só firmas com VC (amostra selecionada)\n"
         "- Valuations pelo preço da preferencial superestimam (Gornall e Strebulaev 2020)\n"
         "- Dados antes da alta de juros de 2022",
         "Ponto forte extra: site do paper com dados e atualizações (privatepublicmkts.com)."),
    23: ("Refer",
         "Só o paper está listado, mas os slides citam vários outros trabalhos.",
         "Usem \\small (ou \\footnotesize) e duas colunas. Entradas (todas no Literature Cited do paper):\n"
         "Aghamolla, C.; Thakor, R. (2022). J. Account. Res. 60(3).\n"
         "Black, B.; Gilson, R. (1998). J. Financ. Econ. 47(3).\n"
         "Bodnaruk, A. et al. (2008). Rev. Financ. Stud. 21(6).\n"
         "Brau, J.; Fawcett, S. (2006). J. Finance 61(1).\n"
         "Chernenko, S.; Lerner, J.; Zeng, Y. (2021). Rev. Financ. Stud. 34(5).\n"
         "Dow, J.; Gorton, G. (1997). J. Finance 52(3).\n"
         "Ewens, M.; Farre-Mensa, J. (2020). Rev. Financ. Stud. 33(12).\n"
         "Ewens, M.; Malenko, N. (2022). NBER WP 27769.\n"
         "Gao, X.; Ritter, J.; Zhu, Z. (2013). J. Financ. Quant. Anal. 48(6).\n"
         "Gompers, P. (1996). J. Financ. Econ. 42(1).\n"
         "Gompers, P.; Lerner, J. (2000). J. Financ. Econ. 55(2).\n"
         "Google Inc. (2004). Form S-1.\n"
         "Gornall, W.; Strebulaev, I. (2020). J. Financ. Econ. 135(1).\n"
         "Holmström, B.; Tirole, J. (1993). J. Polit. Econ. 101(4).\n"
         "Jensen, M.; Meckling, W. (1976). J. Financ. Econ. 3(4).\n"
         "Kim, W.; Weisbach, M. (2008). J. Financ. Econ. 87(2).\n"
         "Officer, M. (2007). J. Financ. Econ. 83(3).\n"
         "Saunders, A.; Steffen, S. (2011). Rev. Financ. Stud. 24(12).\n"
         "Stein, J. (1989). Q. J. Econ. 104(4).",
         "Títulos completos estão no Literature Cited do paper (pp. 289–293); mantenham o formato da "
         "entrada atual."),
}

# Where each slide's facts (and the suggested additions) sit in the article.
# "p. N" = printed page of the article; "[PDF n]" = page of Artigos/Private or Public Equity.pdf (n = N - 270).
REFS = {
    1: "Abstract (p. 271 [PDF 1]); Seção 1 'Introduction' (pp. 272-273 [PDF 2-3]); Tabela 1 (pp. 282-283 "
       "[PDF 12-13]); Figura 1 (p. 286 [PDF 16]). Nas notas: 'p. N' = página impressa do artigo; [PDF n] = página "
       "do arquivo 'Artigos/Private or Public Equity.pdf'.",
    2: "Plano do artigo: Seção 1, último parágrafo (p. 273 [PDF 3]) - Seção 2 = diferenças público/privado; "
       "Seção 3 = mudanças; Seção 4 = questões em aberto. IPOs 1991-2020: Seção 3.1 (p. 279 [PDF 9]).",
    3: "IPOs 436 -> 113: Seção 3.1, 1º parágrafo (p. 279 [PDF 9]). US$ 28,9 -> 118,2 bi e 50% -> 68%: Seção 3.3 "
       "(p. 286 [PDF 16]); Tabela 1, Painéis A e C (p. 282 [PDF 12]). Rodadas > US$ 99 mi (6 -> 189) e 112 IPOs: "
       "Seção 3.3 (p. 287 [PDF 17]); Tabela 1, Painel C e nota b. Série A 46% -> 30%: p. 287; Tabela 1, Painel E "
       "(p. 283 [PDF 13]). '30% mais equity': Abstract (p. 271 [PDF 1]). Board 37% -> 10%: p. 287; Tabela 1, "
       "Painel F; Figura 1b. Idade e capital pré-IPO: Tabela 1, Painel G (p. 283 [PDF 13]); texto na p. 287.",
    4: "Seção 1 (p. 272 [PDF 2]): oferta de capital avançado no 4º parágrafo ('What explains the increase in the "
       "supply...'); as duas mudanças na demanda no 5º ('two demand-side changes'). Retomado na Seção 3.3 "
       "(pp. 287-288 [PDF 17-18]).",
    5: "Definições de pública, privada e semipública (OTC; SEC-reporting: dívida listada, > US$ 10 mi em ativos e "
       "2.000 acionistas ou 500 não qualificados): Seção 2.1 (p. 273 [PDF 3]). Viés de seleção: Seção 2.3.1, "
       "2º parágrafo (p. 276 [PDF 6]).",
    6: "Coluna pública (IPO, direct listing, SPAC; Form S-1; 10-K, 10-Q, 8-K; Reg FD; SOX; blue sky; requisitos "
       "da bolsa): Seção 2.2.1 (pp. 273-274 [PDF 3-4]). Coluna privada (Reg D 506(b)/(c), 35 não qualificados, "
       "definição de qualificado, Rule 144, GPs/LPs, preferenciais conversíveis): Seção 2.2.3 (p. 275 [PDF 5]).",
    7: "Seção 2.3.1 (pp. 275-276 [PDF 5-6]): custo de capital menor pela liquidez e diversificação (p. 275); "
       "desconto de 15-30% (Officer 2007), spread de 26-60 bps no Reino Unido (Saunders e Steffen 2011; nota 13), "
       "moeda para aquisições, saída e reputação do VC (Gompers 1996) (p. 276).",
    8: "Seção 2.3.2 (pp. 276-277 [PDF 6-7]): Reg FD, duas audiências (Bhattacharya e Ritter 1983) e carta do "
       "Google (p. 276); continuação da carta, acesso dos VCs à informação e preço que agrega informação (Dow e "
       "Gorton 1997) (p. 277).",
    9: "Seção 2.3.3 (p. 277 [PDF 7]): Jensen e Meckling (1976); curto-prazismo (Stein 1989); controlador vs "
       "minoritário (La Porta et al. 1999); preço monitora o gestor (Holmström e Tirole 1993); 'open empirical "
       "question' no fim da seção.",
    10: "Seção 2.3.4 (pp. 277-278 [PDF 7-8]): taxa de 7% e underpricing de 17% (p. 277); SEO 4,5% e -2% no "
        "anúncio, taxas de VC/PE 'orders of magnitude higher' (p. 278); 2% + 20%: nota 14 (p. 278).",
    11: "Seção 2.4 (pp. 278-279 [PDF 8-9]): Kim e Weisbach (78,0 e 19,9 centavos), Chemmanur et al., Bodnaruk et "
        "al., Aghamolla e Thakor (p. 278); Brau e Fawcett (pp. 278-279); Lowry 2003 (p. 279); idade mediana 8 vs "
        "26 anos: nota 15 (p. 278). A tabela 'Ser público / Ser privado' é síntese de vocês das Seções 2.3-2.4.",
    12: "Seção 3.1 (pp. 279-280 [PDF 9-10]): queda dos IPOs e 'unlikely to be a major driver' (p. 279, 1º "
        "parágrafo); SOX, JOBS Act/EGC, custo regulatório volta ao pré-SOX em 2018, shelf +49% (p. 279); SPACs e "
        "direct listings (pp. 279-280). Economias de escopo: Seção 3.2.3, último parágrafo (p. 286 [PDF 16]).",
    13: "Seção 3.2.1 (pp. 280-281 [PDF 10-11]): NSMIA e suas duas provisões, Pension Protection Act, 401(k) em "
        "2020, Dodd-Frank (residência e Volcker Rule), JOBS Act (2.000 acionistas, 506(c)), Reg CF (p. 280); "
        "teto de US$ 5 mi (p. 281). Crowdfunding de US$ 244 mi: Seção 3.2.2 (p. 281 [PDF 11]).",
    14: "Seção 3.2.2: estágio inicial (aceleradoras, plataformas, riqueza, crowdfunding), VC x3,5, gestoras +84%, "
        "growth equity x7,8, PE US$ 304 bi (p. 281 [PDF 11]); alocações 2% -> 7% e 5,5% -> 20%, déficit de US$ "
        "1,25 tri (p. 283 [PDF 13]); 12% esperado, Treasury 5,2% -> 1,5%, retornos do VC por safra (Harris et al. "
        "2020) (p. 284 [PDF 14]). Valores: Tabela 1, Painéis B e C (p. 282 [PDF 12]).",
    15: "Seção 3.2.2 (pp. 284-285 [PDF 14-15]): fundos mútuos/hedge funds 91 -> 593 (p. 284); firmas ainda "
        "privadas e concorrência dos passivos, 'non-risk-adjusted' (p. 285). 54% -> 73%: Tabela 1, Painel D "
        "(p. 282 [PDF 12]) e nota d (p. 283). Menor custo de capital e menos controle: Seção 3.3 (p. 288 [PDF 18]).",
    16: "Seção 3.2.3 (pp. 285-286 [PDF 15-16]): número de startups (Decker et al.; Guzman e Stern; 672 -> 2.769), "
        "nuvem e CRISPR, spray and pray, intangíveis, plataformas secundárias desde 2009 (p. 285); economias de "
        "escopo (p. 286). Transações secundárias 2 -> 223: Tabela 1, Painel E (p. 283 [PDF 13]).",
    17: "Seção 3.3 (pp. 286-287 [PDF 16-17]): US$ 28,9 -> 118,2 bi, privado > IPO+SEO desde 2017 e só o avançado "
        "~ público (p. 286; Figura 1a); rodadas > US$ 99 mi vs 112 IPOs, valuations +231%/+230% com a 'strong "
        "assumption', unicórnios (p. 287). Ressalva das valuations: nota 22 (p. 287). Dados: Tabela 1, Painéis "
        "A, C e E (pp. 282-283 [PDF 12-13]).",
    18: "Seção 3.3 (p. 287 [PDF 17]): fatias 46% -> 30% (A) e 33% -> 22% (C); cláusulas pró-investidor em queda; "
        "board 37% -> 10% (Ewens e Malenko 2022); redemption rights. Valores: Tabela 1, Painéis E e F (p. 283 "
        "[PDF 13]); Figura 1b (p. 286 [PDF 16]). '30% mais equity': Abstract (p. 271 [PDF 1]).",
    19: "Seção 3.3 (p. 288 [PDF 18], 1º e 2º parágrafos): oferta superou a demanda ('money chasing deals', Gompers "
        "e Lerner 2000) e novos investidores com menor custo de capital/menos controle. Demanda maior: início da "
        "Seção 3.3 (p. 286). Dry powder: nota 23 (p. 288) e Tabela 1, Painel B (p. 282 [PDF 12]).",
    20: "As três forças: Seção 1 (p. 272 [PDF 2]). Poder de barganha, desejo de controle (Brau e Fawcett 2006), "
        "saída contra a preferência do VC (Black e Gilson 1998; Cumming 2008) e redemption rights: Seção 3.3, "
        "últimos parágrafos (p. 287 [PDF 17]).",
    21: "Seção 4 'Conclusions' e 'Future Issues' 1-5 (p. 288 [PDF 18]); Future Issues 6-7 e a citação da UE "
        "('later-stage financing in particular remains restricted') (p. 289 [PDF 19]).",
    22: "Falta de causalidade: Seção 4 (p. 288 [PDF 18], 'more research is needed to establish strong causal "
        "relationships'). Valuations: nota 22 (p. 287 [PDF 17]; Gornall e Strebulaev 2020). Ano-base 2002: "
        "Tabela 1, Painel A (p. 282 [PDF 12]), IPO+SEO 76,1 -> 47,1. Unicórnios: texto p. 287 vs Tabela 1, Painel "
        "E (p. 283). Site do paper: Acknowledgments (p. 289 [PDF 19]). Alta de juros de 2022: fora do artigo "
        "(crítica de vocês).",
    23: "Literature Cited, pp. 289-293 [PDF 19-23], em ordem alfabética.",
}

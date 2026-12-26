"""Textos do blog. Para publicar um artigo novo, acrescente um item em POSTS e rode python3 build.py"""
L=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
ADEMI=L("https://ademi.org.br/multiplan-construira-complexo-residencial-e-comercial-ao-lado-do","O Globo, reproduzido pela ADEMI-RJ, setembro de 2026")
DIARIO=L("https://www.diariodorio.com/economia/mercado-imobiliario/2026/09/03/multiplan-vai-construir-mini-bairro-com-ate-10-torres-ao-lado-do-villagemall.html","Diário do Rio, setembro de 2026")
EXAME=L("https://exame.com/mercado-imobiliario/experiencia-traz-mais-publico-ao-shopping-do-que-loja-diz-ceo-da-multiplan/","Exame, entrevista com o CEO da Multiplan, junho de 2026")
NEO=L("https://neofeed.com.br/negocios/multiplan-descobre-uma-segunda-multiplan-que-pode-destravar-r-10-bilhoes-em-valor/","NeoFeed, junho de 2026")
FIPE=L("https://downloads.fipe.org.br/indices/fipezap/fipezap-202611-residencial-venda.pdf","Índice FipeZAP de venda residencial, novembro de 2026")
VLM=L("https://www.multiplan.com.br/shoppings/villagemall/","Multiplan, página do VillageMall")
GG=L("https://www2.multiplan.com.br/en/real-estate/residential/barra-golden-green","Multiplan, Barra Golden Green")
MARINO=L("https://diariodorio.com/economia/mercado-imobiliario/2026/12/01/barra-ganha-mais-um-residencial-com-grife-empreendimento-de-rs-250-milhoes-tera-servico-de-praia-exclusivo.html","Diário do Rio, dezembro de 2026")
PEN=L("https://www.infomoney.com.br/?p=3006620","InfoMoney, conteúdo patrocinado pela Tegra")
def tab(h,rows): return '<div class="rol"><table><thead><tr>'+"".join(f"<th>{x}</th>" for x in h)+"</tr></thead><tbody>"+"".join("<tr>"+"".join(f"<td>{c}</td>" for c in r)+"</tr>" for r in rows)+"</tbody></table></div>"

POSTS=[
dict(slug="villagemall-guia-do-shopping",dt="2026-12-26",dtx="26 de dezembro de 2026",img="villagemall-entrada",alt="Entrada do VillageMall na Avenida das Américas, Barra da Tijuca",
t="VillageMall: guia do shopping da Barra da Tijuca",
d="Lojas, restaurantes, teatro, cinema e endereço do VillageMall, o shopping de alto padrão da Multiplan na Avenida das Américas.",
c=lambda R:f'''<p class="lead">O VillageMall é o shopping de alto padrão da Multiplan na Barra da Tijuca. Fica na Avenida das Américas, 3900, e foi inaugurado em 4 de dezembro de 2012. Reunimos aqui o essencial para quem vai visitar ou pensa em morar perto.</p>
<h2>Os números do shopping</h2>{tab(["Item","Dado"],[["Lojas","144, com marcas brasileiras e internacionais"],["Gastronomia","Mais de 20 operações"],["Teatro Multiplan","1.060 lugares"],["Área de lojas","28.617 m²"],["Visitas em 2025","Cerca de 3 milhões"],["Vendas em 2025","R$ 1,19 bilhão"]])}
<h2>Teatro e cinema</h2><p>O Teatro Multiplan recebe musicais, shows e comédia. O cinema é um Cinemark Prime, com salas VIP.</p>
<h2>Restaurantes</h2><p>São mais de 20 operações de gastronomia, com uma área de restaurantes e terraço voltado para a Lagoa da Tijuca.</p>
<h2>A arquitetura</h2><p>O projeto tem cerca de 8 mil m² de vidro em claraboias e átrios, que deixam a luz natural entrar. No centro fica o lago de carpas com a escada curva de madeira. O prédio recebeu o VIII Grande Prêmio de Arquitetura Corporativa.</p>
<h2>O que vem por aí</h2><p>A Multiplan estuda a segunda expansão do VillageMall, com mais de 3 mil m² de lojas, restaurantes e áreas de convivência. Ao lado, no terreno do antigo Walmart, vai nascer o <a href="{R}">Village Residences</a>, o residencial da Multiplan, com lançamento previsto para o primeiro semestre de 2027.</p>
<p>Veja mais fotos e dados na <a href="{R}villagemall/">página do shopping</a>.</p>''',f=[VLM,DIARIO]),

dict(slug="residenciais-multiplan-barra-da-tijuca",dt="2026-12-26",dtx="26 de dezembro de 2026",img="villagemall-terreno-aerea",alt="Vista aérea da Barra da Tijuca, com o VillageMall e a Lagoa da Tijuca",
t="Residenciais da Multiplan na Barra da Tijuca: o que a empresa já construiu",
d="Barra Golden Green, Península Green e Royal Green Península: os residenciais que a Multiplan entregou na Barra antes do Village Residences.",
c=lambda R:f'''<p class="lead">A Multiplan é conhecida pelos shoppings, mas também construiu alguns dos condomínios mais conhecidos da Barra da Tijuca. O Village Residences, ao lado do VillageMall, é o próximo da lista.</p>
<h2>Barra Golden Green</h2><p>Fica na orla e foi entregue entre 1994 e 2003. São 14 prédios em 137 mil m², com jardins de Burle Marx e campo de golfe iluminado. As construções ocupam só 6,5% do terreno, o que explica a sensação de parque.</p>
<h2>Península Green</h2><p>São quatro edifícios na Península, o bairro planejado à beira da Lagoa da Tijuca.</p>
<h2>Royal Green Península</h2><p>Também na Península, tem dois edifícios entregues em 2009. Somado ao Península Green, chega a quase 400 apartamentos.</p>
{tab(["Residencial","Onde","Entrega","Tamanho"],[["Barra Golden Green","Orla","1994 a 2003","14 prédios"],["Península Green","Península","—","4 edifícios"],["Royal Green Península","Península","2009","2 edifícios"],["Village Residences","Ao lado do VillageMall","Lançamento previsto em 2027","8 torres, 360 apartamentos"]])}
<h2>O que o Village Residences tem de diferente</h2><p>Fica colado a um shopping da própria Multiplan, o VillageMall. O terreno de cerca de 36 mil m² fica entre o VillageMall e a Lagoa da Tijuca, e o projeto prevê apartamentos de 3 e 4 quartos, de 120 a 200 m².</p>
<p>Acompanhe o <a href="{R}#andamento">andamento do projeto</a> ou leia <a href="{R}blog/residencial-multiplan-villagemall-o-que-se-sabe/">tudo o que se sabe sobre o residencial</a>.</p>''',f=[GG,ADEMI,DIARIO]),

dict(slug="residencial-multiplan-villagemall-o-que-se-sabe",img="village-residences-perspectiva",alt="Perspectiva preliminar do residencial ao lado do VillageMall",
t="Residencial da Multiplan ao lado do VillageMall: tudo o que se sabe",
d="Torres, plantas, datas e o que ainda falta divulgar sobre o Village Residences, o residencial da Multiplan na Barra da Tijuca.",
c=lambda R:f'''<p class="lead">A Multiplan vai construir um residencial no terreno colado ao VillageMall. O lançamento está previsto para o primeiro semestre de 2027. Reunimos aqui o que já foi publicado, separando o que está confirmado do que ainda pode mudar.</p>
<h2>O terreno</h2><p>São cerca de 36 mil m² na Avenida das Américas, entre o shopping e o condomínio vizinho. Ali funcionou o Walmart, fechado em 2011. A Multiplan comprou a área por R$ 231 milhões e, desde 2018, parte dela abriga um centro de eventos.</p>
<h2>O que será construído</h2><p>A imprensa descreve nove torres residenciais de 11 pavimentos, com cerca de 62 mil m² de área privativa, e uma torre corporativa de dez andares. O material comercial dos apartamentos fala em 8 torres e 360 unidades de 3 e 4 quartos. A diferença parece ser a torre de studios, anunciada à parte com 264 unidades de 29 m².</p>
{tab(["Planta","Configuração","Torres"],[["120 a 130 m²","3 suítes","2"],["156 m²","4 quartos","2"],["175 m²","4 suítes","2"],["200 m²","4 suítes","2"]])}
<h2>Os números mudaram ao longo do estudo</h2><p>Um material anterior da Multiplan previa dez torres residenciais de 12 andares e 70 mil m². Em junho de 2026, o CEO da empresa falou em um projeto aprovado de aproximadamente 70 mil m², somando residências e escritórios. Por isso vale tratar qualquer número como preliminar até o lançamento.</p>
<h2>O que ainda não foi divulgado</h2><ul><li>Preço e condições de pagamento.</li><li>Número de vagas por apartamento.</li><li>Quantas suítes tem a planta de 156 m².</li><li>Arquiteto, data de entrega e registro de incorporação.</li></ul>
<p>Quer acompanhar? A linha do tempo na <a href="{R}#andamento">página principal</a> é atualizada a cada novidade.</p>''',f=[ADEMI,DIARIO,EXAME,NEO]),

dict(slug="como-e-morar-perto-do-villagemall",img="villagemall-fachada-1600",alt="Fachada do VillageMall na Avenida das Américas",
t="Como é morar perto do VillageMall, na Barra da Tijuca",
d="Mercado, transporte, escolas, hospitais, praia e trânsito: o dia a dia de quem mora no trecho do VillageMall, na Barra da Tijuca.",
c=lambda R:f'''<p class="lead">O trecho do VillageMall é um dos poucos da Barra em que dá para resolver boa parte da semana sem pegar o carro. Também tem trânsito e movimento. Veja os dois lados.</p>
<h2>O que dá para fazer a pé</h2><p>O shopping reúne 144 lojas, mais de 20 operações de gastronomia, cinema com salas VIP e o Teatro Multiplan. Do outro lado da Avenida das Américas há um supermercado Zona Sul, a cerca de 200 metros em linha reta do terreno do Village Residences. O BarraShopping fica a menos de 1 km.</p>
<h2>Transporte</h2><p>A estação Ricardo Marinho do BRT está a cerca de 400 metros em linha reta. O corredor Transoeste leva até o Jardim Oceânico, onde começa a Linha 4 do metrô, que segue para São Conrado, Leblon e Ipanema. A estação do metrô fica a cerca de 4 km.</p>
<h2>Escolas e hospitais</h2><p>Num raio de 1,5 km estão a Rio International School e a unidade Barra Riviera da Alfacem. O Hospital Samaritano Barra e o Barra D’Or ficam a pouco mais de 2 km em linha reta, os dois com atendimento 24 horas.</p>
<h2>Praia e natureza</h2><p>A praia está a cerca de 1,3 km em linha reta, mas o caminho contorna a Lagoa de Marapendi, então a ida de carro ou bicicleta é mais longa. A Lagoa da Tijuca fica nos fundos do terreno, e o Bosque da Barra, a pouco mais de 2 km.</p>
<h2>O que pesa contra</h2><p>A Avenida das Américas tem trânsito intenso nos horários de pico, e datas como o Natal aumentam o movimento no shopping. Quem busca silêncio deve olhar a posição da torre: as unidades voltadas para a lagoa tendem a ficar mais longe da avenida.</p>
<p>Conheça o <a href="{R}villagemall/">VillageMall por dentro</a> ou veja a <a href="{R}#localizacao">lista de distâncias</a>.</p>''',f=[VLM,"Google Maps, consulta em dezembro de 2026. Distâncias medidas em linha reta."]),

dict(slug="quanto-custa-o-m2-na-barra-da-tijuca",img="villagemall-terreno-aerea",alt="Vista aérea da Barra da Tijuca na altura do VillageMall",
t="Quanto custa o m² na Barra da Tijuca em 2026",
d="O m² médio na Barra da Tijuca é de R$ 14.622, segundo o FipeZAP de novembro de 2026. Compare com outros bairros e com lançamentos.",
c=lambda R:f'''<p class="lead">O preço médio do m² anunciado na Barra da Tijuca era de R$ 14.622 em novembro de 2026, alta de 4,8% em 12 meses, segundo o FipeZAP. A média da cidade era de R$ 11.446.</p>
<h2>A Barra comparada com outros bairros</h2>{tab(["Bairro","Preço médio do m²","12 meses"],[["Leblon","R$ 28.985","+12,8%"],["Ipanema","R$ 27.622","+10,1%"],["Barra da Tijuca","R$ 14.622","+4,8%"],["Copacabana","R$ 14.159","+10,6%"],["Recreio","R$ 7.958","+3,0%"],["Média do Rio","R$ 11.446","+6,0%"]])}
<p>Pela média, um apartamento de 100 m² na Barra sai por R$ 1.462.200. O mesmo tamanho custaria R$ 2.898.500 no Leblon.</p>
<h2>Por que a média engana</h2><p>O índice mistura prédios antigos e novos, perto e longe da praia. Lançamentos de alto padrão costumam ficar acima dele. Dois exemplos à venda em dezembro de 2026:</p>
<ul><li><b>Península Collection:</b> a partir de R$ 2.151.860, com plantas desde 127 m². Se o preço inicial for o da menor planta, dá cerca de R$ 16.900 por m².</li><li><b>Marino by Breton,</b> na quadra da praia: a partir de R$ 3,1 milhões, com plantas desde 135,76 m². Na mesma conta, cerca de R$ 22.800 por m².</li></ul>
<h2>E o Village Residences?</h2><p>O preço ainda não foi divulgado, e qualquer valor que circule antes da tabela oficial é estimativa. Quem está na <a href="{R}#lista">lista de interesse</a> recebe a tabela quando ela for liberada.</p>
<h2>O que mais muda o preço</h2><ul><li>Andar e vista: lagoa, jardim interno ou avenida.</li><li>Número de vagas e de suítes.</li><li>Valor do condomínio, que pesa mais quanto maior o lazer.</li><li>Prazo de obra e índice de correção das parcelas.</li></ul>''',f=[FIPE,MARINO,"Material de venda do Península Collection, consultado em dezembro de 2026."]),

dict(slug="apartamento-4-suites-barra-da-tijuca",img="villagemall-lago-carpas",alt="Interior do VillageMall, com escada curva sobre o lago de carpas",
t="Apartamento de 4 suítes na Barra: o que avaliar antes de comprar",
d="Planta, vagas, condomínio, posição da torre e contrato: um roteiro para comparar apartamentos de 4 suítes na Barra da Tijuca.",
c=lambda R:f'''<p class="lead">Quatro suítes podem caber em 150 m² ou ocupar mais de 200 m², e a rotina da casa muda muito de um caso para o outro. Use este roteiro para comparar plantas antes de olhar o preço.</p>
<h2>Quatro quartos não são quatro suítes</h2><p>Confira na planta quantos quartos têm banheiro próprio. No Village Residences, por exemplo, as plantas de 175 m² e 200 m² são anunciadas com 4 suítes, e a de 156 m², com 4 quartos.</p>
<h2>Olhe a sala, não só os quartos</h2><p>Em plantas compactas, a quarta suíte costuma sair da sala ou da varanda. Meça a parede do sofá, o lugar da mesa e a passagem até a cozinha. Se a família recebe muito, talvez três suítes e uma sala maior funcionem melhor.</p>
<h2>Perguntas para fazer ao corretor</h2><ul><li>A área informada é privativa? A varanda entra na conta?</li><li>Quantas vagas são, e elas ficam lado a lado?</li><li>Há lavabo, dependência de serviço e entrada separada?</li><li>As paredes entre os quartos permitem juntar dois ambientes?</li><li>De que lado bate o sol da tarde?</li><li>Qual é a previsão do valor do condomínio?</li></ul>
<h2>Qual tamanho combina com a sua família</h2>{tab(["Perfil","Planta para olhar primeiro","Por quê"],[["Casal com um filho","120 a 130 m², 3 suítes","Uma suíte sobra para visita ou escritório"],["Casal com dois filhos e escritório","156 m², 4 quartos","O quarto extra sem ir à maior metragem"],["Dois ou três filhos, cada um no seu quarto","175 m², 4 suítes","Banheiro próprio para todos"],["Família que recebe muito","200 m², 4 suítes","Mais área para distribuir entre sala e quartos"]])}
<h2>Antes de assinar</h2><p>Na compra na planta, peça o número do registro de incorporação, o memorial descritivo e o índice de correção. Explicamos cada um em <a href="{R}como-funciona-o-pre-lancamento/">como funciona o pré-lançamento</a>.</p>''',f=["Material comercial do Residencial Multiplan, dezembro de 2026."]),

dict(slug="lancamentos-barra-da-tijuca-2027",img="village-residences-perspectiva",alt="Perspectiva preliminar de torres residenciais com piscinas na Barra da Tijuca",
t="Lançamentos na Barra da Tijuca para acompanhar em 2027",
d="Compare o Village Residences com outros residenciais de 3 e 4 suítes na Barra da Tijuca: tamanho, número de unidades, preço inicial e estágio.",
c=lambda R:f'''<p class="lead">Quem procura 3 ou 4 suítes na Barra tem opções bem diferentes entre si: torre pequena perto da praia, bairro fechado à beira da lagoa ou residencial ao lado de um shopping.</p>
<h2>Comparação rápida</h2>{tab(["Residencial","Onde","Plantas","Unidades","Estágio e preço"],[["Village Residences","Ao lado do VillageMall","120 a 200 m²","360","Lançamento previsto para o 1º semestre de 2027; sem preço"],["Península Collection","Península","127 a 405 m²","245","À venda a partir de R$ 2.151.860; entrega prevista em setembro de 2028"],["Marino by Breton","Posto 6, quadra da praia","135 a 289 m²","47","À venda a partir de R$ 3,1 milhões"],["Progress","Av. Sobral Pinto","211 a 429 m²","23","Pré-lançamento; sem preço"]])}
<h2>Como ler a tabela</h2><p><b>Número de unidades</b> muda a vida no condomínio. Com 23 ou 47 apartamentos há menos vizinhos e menos gente para dividir a conta. Com mais de 200, o lazer costuma ser maior e o custo se dilui.</p><p><b>Localização</b> define a rotina. Perto da praia, o passeio é no calçadão. Na Península, o dia a dia acontece dentro do bairro. Ao lado do VillageMall, o jantar, o cinema e o mercado ficam a pé.</p>
<h2>O que observar em 2027</h2><ul><li>O registro de incorporação do Village Residences, que permite iniciar as vendas.</li><li>A divulgação de vagas, plantas finais e prazo de entrega.</li><li>O começo da obra, que a imprensa também prevê para 2027.</li></ul>
<p>Veja também <a href="{R}blog/quanto-custa-o-m2-na-barra-da-tijuca/">quanto custa o m² na Barra</a>.</p>''',f=[ADEMI,NEO,MARINO,"Materiais de venda do Península Collection e do Progress, consultados em dezembro de 2026. Preços e prazos podem mudar."]),

dict(slug="barra-ou-peninsula",img="villagemall-entrada",alt="Entrada do VillageMall na Barra da Tijuca",
t="Península ou entorno do VillageMall: onde morar na Barra",
d="Bairro fechado com trilhas e parques ou vida a pé perto do shopping? Compare a Península com o entorno do VillageMall, na Barra da Tijuca.",
c=lambda R:f'''<p class="lead">As duas regiões são vizinhas, ficam à beira da Lagoa da Tijuca e atraem famílias em busca de plantas grandes. A diferença está em como se vive nelas.</p>
<h2>Península: a natureza dentro do bairro</h2><p>É um bairro planejado de 780 mil m², com apenas 8% de área construída. Há trilhas, parques, quadras e um centro comercial próprio. Combina com quem quer que as crianças circulem dentro do bairro e não se importa de sair de carro para o resto.</p>
<h2>Entorno do VillageMall: a cidade na porta</h2><p>Aqui a Avenida das Américas está na frente. Restaurantes, teatro, cinema, supermercado e BRT ficam a pé. Combina com quem trabalha na região, sai bastante à noite ou quer depender menos do carro.</p>
<h2>Lado a lado</h2>{tab(["","Península","Entorno do VillageMall"],[["Ambiente","Bairro planejado, com parques e trilhas","Eixo comercial, com mais movimento"],["A pé","Áreas verdes e comércio do próprio bairro","Shopping, gastronomia, mercado e BRT"],["Oferta de novos","Poucos terrenos restantes","Village Residences previsto para 2027"],["Ponto de atenção","Mais dependência do carro","Trânsito da Avenida das Américas"]])}
<h2>A Multiplan construiu nos dois lados</h2><p>A empresa que vai fazer o Village Residences também assinou dois condomínios na Península: o Península Green e o Royal Green Península, entregue em 2009. Antes deles veio o Barra Golden Green, na orla.</p>
<h2>Como decidir</h2><p>Faça o teste de um sábado comum. Se o programa da família é parque e bicicleta, comece pela Península. Se é almoço fora e cinema, olhe o entorno do shopping. Depois compare o condomínio e o tempo até a escola, que pesam todo mês.</p>''',f=[PEN,GG,L("https://www2.multiplan.com.br/en/node/521","Multiplan, Royal Green Península")]),
]

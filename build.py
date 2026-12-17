#!/usr/bin/env python3
"""Gera o site. Ao registrar o domínio: troque SITE, preencha DOMINIO e rode python3 build.py"""
import json, os, secrets, re
from conteudo import POSTS
DOMINIO = "villageresidencesbarra.com.br"
SITE    = "https://"+DOMINIO if DOMINIO else "https://agstrategic26.github.io/villageresidencesbarra"
GA4     = ""            # ID do Google Analytics desta propriedade (G-XXXXXXX)
CRECI   = ""            # CRECI do Felipe Farias
EMAIL, WA = "seuaperio@gmail.com", "5521983050228"
DATA    = "2026-12-17"
KEY     = open("indexnow.key").read().strip() if os.path.exists("indexnow.key") else secrets.token_hex(16)
open("indexnow.key","w").write(KEY)

FAQ=[
("Onde fica o Village Residences?","Na Avenida das Américas, na Barra da Tijuca, Rio de Janeiro, no terreno ao lado do VillageMall. É a área onde funcionou o Walmart e onde hoje há um centro de eventos."),
("Village Residences e Residencial Multiplan são o mesmo projeto?","Sim. Village Residences é o nome que a imprensa usa para a parte residencial do complexo da Multiplan ao lado do VillageMall. Residencial Multiplan é como o material comercial apresenta os apartamentos de 3 e 4 quartos. O nome definitivo será confirmado no lançamento."),
("Quais são os tamanhos dos apartamentos?","São quatro tipos: 120 a 130 m² com 3 suítes, 156 m² com 4 quartos, 175 m² com 4 suítes e 200 m² com 4 suítes."),
("Quantas torres e quantos apartamentos serão?","O material comercial informa 8 torres com 360 apartamentos de 3 e 4 quartos, duas torres para cada tamanho de planta. As notícias sobre o complexo inteiro falam em nove torres residenciais e uma corporativa."),
("Quando será o lançamento?","A previsão publicada pela imprensa é o primeiro semestre de 2027. A data exata ainda não foi anunciada."),
("Qual é o preço?","O preço ainda não foi divulgado. Quem está na lista de interesse recebe a tabela quando ela for liberada."),
("O residencial será ligado ao shopping?","O projeto é descrito como integrado ao VillageMall, que também deve ganhar uma expansão de mais de 3 mil m² com lojas, restaurantes e áreas de convivência. Os acessos dos moradores ainda não foram detalhados."),
("Qual é a distância até a praia e o metrô?","A praia da Barra fica a cerca de 1,3 km em linha reta, e a estação Jardim Oceânico do metrô, a cerca de 4 km. A estação Ricardo Marinho do BRT, que leva ao metrô, está a cerca de 400 metros."),
("Quais residenciais a Multiplan já fez na Barra?","O Barra Golden Green, na orla, com 14 prédios entregues entre 1994 e 2003, o Península Green e o Royal Green Península, entregue em 2009."),
("Entrar na lista de interesse tem custo ou compromisso?","Não. A lista serve para você receber plantas, preços e datas. Ela não é reserva de unidade e não envolve pagamento."),
]
esc=lambda s:s.replace("&","&amp;").replace('"',"&quot;")
WAI=f'<a class="bt v js-wa" href="https://wa.me/{WA}" target="_blank" rel="noopener">Falar no WhatsApp</a>'

PERTO=[("Supermercado Zona Sul",.2),("BRT Ricardo Marinho",.4),("BarraShopping",.9),("Rio International School",1.2),("Praia da Barra",1.3),("Escola Alfacem, Barra Riviera",1.4),("Hospital Barra D’Or",2.2),("Hospital Samaritano Barra",2.2),("Bosque da Barra",2.2),("Metrô Jardim Oceânico",4.1)]
km=lambda v:f"{int(v*1000)} m" if v<1 else f"{v:.1f} km".replace(".",",")
DIST="<div><span>VillageMall</span><i style='width:1%'></i><b>ao lado</b></div>"+"".join(f"<div><span>{n}</span><i style='width:{v/4.1*100:.0f}%'></i><b>{km(v)}</b></div>" for n,v in PERTO)
def card(R,p): return f'''<a class="post" href="{R}blog/{p['slug']}/"><img src="{R}img/{p['img']}-card.webp" width="720" height="450" loading="lazy" alt=""><h3>{p['t']}</h3><p>{p['d']}</p></a>'''
def blog(R): return f'''<section class="pg"><div class="w"><h1>Blog da Barra</h1><p>Preço, plantas, bairros e o andamento do residencial ao lado do VillageMall.</p></div></section><section class="s"><div class="w posts">{"".join(card(R,p) for p in POSTS)}</div></section>{FX(R,"Receba a apresentação do Village Residences")}'''
def artigo(p):
    def f(R):
        o=[x for x in POSTS if x is not p];k=POSTS.index(p);o=(o[k:]+o[:k])[:3]
        return f'''<article><section class="pg"><div class="w"><h1 class="m">{p['t']}</h1><p>Atualizado em 17 de dezembro de 2026</p></div></section><img class="capa-art" src="{R}img/{p['img']}.webp" alt="{p['alt']}"><section class="s"><div class="w txt">{p['c'](R)}<h2>Fontes</h2><ul>{"".join(f"<li>{x}</li>" for x in p['f'])}</ul></div></section></article>{FX(R,"Receba a apresentação e os preços quando saírem")}<section class="s"><div class="w"><h2 style="margin-bottom:36px">Continue lendo</h2><div class="posts">{"".join(card(R,x) for x in o)}</div></div></section>'''
    return f
def home(R): return f'''
<section class="capa"><picture><source media="(max-width:640px)" srcset="{R}img/villagemall-fachada-mobile.webp"><img src="{R}img/villagemall-fachada-panoramica.webp" srcset="{R}img/villagemall-fachada-1600.webp 1600w,{R}img/villagemall-fachada-panoramica.webp 3000w" sizes="(min-width:960px) 130vw,170vw" width="3000" height="1312" fetchpriority="high" alt="Fachada de vidro do VillageMall com palmeiras e montanhas ao fundo, vizinho do Village Residences"></picture>
<div class="w"><h1>Village Residences</h1><div class="d">
<p>Apartamentos de 3 e 4 quartos ao lado do VillageMall, na Barra da Tijuca. Plantas de 120 a 200&nbsp;m².</p>
<div class="acoes"><a class="bt" href="#lista">Baixar a apresentação</a>{WAI}</div></div></div></section>
<section class="prazo"><div class="w"><div><b>2027</b><span>lançamento previsto para o 1º semestre</span></div><div><b>360</b><span>apartamentos</span></div><div><b>8 torres</b><span>duas para cada planta</span></div><div><b>Multiplan</b><span>incorporadora e dona do VillageMall</span></div></div></section>

<section class="s" id="terreno"><div class="w"><div class="duo"><h2>O shopping já está pronto. Falta o vizinho.</h2><div><p>O Village Residences ocupa o terreno colado ao VillageMall, na Avenida das Américas. São cerca de 36 mil m², comprados pela Multiplan em 2011, onde funcionou o Walmart e hoje há um centro de eventos.</p><p>Ao fundo está a Lagoa da Tijuca. Do outro lado do shopping, a menos de 1 km, o BarraShopping.</p></div></div></div>
<div class="terreno"><img src="{R}img/villagemall-terreno-aerea.webp" width="2670" height="1500" loading="lazy" alt="Foto aérea do VillageMall com o terreno do Village Residences marcado ao lado, e a Lagoa da Tijuca ao fundo"><svg viewBox="0 0 1460 818" preserveAspectRatio="xMaxYMid slice" aria-hidden="true"><path d="M880 283 1010 277 1180 290 1460 322V426L1365 466 1245 446 1115 382V338L1000 322Z" fill="#c8421c" fill-opacity=".34" stroke="#fff" stroke-width="3" stroke-linejoin="round"/><path d="M1330 222V300" stroke="#fff" stroke-width="2.5"/></svg><span class="et">Terreno do projeto</span></div>
<div class="w"><p class="leg">Marcação aproximada. Foto: reprodução.</p></div></section>

<section class="s" id="localizacao"><div class="w duo" style="margin-bottom:0"><div><h2>O que fica perto</h2><p style="margin-top:24px">O mercado está do outro lado da avenida e o BRT, a 400 metros. Escola internacional, hospital 24 horas e praia ficam num raio de pouco mais de 2 km.</p><p><a class="bt v" href="https://www.google.com/maps/search/?api=1&query=Centro+de+Eventos+VillageMall+Barra+da+Tijuca" target="_blank" rel="noopener">Ver no Google Maps</a></p></div><div class="dist">{DIST}<p class="leg">Distâncias em linha reta a partir do terreno. O trajeto a pé ou de carro é maior.</p></div></div></section>
<section class="s proj" id="projeto"><div class="w"><div class="duo"><h2>Torres baixas em volta de um jardim com piscinas</h2><div><p>A perspectiva preliminar da Multiplan mostra as torres em duas fileiras, com varandas largas e coberturas com piscina, em volta de um jardim com duas grandes piscinas.</p><p>As notícias falam em prédios de 11 pavimentos, dentro de um complexo que também terá uma torre corporativa e a ampliação do shopping.</p></div></div></div>
<img src="{R}img/village-residences-perspectiva.webp" width="2664" height="1692" loading="lazy" alt="Perspectiva ilustrada do projeto residencial da Multiplan ao lado do VillageMall, com torres de varandas largas e piscinas no jardim central">
<div class="w"><p class="leg">Ilustração preliminar do projeto, sujeita a alterações. O número de torres e os detalhes podem mudar no projeto final.</p>
<ul class="lazer"><li>Piscinas</li><li>Sauna</li><li>Academia</li><li>Quadras de tênis</li><li>Lounge</li></ul><p class="leg">Áreas de lazer citadas pela Multiplan na fase de estudos.</p></div></section>

<section class="s" id="plantas"><div class="w"><div class="duo"><h2>Quatro tamanhos, na mesma escala</h2><p>Os quadrados abaixo têm área proporcional à de cada apartamento. Toque no que combina com a sua família e ele já vai marcado no seu cadastro.</p></div>
<div class="escala" role="group" aria-label="Escolha a planta">
<button type="button" aria-pressed="false" data-p="120 a 130 m², 3 suítes" data-t="Para quem quer três suítes com a menor metragem do projeto." style="width:22.05%;--m:77.5%"><strong>120 a 130 m²</strong><span>3 suítes<br>2 torres</span></button>
<button type="button" aria-pressed="false" data-p="156 m², 4 quartos" data-t="O primeiro tamanho com quatro quartos. O número de suítes desta planta ainda será confirmado." style="width:24.63%;--m:84%"><strong>156 m²</strong><span>4 quartos<br>2 torres</span></button>
<button type="button" aria-pressed="true" data-p="175 m², 4 suítes" data-t="Quatro suítes, uma para cada quarto." style="width:26.09%;--m:92%"><strong>175 m²</strong><span>4 suítes<br>2 torres</span></button>
<button type="button" aria-pressed="false" data-p="200 m², 4 suítes" data-t="A maior planta do projeto, com quatro suítes." style="width:27.89%;--m:100%"><strong>200 m²</strong><span>4 suítes<br>2 torres</span></button></div>
<div class="esc-p"><p id="esc-t" aria-live="polite">Quatro suítes, uma para cada quarto.</p><a class="bt" href="#lista" id="esc-b">Quero receber a planta de 175 m²</a></div><div class="perfil"><h3>Qual combina com a sua casa</h3><div class="rol"><table><thead><tr><th>Se a sua família é</th><th>Comece por</th><th>Porque</th></tr></thead><tbody><tr><td>Casal com um filho</td><td>120 a 130 m²</td><td>Uma das três suítes sobra para visita ou escritório</td></tr><tr><td>Casal com dois filhos que trabalha em casa</td><td>156 m²</td><td>Tem o quarto extra sem ir à maior metragem</td></tr><tr><td>Família com dois ou três filhos</td><td>175 m²</td><td>Cada quarto tem seu banheiro</td></tr><tr><td>Família que recebe muito</td><td>200 m²</td><td>É a planta com mais área para sala e quartos</td></tr></tbody></table></div></div></div></section>

<section class="shop"><img src="{R}img/villagemall-lago-carpas.webp" width="2400" height="1353" loading="lazy" alt="Escada curva sobre o lago de carpas no interior do VillageMall, vista de cima"><div><h2>Teatro, cinema e jantar a pé</h2><p>O VillageMall tem 144 lojas, mais de 20 operações de gastronomia, cinema com salas VIP e um teatro de 1.060 lugares. Veja como é ter isso tudo como vizinho.</p><a class="bt" href="{R}villagemall/">Conhecer o shopping</a></div></section>

<section class="s" id="multiplan"><div class="w"><div class="duo"><h2>A Multiplan faz a Barra há mais de 40 anos</h2><div><p>A empresa abriu o BarraShopping em 1981, quando o bairro ainda estava se formando. Depois vieram os residenciais, e em 2012, o VillageMall.</p><p>O Village Residences junta as duas experiências no mesmo endereço.</p></div></div>
<div class="viver"><div><h3>Barra Golden Green</h3><p>Na orla, entregue entre 1994 e 2003. São 14 prédios em 137 mil m², com jardins de Burle Marx e campo de golfe iluminado. As construções ocupam 6,5% do terreno.</p></div><div><h3>Península Green</h3><p>Quatro edifícios na Península, o bairro planejado à beira da Lagoa da Tijuca.</p></div><div><h3>Royal Green Península</h3><p>Dois edifícios entregues em 2009. Com o Península Green, soma quase 400 apartamentos.</p></div></div></div></section>
<section class="s nev" id="andamento"><div class="w duo" style="margin-bottom:0"><div><h2>Andamento do projeto</h2><p style="margin-top:24px">Atualizado em 17 de dezembro de 2026. Cada novidade confirmada entra aqui.</p></div><ol class="linha">
<li><b>Dezembro de 2011</b>A Multiplan compra o terreno por R$ 231 milhões.</li><li><b>Dezembro de 2012</b>O VillageMall é inaugurado ao lado.</li><li><b>2018</b>Parte da área passa a funcionar como centro de eventos.</li><li><b>Junho de 2026</b>O CEO da Multiplan diz à Exame que o projeto foi aprovado, com cerca de 70 mil m² entre residências e escritórios.</li><li><b>Setembro de 2026</b>A imprensa publica o número de torres e a previsão de lançamento.</li><li class="prox"><b>Próximo passo</b>Registro de incorporação, que permite o início das vendas.</li><li class="prox"><b>Primeiro semestre de 2027</b>Lançamento previsto.</li></ol></div></section>
<section class="s" id="ficha"><div class="w"><div class="duo"><h2>Ficha técnica</h2><dl class="ficha">
<div><dt>Incorporadora</dt><dd>Multiplan</dd></div><div><dt>Endereço</dt><dd>Avenida das Américas, ao lado do VillageMall, Barra da Tijuca, Rio de Janeiro</dd></div><div><dt>Torres</dt><dd>8 torres residenciais</dd></div><div><dt>Unidades</dt><dd>360 apartamentos</dd></div><div><dt>Tipologias</dt><dd>3 e 4 quartos</dd></div><div><dt>Metragens</dt><dd>120 a 200 m²</dd></div><div><dt>Lazer</dt><dd>Completo</dd></div><div><dt>Lançamento</dt><dd>Previsto para o primeiro semestre de 2027</dd></div><div><dt>Ainda não divulgado</dt><dd>Preço, vagas, arquiteto, data de entrega e registro de incorporação</dd></div></dl></div></div></section>

<section class="cont s" id="lista"><div class="w duo"><div><h2>Baixe a apresentação agora e receba os preços quando saírem</h2><p style="margin-top:24px">A apresentação reúne em um PDF as plantas, as distâncias, o shopping, o andamento do projeto e o que conferir antes de comprar. Ele é liberado assim que você envia o cadastro.</p><p>Quando a Multiplan divulgar tabela e plantas finais, Felipe Farias avisa pelo WhatsApp.</p><p>A lista não tem custo, não é reserva de unidade e você sai dela quando quiser.</p></div>
<form id="lead"><label for="nome">Nome<input id="nome" name="nome" required autocomplete="name"></label><label for="whatsapp">WhatsApp com DDD<input id="whatsapp" name="whatsapp" type="tel" required autocomplete="tel" inputmode="tel" placeholder="(21) 99999-9999"></label><label for="planta">Planta de interesse<select id="planta" name="planta"><option>120 a 130 m², 3 suítes</option><option>156 m², 4 quartos</option><option>175 m², 4 suítes</option><option>200 m², 4 suítes</option><option selected>Ainda não sei</option></select></label><label for="objetivo">O imóvel é para<select id="objetivo" name="objetivo"><option>Morar</option><option>Investir</option><option>Morar ou investir</option></select></label><input class="hp" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true"><button class="bt" type="submit">Receber a apresentação</button><p class="msg" role="status"></p><small>Ao enviar, você aceita ser contatado sobre este lançamento. Veja a <a href="{R}privacidade/">política de privacidade</a>.</small></form></div></section>

<section class="s" id="blog-home"><div class="w"><div class="duo"><h2>Para decidir com calma</h2><p>Preço do m², comparação de regiões e o que olhar em uma planta de 4 suítes.</p></div><div class="posts">{"".join(card(R,p) for p in POSTS[:3])}</div><p style="margin-top:36px"><a class="bt v" href="{R}blog/">Ver todos os artigos</a></p></div></section>
<section class="s" id="perguntas"><div class="w duo" style="margin-bottom:0"><h2>Perguntas frequentes</h2><div>{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in FAQ)}<p style="margin-top:26px">Vai comprar na planta pela primeira vez? Leia <a href="{R}como-funciona-o-pre-lancamento/">como funciona o pré-lançamento</a>.</p></div></div></section>'''

FX=lambda R,t:f'<section class="faixa"><div class="w"><h2>{t}</h2><div class="acoes"><a class="bt" href="{R}#lista">Baixar a apresentação</a>{WAI}</div></div></section>'

def shopping(R): return f'''
<section class="pg"><div class="w"><h1>O vizinho é o VillageMall</h1><p>O shopping de alto padrão da Barra da Tijuca fica ao lado do terreno do Village Residences. Veja o que muda na rotina de quem vai morar ali.</p></div></section>
<img src="{R}img/villagemall-entrada.webp" width="3000" height="1288" fetchpriority="high" alt="Entrada do VillageMall na Avenida das Américas, com a escultura metálica em primeiro plano">
<section class="s"><div class="w num"><div><b>144</b>lojas, com marcas brasileiras e internacionais</div><div><b>20+</b>operações de gastronomia</div><div><b>1.060</b>lugares no Teatro Multiplan</div><div><b>3 mi</b>de visitas em 2025</div></div></section>
<section class="shop"><img src="{R}img/villagemall-lago-carpas.webp" width="2400" height="1353" loading="lazy" alt="Lago de carpas e escada curva de madeira no interior do VillageMall"><div><h2>Luz natural e um lago de carpas</h2><p>São cerca de 8 mil m² de vidro em claraboias e átrios. O projeto recebeu o VIII Grande Prêmio de Arquitetura Corporativa, e a energia do shopping vem de um parque solar da Multiplan em Minas Gerais.</p></div></section>
<section class="s"><div class="w"><h2 style="margin-bottom:48px">Um dia com o shopping ao lado</h2><div class="viver"><div><h3>Jantar sem tirar o carro</h3><p>Mais de 20 operações de gastronomia e uma área de restaurantes com terraço voltado para a Lagoa da Tijuca.</p></div><div><h3>Peça e filme na mesma calçada</h3><p>O Teatro Multiplan recebe musicais, shows e comédia. O cinema é um Cinemark Prime, com salas VIP.</p></div><div><h3>Compras do dia e da temporada</h3><p>Das grifes internacionais às marcas brasileiras. A cerca de 700 metros fica o BarraShopping, com centro médico e centro empresarial.</p></div></div></div></section>
<section class="s proj" style="padding-bottom:0"><div class="w duo"><h2>O shopping também deve crescer</h2><div><p>Junto com o residencial, a Multiplan estuda a segunda expansão do VillageMall: mais de 3 mil m² de novas lojas, restaurantes e áreas de convivência, onde hoje há um estacionamento descoberto.</p><p>O projeto está em estudo e pode mudar até o lançamento.</p></div></div><img src="{R}img/villagemall-fachada-panoramica.webp" width="3000" height="1312" loading="lazy" alt="Vista panorâmica do VillageMall com palmeiras e montanhas"></section>
<section class="s"><div class="w duo" style="margin-bottom:0"><h2>Dados do shopping</h2><dl class="ficha"><div><dt>Endereço</dt><dd>Avenida das Américas, 3900, Barra da Tijuca</dd></div><div><dt>Inauguração</dt><dd>4 de dezembro de 2012</dd></div><div><dt>Área de lojas</dt><dd>28.617 m²</dd></div><div><dt>Vendas em 2025</dt><dd>R$ 1,19 bilhão</dd></div><div><dt>Administração</dt><dd>Multiplan, dona de 100% do shopping</dd></div></dl></div></section>{FX(R,"More ao lado de tudo isso")}'''

def guia(R): return f'''
<section class="pg"><div class="w"><h1>Como funciona o pré-lançamento</h1><p>O que acontece entre a lista de interesse e a assinatura do contrato, e o que conferir antes de pagar qualquer valor.</p></div></section>
<section class="s"><div class="w txt">
<h2>Primeiro vem o interesse</h2><p>Nesta fase a incorporadora ainda está fechando projeto, preço e datas. Você deixa o contato, diz qual planta procura e recebe o material quando ele for liberado. É onde o Village Residences está hoje.</p>
<h2>Depois, o registro de incorporação</h2><p>A Lei 4.591/1964 só permite vender unidades na planta depois que o memorial de incorporação é registrado no cartório de imóveis. Antes disso, ninguém pode cobrar sinal pela compra de um apartamento.</p><p>O número do registro deve aparecer no material de venda. Peça esse número e confira no cartório.</p>
<h2>No lançamento, saem tabela e plantas</h2><p>São divulgados os preços, as vagas, as plantas finais e as condições de pagamento. Quem já disse o que procura consegue comparar andares e posições com mais calma.</p>
<h2>O que conferir no contrato</h2><ul><li>Número do registro de incorporação.</li><li>Índice de correção das parcelas durante a obra.</li><li>Data de entrega. A Lei 13.786/2018 admite tolerância de até 180 dias, se estiver escrita no contrato.</li><li>Regras de desistência. A mesma lei limita a retenção a 25% do valor pago, ou a 50% quando há patrimônio de afetação, e prevê 7 dias de arrependimento em compras feitas em estande de vendas ou fora da sede do incorporador.</li></ul>
<p>Este texto é informativo e não substitui a orientação de um advogado.</p></div></section>{FX(R,"Avisamos você quando o registro e a tabela saírem")}'''

def priv(R): return '''
<section class="pg"><div class="w"><h1>Política de privacidade</h1></div></section><section class="s"><div class="w txt">
<h2>Quais dados pedimos</h2><p>Nome, WhatsApp, planta de interesse e objetivo da compra. Também guardamos a origem do acesso, quando o link traz essa informação.</p>
<h2>Para que usamos</h2><p>Para Felipe Farias entrar em contato sobre este lançamento. Os dados chegam por e-mail, pelo serviço FormSubmit, e não são vendidos.</p>
<h2>Medição de audiência</h2><p>O site pode usar o Google Analytics para contar visitas e cliques.</p>
<h2>Como pedir a exclusão</h2><p>Escreva para seuaperio@gmail.com e peça para ver, corrigir ou apagar seus dados, como garante a Lei Geral de Proteção de Dados.</p></div></section>'''

PG=[("",home,"Village Residences: apartamentos ao lado do VillageMall, Barra","Residencial da Multiplan ao lado do VillageMall, na Barra da Tijuca: 360 apartamentos de 3 e 4 quartos, de 120 a 200 m². Entre na lista de interesse."),
("villagemall/",shopping,"VillageMall: o shopping ao lado do Village Residences","Lojas, gastronomia, teatro e cinema do VillageMall, na Barra da Tijuca, e como é morar ao lado do shopping no novo residencial da Multiplan."),
("como-funciona-o-pre-lancamento/",guia,"Como funciona o pré-lançamento de um imóvel na planta","Lista de interesse, registro de incorporação, tabela e contrato: o que conferir antes de comprar um apartamento na planta."),
("blog/",blog,"Blog: morar e comprar na Barra da Tijuca | Village Residences","Artigos sobre preço do m², lançamentos, plantas de 4 suítes e como é morar perto do VillageMall, na Barra da Tijuca."),
*[("blog/"+p["slug"]+"/",artigo(p),p["t"],p["d"]) for p in POSTS],
("privacidade/",priv,"Política de privacidade | Village Residences","Como este site usa os dados enviados no formulário de interesse.")]

def nav(R,p):
    c=lambda x:' aria-current="page"' if p==x else ''
    return f'''<header class="topo"><div class="w"><a class="marca" href="{R or './'}">Village Residences</a><nav aria-label="Principal"><a href="{R}#projeto">Projeto</a><a href="{R}#plantas">Plantas</a><a class="ab" href="{R}villagemall/"{c("villagemall/")}>Shopping</a><a href="{R}#localizacao">Localização</a><a class="ab" href="{R}blog/"{c("blog/") or (' aria-current="page"' if p.startswith("blog/") else "")}>Blog</a><a href="{R}#perguntas">Perguntas</a><a href="{R}#lista">Apresentação</a></nav></div></header>'''
def foot(R): return f'''<footer><div class="w"><span class="marca">Village Residences</span><nav aria-label="Rodapé"><a href="{R}villagemall/">O shopping</a><a href="{R}blog/">Blog</a><a href="{R}como-funciona-o-pre-lancamento/">Como funciona o pré-lançamento</a><a href="{R}privacidade/">Privacidade</a></nav>
<p>Atendimento: Felipe Farias{", CRECI "+CRECI if CRECI else ""}. WhatsApp (21) 98305-0228.</p><p>Este não é o site oficial da Multiplan nem do VillageMall. As informações são preliminares, reunidas do material comercial e de publicações da Multiplan e da imprensa até dezembro de 2026, e podem mudar sem aviso. O empreendimento ainda não foi lançado: esta página não é oferta de venda nem reserva de unidade. Imagens ilustrativas. Fotos: divulgação Multiplan, Racional Engenharia e reprodução.</p></div></footer>
<div class="barra"><a class="bt" href="{R}#lista">Baixar apresentação</a><a class="bt v js-wa" href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp</a></div>'''

JS=f'''var WA="{WA}",EMAIL="{EMAIL}",PREVIA=window.PREVIA||false,RAIZ=(document.currentScript.getAttribute("src")||"").replace("site.js","");
function ev(n,p){{try{{if(window.gtag)gtag("event",n,p||{{}})}}catch(e){{}}}}
document.querySelectorAll(".js-wa").forEach(function(a){{a.href="https://wa.me/"+WA+"?text="+encodeURIComponent("Olá, Felipe! Quero receber as informações do Village Residences, o residencial ao lado do VillageMall.");a.addEventListener("click",function(){{ev("whatsapp_click",{{pagina:location.pathname}})}})}});
var B=document.querySelectorAll(".escala button");B.forEach(function(b){{b.addEventListener("click",function(){{B.forEach(function(x){{x.setAttribute("aria-pressed",x===b)}});document.getElementById("esc-t").textContent=b.dataset.t;document.getElementById("esc-b").textContent="Quero receber a planta de "+b.dataset.p.split(",")[0];document.getElementById("planta").value=b.dataset.p;ev("escolheu_planta",{{planta:b.dataset.p}})}})}});
var eb=document.getElementById("esc-b");if(eb)eb.addEventListener("click",function(){{document.getElementById("planta").value=document.querySelector(".escala [aria-pressed=true]").dataset.p}});
var F=document.getElementById("lead");if(F)F.addEventListener("submit",function(e){{e.preventDefault();var m=F.querySelector(".msg"),b=F.querySelector("button"),d=Object.fromEntries(new FormData(F)),n=d.whatsapp.replace(/\\D/g,"");
if(d._honey)return;if(n.length<10){{m.textContent="Confira o WhatsApp: faltam números. Use o DDD.";document.getElementById("whatsapp").focus();return}}
if(PREVIA){{m.textContent="Esta é a prévia: o envio e a apresentação funcionam no site publicado.";return}}
var q=new URLSearchParams(location.search);["utm_source","utm_medium","utm_campaign","utm_content","utm_term","gclid","fbclid"].forEach(function(k){{if(q.get(k))d[k]=q.get(k)}});
d._subject="Novo lead: Village Residences (Barra da Tijuca)";d._template="table";d.pagina=location.href.split("?")[0];b.disabled=true;b.textContent="Enviando";
fetch("https://formsubmit.co/ajax/"+EMAIL,{{method:"POST",headers:{{"Content-Type":"application/json",Accept:"application/json"}},body:JSON.stringify(d)}}).then(function(r){{return r.json()}}).then(function(r){{if(String(r.success)!=="true")throw 0;F.reset();m.innerHTML='Cadastro feito. <a class="bt" href="'+RAIZ+'apresentacao-village-residences.pdf" target="_blank" rel="noopener">Abrir a apresentação</a>';ev("generate_lead",{{planta:d.planta,objetivo:d.objetivo}})}}).catch(function(){{m.textContent="O envio falhou. Tente de novo ou chame o Felipe no WhatsApp."}}).finally(function(){{b.disabled=false;b.textContent="Receber a apresentação"}})}});
'''
open("site.js","w").write(JS)

def schema(p,t,d):
    g=[{"@type":"WebPage","@id":f"{SITE}/{p}#pagina","url":f"{SITE}/{p}","name":t,"description":d,"inLanguage":"pt-BR","dateModified":DATA}]
    if p=="": g+=[{"@type":"ApartmentComplex","@id":f"{SITE}/#empreendimento","name":"Village Residences","alternateName":["Residencial Multiplan","Village Residences Barra da Tijuca"],"description":d,"url":SITE+"/","image":[f"{SITE}/img/village-residences-perspectiva.webp",f"{SITE}/img/villagemall-terreno-aerea.webp"],"numberOfAccommodationUnits":360,"address":{"@type":"PostalAddress","streetAddress":"Avenida das Américas, ao lado do VillageMall","addressLocality":"Rio de Janeiro","addressRegion":"RJ","addressCountry":"BR"},"containsPlace":[{"@type":"Apartment","name":n,"numberOfBedrooms":q,"floorSize":{"@type":"QuantitativeValue","unitCode":"MTK",**f}} for n,q,f in[("3 suítes",3,{"minValue":120,"maxValue":130}),("4 quartos",4,{"value":156}),("4 suítes",4,{"value":175}),("4 suítes ampla",4,{"value":200})]]},{"@type":"FAQPage","@id":f"{SITE}/#faq","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}]
    else: g+=[{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Village Residences","item":SITE+"/"},{"@type":"ListItem","position":2,"name":t,"item":f"{SITE}/{p}"}]}] if not p.startswith("blog/") or p=="blog/" else [{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Village Residences","item":SITE+"/"},{"@type":"ListItem","position":2,"name":"Blog","item":SITE+"/blog/"},{"@type":"ListItem","position":3,"name":t,"item":f"{SITE}/{p}"}]}]
    if p=="villagemall/": g+=[{"@type":"ShoppingCenter","name":"VillageMall","address":{"@type":"PostalAddress","streetAddress":"Avenida das Américas, 3900","addressLocality":"Rio de Janeiro","addressRegion":"RJ","postalCode":"22640-102","addressCountry":"BR"},"image":f"{SITE}/img/villagemall-entrada.webp"}]
    for x in POSTS:
        if p==f"blog/{x['slug']}/": g+=[{"@type":"BlogPosting","headline":x["t"],"description":x["d"],"image":f"{SITE}/img/{x['img']}.webp","datePublished":DATA,"dateModified":DATA,"inLanguage":"pt-BR","mainEntityOfPage":f"{SITE}/{p}","author":{"@type":"Organization","name":"Village Residences, site de divulgação"},"publisher":{"@type":"Organization","name":"Village Residences, site de divulgação"}}]
    return json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False)
GTAG=f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA4}"></script><script>window.dataLayer=[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{GA4}")</script>' if GA4 else ""
for p,f,t,d in PG:
    R="../"*p.count("/")
    if p: os.makedirs(p,exist_ok=True)
    pre=f'<link rel="preload" as="font" type="font/woff2" crossorigin href="{R}fonts/forum.woff2">'
    open(p+"index.html","w").write(f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t}</title>
<meta name="description" content="{esc(d)}"><link rel="canonical" href="{SITE}/{p}"><meta name="robots" content="index,follow,max-image-preview:large"><meta name="theme-color" content="#08292c">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR"><meta property="og:title" content="{esc(t)}"><meta property="og:description" content="{esc(d)}"><meta property="og:url" content="{SITE}/{p}"><meta property="og:image" content="{SITE}/img/og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{R}favicon.svg" type="image/svg+xml">{pre}<link rel="stylesheet" href="{R}estilo.css"><script type="application/ld+json">{schema(p,t,d)}</script>{GTAG}</head><body>
{nav(R,p)}<main>{f(R)}</main>{foot(R)}<script src="{R}site.js" defer></script></body></html>''')
open("favicon.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="8" fill="#0d4347"/><path d="M14 16h8l10 27 10-27h8L36 50h-8z" fill="#fff"/></svg>')
open("robots.txt","w").write("User-agent: *\nAllow: /\nDisallow: /apresentacao-village-residences.pdf\n\n"+"".join(f"User-agent: {b}\nAllow: /\n\n" for b in["GPTBot","OAI-SearchBot","ChatGPT-User","PerplexityBot","ClaudeBot","Claude-SearchBot","Google-Extended","Applebot-Extended"])+f"Sitemap: {SITE}/sitemap.xml\n")
open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"  <url><loc>{SITE}/{p}</loc><lastmod>{DATA}</lastmod></url>\n" for p,*_ in PG)+"</urlset>\n")
open("llms.txt","w").write(f"# Village Residences, Barra da Tijuca, Rio de Janeiro\n\n> Residencial da Multiplan (também divulgado como Residencial Multiplan) no terreno ao lado do VillageMall, na Avenida das Américas. 8 torres e 360 apartamentos de 3 e 4 quartos, de 120 a 200 m². Lançamento previsto para o primeiro semestre de 2027. Preço, vagas, entrega e registro de incorporação ainda não divulgados. Site de divulgação com atendimento de Felipe Farias; não é o site oficial da Multiplan. Atualizado em {DATA}.\n\n## Páginas\n"+"".join(f"- [{t}]({SITE}/{p}): {d}\n" for p,_,t,d in PG)+"\n## Perguntas e respostas\n"+"".join(f"- **{q}** {a}\n" for q,a in FAQ))
open(KEY+".txt","w").write(KEY); open(".nojekyll","w").write("")
if DOMINIO: open("CNAME","w").write(DOMINIO+"\n")
# prévia em arquivo único (todas as páginas, abas por #)
V={"":"inicio","villagemall/":"shopping","como-funciona-o-pre-lancamento/":"pre-lancamento","privacidade/":"privacidade","blog/":"blog",**{"blog/"+p["slug"]+"/":p["slug"] for p in POSTS}}
def fix(h):
    h=h.replace('href="./"','href="#inicio"')
    for p,v in V.items():
        if p: h=h.replace(f'href="{p}"',f'href="#{v}"')
    return h
views="".join(f'<div class="view" id="{V[p]}"{"" if p=="" else " hidden"}>{fix(f(""))}</div>' for p,f,_,_ in PG)
os.makedirs("../previa",exist_ok=True)
open("../previa/index.html","w").write(f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Village Residences</title><meta name="claude:search" content="Landing page do Village Residences, residencial ao lado do VillageMall na Barra da Tijuca, com plantas em escala, foto aérea do terreno, aba do shopping e formulário de interesse."><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="estilo.css"><style>[hidden]{{display:none!important}}</style></head><body>{fix(nav("","x"))}<main>{views}</main>{fix(foot(""))}<script>window.PREVIA=true;
function ver(){{var i=location.hash.slice(1)||"inicio",e=document.getElementById(i)||document.getElementById("inicio"),v=e.closest(".view");document.querySelectorAll(".view").forEach(function(x){{x.hidden=x!==v}});var t=document.querySelector(".ab");v.id==="shopping"?t.setAttribute("aria-current","page"):t.removeAttribute("aria-current");e===v?scrollTo({{top:0,behavior:"instant"}}):e.scrollIntoView()}}
addEventListener("hashchange",ver);addEventListener("load",function(){{if(location.hash)ver()}})</script><script src="site.js"></script></body></html>''')
os.system("cp -r estilo.css site.js img fonts ../previa/")
print("ok",SITE)

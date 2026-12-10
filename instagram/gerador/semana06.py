"""Conteúdo novo para 15–21/12/2026: 3 posts, 3 Reels, 14 dicas e 14 produtos para stories, teasers.
Produtos inéditos (nenhum PROD já usado nem variação de cor de um usado). Reels com estilo(20), (21), (22)."""
import json, sys
from pathlib import Path
from layouts import *
from reel import bg, build, estilo
from reels_semana01 import top3, dica
from semana01 import P, TAGS, WPP, big_icon
from perfil import ICONS
from semana03_stories import dica_story, prod_story

R = REPO/'instagram'
SB = 'https://www.lumifa.com.br/instagram/stories/banco'
PB = 'https://www.lumifa.com.br/instagram/posts/semana-06'
RB = 'https://www.lumifa.com.br/instagram/reels/semana-06'
G = "<span class='gold'>"; E = "</span>"

# ---------------- POSTS
posts = []
n = 6
posts.append(P(16, '19:00', 'Dica', 'luz-da-ceia', 'Dica: a luz certa para a ceia', [
    cover('Especial de fim de ano', 'A luz certa para a ceia', 'Mesa bonita, comida com cara boa e clima de encontro.', n,
          f"<div style='margin-top:56px;display:flex;justify-content:center'>{arch(photo('PROD-3659'), 420, 460)}</div>", 100),
    slide(2, n, '2700K', 'Luz quente na mesa', 'Entre 2700K e 3000K a comida fica com cor apetitosa e o clima, acolhedor. Luz fria deixa tudo pálido.'),
    slide(3, n, 'Foco', 'na mesa, não no teto', 'Deixe a luz mais forte sobre a mesa e mais suave no resto da sala: o olhar vai direto para a ceia.'),
    slide_photo(4, n, 'Pendente Cassena · PROD-3659', 'Uma peça que vira assunto', 'Moldura dourada com LED 3000K: ilumina a mesa por igual e decora mesmo apagada.', photo('PROD-3659')),
    slide(5, n, 'Sem', 'luz no olho', 'Prefira luminárias com difusor ou lâmpadas foscas. Ninguém quer um ponto de luz ofuscando durante o jantar.'),
    cta(6, n, 'Boas festas com luz', 'Quer renovar a sala de jantar para as festas? Fale com nossa especialista.'),
], "Ceia de Natal com a luz certa 🎄✨\n\n🟠 Luz quente (2700K a 3000K): a comida fica com cara boa e o clima, acolhedor\n🎯 Foco na mesa: mais luz sobre a ceia, luz suave no resto da sala\n😌 Sem ofuscar: luminárias com difusor ou lâmpadas foscas\n\nNo post: Pendente Cassena 34W, dourado, LED 3000K\n🔎 Código LumiFa: PROD-3659\n💰 A partir de R$ 1.731,15\n\nSalve para preparar a sua mesa! 📌\n\n" + WPP + "\n\n" + TAGS + " #natal #ceiadenatal #saladejantar"))

posts.append(P(18, '19:00', 'Produto', 'prod-3729', 'Pendente LED Prisma Cristal D600mm', [
    produto(dict(code='PROD-3729', selo='Brilho de cristal', categoria='Pendentes', titulo='Pendente Prisma Cristal ⌀60cm', chips=['⌀60 cm', 'LED integrado', '3500K · 4500K · 6500K', 'Cabo 2m'], opcoes='Também em ⌀80 cm')),
], "Pendente LED Prisma Cristal ⌀60cm 💎\n\nUm anel de cristais que espalha brilho pela sala inteira. Peça de destaque para salas de jantar, salas de estar e halls.\n\n• LED integrado\n• Temperaturas: 3500K, 4500K ou 6500K\n• Diâmetro de 60 cm · cabo de 2m\n• Acabamento cromado\n• Também em 80 cm\n\n🔎 Código LumiFa: PROD-3729 (⌀80cm: PROD-3730)\n💰 A partir de R$ 1.944,00\n\n" + WPP + "\n\n" + TAGS + " #pendente #cristal #saladeestar"))

n = 6
posts.append(P(20, '19:00', 'Lojista', 'lojista-expor-luminarias', 'Lojista: como expor luminárias e vender mais', [
    cover('Para lojistas', 'Exponha luminárias e venda mais', '4 ajustes simples na loja que ajudam o cliente a decidir.', n, big_icon(ICONS['led']), 96),
    slide(2, n, '01', 'Monte ambientes', 'Pendente sobre uma mesa, arandela numa parede: o cliente enxerga a peça funcionando na casa dele.'),
    slide(3, n, '02', 'Deixe tudo aceso', 'Luminária apagada não mostra o efeito de luz. Ligue as peças de vitrine durante todo o expediente.'),
    slide_photo(4, n, '03 · Spot magnético 20W · PROD-3103', 'Destaque no que mais vende', 'Spots em trilho magnético mudam de lugar num clique e põem luz nas peças que você quer girar.', photo('PROD-3103')),
    slide(5, n, '04', 'Etiqueta completa', 'Potência, lúmens, temperatura de cor e código à vista: o cliente compara e decide mais rápido.'),
    cta(6, n, 'Monte seu pedido', 'Condições especiais para revenda. Fale com nossa especialista e receba sua tabela.'),
], "🏬 Lojista, esse é pra você: 4 jeitos de expor luminárias e vender mais\n\n1️⃣ Monte ambientes: o cliente imagina a peça na casa dele\n2️⃣ Deixe tudo aceso: luz apagada não mostra o efeito\n3️⃣ Destaque o que mais vende com spots em trilho\n4️⃣ Etiqueta completa: potência, lúmens, temperatura e código\n\nNo post: Spot Magnético 20W 2700K, preto, para trilho magnético 48V\n🔎 Código LumiFa: PROD-3103\n💰 A partir de R$ 117,54\n\nCondições especiais para revenda!\n\n" + WPP + "\n\n" + TAGS + " #lojista #revenda #vitrine"))

# ---------------- REELS (data, slug, (scenes, cap), indice_estilo)
REELS = [
 ('2026-12-17', 'centro-da-mesa', top3('Sala de jantar', f"Peças que viram<br>{G}o centro da mesa{E}", [
    ('PROD-3649', 'Pendente Áurea 54W', 'Anel dourado · LED 3000K', '💰 a partir de R$ 2.381,13'),
    ('PROD-003', 'Pendente Acrilux Nébula 55cm', 'Dourado · LED 29W · 3 temperaturas', '💰 a partir de R$ 1.039,84'),
    ('PROD-3648', 'Pendente Astro', '10 globos fumê · dourado · lâmpadas G9', '💰 a partir de R$ 953,98')],
    'Para a ceia e para o ano inteiro: peças que viram o centro da mesa ✨ Qual é a sua?', '#saladejantar #pendente #natal'), 20),
 ('2026-12-19', 'dica-hall-de-entrada', dica('Dica rápida', f"Hall de entrada<br>que {G}recebe bem{E}", [
    ('Luz quente', 'Use de 2700K a 3000K: a entrada fica acolhedora logo no primeiro passo.'),
    ('Uma peça de impacto', 'Um pendente ou plafon decorativo vira o cartão de visita da casa.'),
    ('Espelho + arandelas', 'Arandelas nas laterais do espelho iluminam o rosto e ampliam o espaço.')],
    'O hall é a primeira impressão da sua casa. Capriche na luz 🚪✨', '#halldeentrada #dicasdeiluminacao #decoracaocomluz'), 21),
 ('2026-12-21', 'pendentes-bambu', top3('Fibras naturais', f"Bambu: luz com<br>{G}textura natural{E}", [
    ('PROD-047', 'Pendente Bambu Gota', '23 x 27 cm · bocal E27', '💰 a partir de R$ 223,84'),
    ('PROD-048', 'Pendente Bambu Trama', '30 x 16 cm · bocal E27', '💰 a partir de R$ 191,84'),
    ('PROD-049', 'Pendente Bambu Folha', '50 x 50 cm · bocal E27', '💰 a partir de R$ 239,84')],
    'Pendentes de bambu: a luz atravessa a trama e desenha a parede 🌿 Clima de verão o ano todo!', '#bambu #decoracaonatural #pendente'), 22),
]

# ---------------- STORIES
DICAS = [
 ('lavabo', f"<span class='gold'>Lavabo</span> que impressiona", 'É o ambiente que toda visita usa. Arandelas ao lado do espelho e luz quente (2700K a 3000K) deixam o lavabo elegante e o rosto sem sombras.'),
 ('piscina', f"Luz na <span class='gold'>piscina</span>", 'Dentro da água, só luminárias próprias para uso submerso (IP68) e em baixa tensão, instaladas por profissional. Segurança em primeiro lugar.'),
 ('provador', f"Lojista: luz no <span class='gold'>provador</span>", 'Luz só de cima cria sombras no rosto. Ilumine de frente, com IRC 90 ou mais: o cliente se vê bem e compra com segurança.'),
 ('acabamentos', f"Dourado, preto ou <span class='gold'>cromado</span>?", 'Repita o acabamento das luminárias em outros metais do ambiente, como puxadores e torneiras. O resultado fica harmônico.'),
 ('lampada-queimando', f"Lâmpada queimando <span class='gold'>rápido</span>?", 'Pode ser oscilação de tensão, mau contato no bocal ou lâmpada de baixa qualidade. Vale chamar um eletricista para revisar.'),
 ('interruptor-paralelo', f"Interruptor <span class='gold'>paralelo</span>", 'Em escadas, corredores e quartos, ele acende a luz numa ponta e apaga na outra. Planeje na obra: evita andar no escuro.'),
 ('lampada-smart', f"Lâmpadas <span class='gold'>inteligentes</span>", 'Com Wi-Fi, ligam pelo celular ou por voz, mudam de cor e intensidade e seguem horários programados. Ótimas para quartos e salas.'),
 ('pe-direito-alto', f"<span class='gold'>Pé-direito</span> alto", 'Pendentes com cabo longo ou lustres em camadas preenchem o vão. Arandelas a meia altura deixam o ambiente mais acolhedor.'),
 ('luz-de-cortesia', f"Luz de <span class='gold'>cortesia</span>", 'Balizadores baixos no corredor guiam o caminho até o banheiro à noite, sem acender a luz forte e sem acordar ninguém.'),
 ('limpeza', f"Como <span class='gold'>limpar</span> luminárias", 'Desligue e espere esfriar. Use pano macio e seco (ou levemente úmido, sem encostar na parte elétrica). Poeira acumulada rouba luz.'),
 ('fixacao-no-forro', f"Pendente pesado no <span class='gold'>gesso</span>?", 'O forro de gesso não foi feito para segurar peso. Lustres e pendentes pesados devem ser fixados na laje ou em estrutura própria.'),
 ('restaurante', f"Lojista: luz no <span class='gold'>restaurante</span>", 'Luz quente e focada nas mesas cria intimidade. Na cozinha e no caixa, luz neutra e mais forte para trabalhar com segurança.'),
 ('adega', f"Luz na <span class='gold'>adega</span>", 'O LED esquenta pouco e quase não emite raios UV: ilumina os rótulos sem prejudicar os vinhos. Prefira luz quente e indireta.'),
 ('luz-e-sono', f"Luz e <span class='gold'>sono</span>", 'À noite, luz quente e baixa ajuda o corpo a desacelerar. Deixe a luz fria e intensa para as horas de trabalho e estudo.'),
]
PRODS = [
 ('PROD-006', 'Pendente Acrilux Flora 40cm', 'Dourado · LED 18W · 3 temperaturas'),
 ('PROD-059', 'Arandela Sinu', 'Preta · LED 18W · 3 temperaturas'),
 ('PROD-3670', 'Pendente Passant', 'Linear · preto e dourado · LED 44W'),
 ('PROD-1058', 'Balizador Orbital 30cm', 'Área externa · IP65 · 3000K'),
 ('PROD-3655', 'Pendente Eva', 'Branco e cobre · LED 10W · 3000K'),
 ('PROD-2382', 'Balizador de Parede Vert', 'Escadas e muros · IP65 · 3000K'),
 ('PROD-098', 'Pendente Infina Sinfonia', 'Dourado · LED 37W · 3 temperaturas'),
 ('PROD-1944', 'Ventilador de Teto Retrátil', 'Pás que se recolhem · com luz LED'),
 ('PROD-3673', 'Pendente Picci', 'Zigue-zague dourado · LED 46W · 3000K'),
 ('PROD-3662', 'Pendente Gail', 'Esfera preta · LED 5W · 3000K'),
 ('PROD-3725', 'Plafon Fluir 40', 'Acrílico · ⌀40 cm · LED 3 temperaturas'),
 ('PROD-1087', 'Espeto de Jardim 12W', 'IP65 · 3000K · direcionável'),
 ('PROD-1322', 'Pendente 2 Anéis', 'Preto e dourado · bocal E27'),
 ('PROD-1443', 'Arandela Arcus 55cm', 'Preta · LED 12W · 3 temperaturas'),
]

TT = {'luz-da-ceia': 'A luz certa para a ceia', 'prod-3729': 'Pendente Prisma Cristal', 'lojista-expor-luminarias': 'Lojista: exponha e venda mais'}

def teaser_post(src, title):
    return story_post(src, 'Post novo no feed', title, 'Veja no perfil · @lumifa.br')

if __name__ == '__main__':
    only = sys.argv[1:]
    res = {'posts': [], 'reels': [], 'dica': [], 'produto': [], 'teaser': {}}
    with Renderer() as r:
        if not only or 'posts' in only:
            for p in posts:
                files = []
                for k, s in enumerate(p['slides'], 1):
                    name = f"d{p['day']}-{p['slug']}" + (f"-{k}" if len(p['slides']) > 1 else '') + '.jpg'
                    r.render(s, R/'posts'/'semana-06'/name); files.append(f'{PB}/{name}')
                first = R/'posts'/'semana-06'/files[0].split('/')[-1]
                t = r.render(teaser_post(img(first), TT[p['slug']]), R/'stories'/'banco'/f"teaser-post-{p['slug']}.jpg", 1080, 1920)
                res['teaser'][p['titulo']] = f'{SB}/{t.name}'
                res['posts'].append(dict(data=f"2026-12-{p['day']}", titulo=p['titulo'], imagens=files, legenda=p['caption']))
        if not only or 'stories' in only:
            for slug, t, x in DICAS:
                out = r.render(dica_story(t, x), R/'stories'/'banco'/f'dica-{slug}.jpg', 1080, 1920); res['dica'].append(f'{SB}/{out.name}')
            for code, nm, info in PRODS:
                out = r.render(prod_story(code, nm, info), R/'stories'/'banco'/f'produto-{code}.jpg', 1080, 1920); res['produto'].append(f'{SB}/{out.name}')
            capa = R/'reels'/'semana-01'/'r19-15-21h00-lampadas-decorativas-capa.jpg'
            t = r.render(story_post(img(capa), 'Reel novo no feed', 'Dá o play lá no perfil ▶', 'Comenta e compartilha · @lumifa.br'), R/'stories'/'banco'/'teaser-reel-lampadas-decorativas.jpg', 1080, 1920)
            res['teaser']['lampadas-decorativas'] = f'{SB}/{t.name}'
        if not only or 'reels' in only:
            for data, slug, (scenes, cap), i in REELS:
                est = estilo(i); name = f"r{i:02d}-{data[8:]}-{slug}"
                out = build(scenes, R/'reels'/'semana-06'/f'{name}.mp4', r, est, work=f'/home/claude/work/_reel_{i}')
                capa = out.with_name(out.stem + '-capa.jpg')
                t = r.render(story_post(img(capa), 'Reel novo no feed', 'Dá o play lá no perfil ▶', 'Comenta e compartilha · @lumifa.br'), R/'stories'/'banco'/f'teaser-reel-{slug}.jpg', 1080, 1920)
                res['teaser'][slug] = f'{SB}/{t.name}'
                res['reels'].append(dict(id=f'reel-{i:02d}', data=data, hora='19:00', titulo=slug, video=f'{RB}/{name}.mp4', capa=f'{RB}/{name}-capa.jpg',
                                         legenda=cap, musica=f"estilo({i}) {est['groove']} {est['bpm']} BPM {est['prog']}", status='programado'))
                print(name, est, flush=True)
    prev = json.load(open('/home/claude/work/semana06.json')) if Path('/home/claude/work/semana06.json').exists() else {}
    for k, v in res.items():
        if k == 'teaser': prev.setdefault('teaser', {}).update(v)
        elif v: prev[k] = v
    json.dump(prev, open('/home/claude/work/semana06.json', 'w'), ensure_ascii=False, indent=1)
    print({k: len(v) for k, v in prev.items()})

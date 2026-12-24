"""Conteúdo novo para 29/12/2026–04/01/2027: 3 posts, 4 Reels, 14 dicas e 14 produtos para stories, teasers.
Produtos inéditos (nenhum PROD já usado nem variação/família de um usado). Reels com estilo(26), (27), (28), (29)."""
import json, sys
from pathlib import Path
from layouts import *
from reel import bg, build, estilo
from reels_semana01 import top3, dica
from semana01 import P, TAGS as TAGS_OLD, WPP, big_icon
from perfil import ICONS
from semana03_stories import dica_story, prod_story

R = REPO/'instagram'
SEM = 'semana-08'
SB = 'https://www.lumifa.com.br/instagram/stories/banco'
PB = f'https://www.lumifa.com.br/instagram/posts/{SEM}'
RB = f'https://www.lumifa.com.br/instagram/reels/{SEM}'
TAGS = "#lumifa #iluminacao #iluminacaodecorativa #decoracao #designdeinteriores"
G = "<span class='gold'>"; E = "</span>"
DATA = {30: '2026-12-30', 1: '2027-01-01', 3: '2027-01-03'}

# ---------------- POSTS
posts = []
n = 6
posts.append(P(30, '19:00', 'Dica', 'circuitos-de-luz', 'Dica: separe a luz em circuitos', [
    cover('Dica de projeto', 'Separe a luz em circuitos', 'Vai reformar em 2027? Cada camada de luz no seu interruptor.', n, big_icon(ICONS['led']), 100),
    slide(2, n, '01', 'Uma tecla para cada camada', 'Luz geral, de destaque e decorativa em teclas separadas: você acende só o que precisa e cria climas diferentes.'),
    slide(3, n, '02', 'Planeje antes do gesso', 'Defina os pontos de luz e os circuitos antes de fechar o forro. Depois, mudar a fiação dá muito mais trabalho.'),
    slide_photo(4, n, 'Painel LED Dual Color 3 funções · PROD-359', 'Duas temperaturas no mesmo painel', 'Luz quente, fria ou as duas juntas: a troca é feita no próprio interruptor, desligando e ligando.', photo('PROD-359')),
    slide(5, n, '03', 'Identifique no quadro', 'Peça ao eletricista para etiquetar cada disjuntor com o ambiente que ele atende: a manutenção fica mais rápida e segura.'),
    cta(6, n, 'Projeto sem dor de cabeça', 'Quer ajuda para escolher as luminárias de cada circuito? Fale com nossa especialista.'),
], "Vai reformar em 2027? Separe a luz em circuitos 💡🔌\n\n1️⃣ Uma tecla para cada camada: luz geral, de destaque e decorativa\n2️⃣ Planeje os pontos e circuitos antes de fechar o gesso\n3️⃣ Peça ao eletricista para etiquetar os disjuntores por ambiente\n\nNo post: Painel LED de embutir Dual Color 3 funções, 18W: luz quente (3000K), fria (6000K) ou as duas juntas, com a troca feita no próprio interruptor\n🔎 Código LumiFa: PROD-359\n💰 A partir de R$ 62,24\n\nSalve para a sua reforma! 📌\n\n" + WPP + "\n\n" + TAGS + " #reforma #projetodeiluminacao #paineldeled"))

posts.append(P(1, '19:00', 'Produto', 'prod-008', 'Pendente Acrilux Fusion Gold 65W', [
    produto(dict(code='PROD-008', selo='Feliz 2027', categoria='Pendentes', titulo='Pendente Acrilux Fusion Gold', chips=['LED 65W', '3000K · 4000K · 6000K', 'Anéis entrelaçados', 'Bivolt'])),
], "Feliz 2027! ✨ Que o novo ano chegue cheio de luz, saúde e boas conquistas.\n\nPara abrir o ano, uma peça que é pura escultura: o Pendente Acrilux Fusion, com anéis de luz entrelaçados em acabamento dourado. Protagonista sobre a mesa de jantar ou no living com pé-direito alto.\n\n• LED integrado de 65W\n• Temperaturas: 3000K, 4000K ou 6000K\n• Bivolt (127/220V) · cabo de 130 cm\n\n🔎 Código LumiFa: PROD-008\n💰 A partir de R$ 799,84\n\n" + WPP + "\n\n" + TAGS + " #anonovo #pendente #saladejantar"))

n = 6
posts.append(P(3, '19:00', 'Lojista', 'lojista-verao-area-externa', 'Lojista: verão é a vez da área externa', [
    cover('Para lojistas', 'Verão: a vez da área externa', 'O que o cliente procura nesta época e como ter no estoque.', n, big_icon(ICONS['externa']), 100),
    slide(2, n, '01', 'IP65 ou mais', 'Arandelas, balizadores e espetos para jardim exposto à chuva. O cliente pergunta: deixe a proteção visível na etiqueta.'),
    slide(3, n, '02', 'Luz quente para a noite', 'Em varandas e jardins, 3000K é o mais pedido: deixa o ambiente acolhedor e valoriza plantas e fachadas.'),
    slide_photo(4, n, '03 · Poste Balizador Arco 57 cm · PROD-1049', 'Balizador que vira peça de design', 'LED 10W, 3000K e IP65 em alumínio: ilumina o caminho e decora o jardim.', photo('PROD-1049')),
    slide(5, n, '04', 'Solar para quem não quer obra', 'Luminárias solares atendem quem não pode passar fiação. Explique ao cliente que a placa precisa de sol direto.'),
    cta(6, n, 'Monte seu pedido', 'Condições especiais para revenda. Fale com nossa especialista e receba sua tabela.'),
], "🏬 Lojista: no verão, a área externa vende!\n\n1️⃣ Tenha opções com IP65 ou mais e deixe a proteção visível na etiqueta\n2️⃣ Luz quente (3000K) é a mais procurada para varandas e jardins\n3️⃣ Balizadores e postes que também decoram\n4️⃣ Solares para quem não quer passar fiação (a placa precisa de sol direto)\n\nNo post: Poste Balizador LED Arco 57 cm, 10W, 3000K, IP65, alumínio\n🔎 Código LumiFa: PROD-1049\n💰 A partir de R$ 303,84\n\nCondições especiais para revenda!\n\n" + WPP + "\n\n" + TAGS + " #lojista #revenda #areaexterna"))

# ---------------- REELS (data, slug, (scenes, cap), indice_estilo)
REELS = [
 ('2026-12-29', 'pendentes-acrilico', top3('Para a virada', f"Pendentes de<br>{G}acrílico{E}:<br>leveza e brilho", [
    ('PROD-1301', 'Pendente Véu de Luz', 'Acrílico · LED 5W · 3 temperaturas', '💰 a partir de R$ 206,24'),
    ('PROD-058', 'Pendente Torso Dourado', 'Acrílico torcido · LED 10W · 3 temperaturas', '💰 a partir de R$ 303,84'),
    ('PROD-004', 'Pendente Acrilux Glória', 'Gold rose · LED 16W · 3 temperaturas', '💰 a partir de R$ 255,84')],
    'Pendentes de acrílico com efeito de cristal: leves, brilhantes e perfeitos para a virada ✨ Qual é o seu?', '#pendente #acrilico #reveillon'), 26),
 ('2026-12-31', 'dica-luz-mais-idade', dica('Dica rápida', f"Luz para quem<br>tem {G}mais idade{E}", [
    ('Mais luz, sem ofuscar', 'Com a idade, os olhos pedem mais luz. Prefira luminárias com difusor, que espalham a luz sem brilho direto.'),
    ('Caminho iluminado', 'Uma luz baixa ou balizador no trajeto do quarto ao banheiro evita tropeços de madrugada.'),
    ('Interruptor à mão', 'Interruptores junto das portas e ao lado da cama: ninguém precisa atravessar o quarto no escuro.')],
    'Vai receber os avós na virada? Casa bem iluminada é mais segura e confortável para quem tem mais idade 💛✨', '#casasegura #dicasdeiluminacao #decoracaocomluz'), 27),
 ('2027-01-02', 'plafons-2027', top3('Ano novo', f"Teto {G}novo{E}<br>para 2027", [
    ('PROD-405', 'Plafon Halo Delta 45cm', 'Preto e branco · LED 30W · 3 temperaturas', '💰 a partir de R$ 319,84'),
    ('PROD-103', 'Plafon Nexa Trinity Gold', 'Anéis dourados · LED 36W · 3 temperaturas', '💰 a partir de R$ 447,84'),
    ('PROD-424', 'Plafon Dualis 40x40', 'Sobrepor · LED 36W · 3 temperaturas', '💰 a partir de R$ 175,84')],
    'Ano novo, teto novo ✨ Três plafons de LED para renovar a casa sem quebra-quebra. Qual é o seu?', '#plafon #paineldeled #anonovo'), 28),
 ('2027-01-04', 'dica-ambientes-integrados', dica('Dica rápida', f"Sala e cozinha<br>{G}integradas{E}:<br>a luz separa", [
    ('Pendentes marcam a bancada', 'Pendentes sobre a bancada ou a ilha mostram onde começa a cozinha, sem precisar de parede.'),
    ('Cada área, sua intensidade', 'Na bancada, luz mais forte e direcionada (cerca de 500 lux). No estar, luz mais suave para relaxar.'),
    ('Acabamentos que conversam', 'Luminárias com o mesmo acabamento, como dourado ou preto, deixam os ambientes integrados harmônicos.')],
    'Sala e cozinha no mesmo espaço? A iluminação ajuda a separar cada área sem levantar parede 🏠✨', '#cozinhaintegrada #dicasdeiluminacao #decoracaocomluz'), 29),
]

# ---------------- STORIES
DICAS = [
 ('tubular-led', f"Troca para <span class='gold'>tubular LED</span>", 'Ao trocar a lâmpada fluorescente pela tubular LED, confira se ela pede ligação direta na rede, sem o reator antigo. Faça a troca com um eletricista.'),
 ('difusor', f"Difusor <span class='gold'>leitoso</span> ou transparente?", 'O leitoso espalha a luz e reduz o brilho direto, ótimo para o teto. O transparente mostra a fonte de luz e cria mais brilho decorativo.'),
 ('pe-direito-baixo', f"Pé-direito <span class='gold'>baixo</span>", 'Em tetos baixos, prefira plafons e embutidos rentes ao teto. Pendente, só sobre a mesa ou a bancada, onde ninguém passa por baixo.'),
 ('cor-da-cupula', f"A <span class='gold'>cúpula</span> muda a luz", 'Cúpula opaca direciona a luz para cima e para baixo e cria clima. Cúpula clara ou translúcida espalha a luz pelo ambiente.'),
 ('luz-e-plantas', f"Luz e <span class='gold'>plantas</span> em casa", 'A luz comum decora, mas não substitui o sol. Para a planta crescer, deixe-a perto da janela ou use uma lâmpada própria para cultivo.'),
 ('grau-ik', f"O que é o <span class='gold'>IK</span>?", 'É a resistência da luminária a impactos, de IK00 a IK10. Em quadras, garagens e áreas públicas, prefira IK alto, como IK08 ou mais.'),
 ('trilho-padrao', f"Spot e trilho do <span class='gold'>mesmo padrão</span>", 'Os trilhos têm encaixes e número de fios diferentes. Antes de comprar, confira se o spot é compatível com o seu trilho.'),
 ('medida-embutir', f"Antes de <span class='gold'>embutir</span>, meça", 'Confira a medida do furo e a altura de embutimento do spot ou painel. O forro precisa ter espaço suficiente acima dele.'),
 ('timer', f"<span class='gold'>Timer</span> nas luzes decorativas", 'Um temporizador na tomada liga e desliga varais e luzes de vitrine no horário certo, todos os dias, sem ninguém precisar lembrar.'),
 ('peca-protagonista', f"Uma peça <span class='gold'>protagonista</span>", 'Escolha uma luminária de destaque por ambiente, como um pendente ou lustre marcante, e deixe as outras mais discretas.'),
 ('luz-rasante', f"Luz <span class='gold'>rasante</span> nas texturas", 'Com o spot bem perto da parede e a luz correndo rente a ela, pedra, tijolo e madeira ganham relevo e sombras bonitas.'),
 ('ugr', f"O que é <span class='gold'>UGR</span>?", 'É o índice de ofuscamento da luminária. Em escritórios, a norma recomenda UGR até 19: menos brilho incômodo e mais conforto para trabalhar.'),
 ('teto-inclinado', f"Teto <span class='gold'>inclinado</span>", 'Use spots direcionáveis ou trilho para mirar a luz onde precisa. Pendentes pedem canopla articulada, para o fio ficar no prumo.'),
 ('emendas-seguras', f"Emendas <span class='gold'>seguras</span>", 'Emenda de fio se faz com conector apropriado ou bem isolada, dentro da caixa. Fio exposto é risco de curto e de choque.'),
]
PRODS = [
 ('PROD-1308', 'Pendente Círculo Dourado', 'Anel acrílico · LED 6W · 3000K'),
 ('PROD-139', 'Arandela Lunette', 'Grafite · cúpula · LED 6W · 3 temperaturas'),
 ('PROD-1062', 'Poste Balizador Orbital', '60 cm · LED 10W · 3000K · IP66'),
 ('PROD-056', 'Pendente Vírgula Dourado', 'Acrílico · LED 6W · 3 temperaturas'),
 ('PROD-1246', 'Arandela Lumenos Orbis', 'Gold · LED 9W · 3 temperaturas'),
 ('PROD-108', 'Arandela Cosmo', 'Facho + luz difusa · LED 6+6W · IP65'),
 ('PROD-1418', 'Luminária de Mesa Charger', 'Carregador sem fio · LED 10W · 3 temperaturas'),
 ('PROD-1045', 'Balizador Capim', 'Hastes de luz para o jardim · 1W · 3000K'),
 ('PROD-110', 'Arandela Spira', 'Espiral de luz · LED 12W · 3 temperaturas'),
 ('PROD-1283', 'Pendente Luna Sphere', 'Globo e dourado · LED 6W · 3 temperaturas'),
 ('PROD-087', 'Pendente Acrilux Fluida', 'Ondas de acrílico · LED 39W · 3 temperaturas'),
 ('PROD-1442', 'Arandela Ondara', 'Grafite · LED 10W · 3 temperaturas'),
 ('PROD-1307', 'Arandela Starfly', 'Asas de acrílico · LED 8W · 3 temperaturas'),
 ('PROD-1299', 'Pendente Hive', 'Preto · LED 9W + 9W · 3 temperaturas'),
]

TT = {'circuitos-de-luz': 'Separe a luz em circuitos', 'prod-008': 'Pendente Acrilux Fusion',
      'lojista-verao-area-externa': 'Lojista: verão e área externa'}

def teaser_post(src, title):
    return story_post(src, 'Post novo no feed', title, 'Veja no perfil · @lumifa.br')

def fix_tags(cap):
    return cap.replace(TAGS_OLD, TAGS)

if __name__ == '__main__':
    only = sys.argv[1:]
    res = {'posts': [], 'reels': [], 'dica': [], 'produto': [], 'teaser': {}}
    with Renderer() as r:
        if not only or 'posts' in only:
            for p in posts:
                files = []
                for k, s in enumerate(p['slides'], 1):
                    name = f"d{p['day']:02d}-{p['slug']}" + (f"-{k}" if len(p['slides']) > 1 else '') + '.jpg'
                    r.render(s, R/'posts'/SEM/name); files.append(f'{PB}/{name}')
                first = R/'posts'/SEM/files[0].split('/')[-1]
                t = r.render(teaser_post(img(first), TT[p['slug']]), R/'stories'/'banco'/f"teaser-post-{p['slug']}.jpg", 1080, 1920)
                res['teaser'][p['titulo']] = f'{SB}/{t.name}'
                res['posts'].append(dict(data=DATA[p['day']], titulo=p['titulo'], imagens=files, legenda=p['caption']))
        if not only or 'stories' in only:
            for slug, t, x in DICAS:
                out = r.render(dica_story(t, x), R/'stories'/'banco'/f'dica-{slug}.jpg', 1080, 1920); res['dica'].append(f'{SB}/{out.name}')
            for code, nm, info in PRODS:
                out = r.render(prod_story(code, nm, info), R/'stories'/'banco'/f'produto-{code}.jpg', 1080, 1920); res['produto'].append(f'{SB}/{out.name}')
        if not only or 'reels' in only:
            for data, slug, (scenes, cap), i in REELS:
                est = estilo(i); name = f"r{i:02d}-{data[5:7]}{data[8:]}-{slug}"
                out = build(scenes, R/'reels'/SEM/f'{name}.mp4', r, est, work=f'/home/claude/work/_reel_{i}')
                capa = out.with_name(out.stem + '-capa.jpg')
                t = r.render(story_post(img(capa), 'Reel novo no feed', 'Dá o play lá no perfil ▶', 'Comenta e compartilha · @lumifa.br'), R/'stories'/'banco'/f'teaser-reel-{slug}.jpg', 1080, 1920)
                res['teaser'][slug] = f'{SB}/{t.name}'
                res['reels'].append(dict(id=f'reel-{i:02d}', data=data, hora='19:00', titulo=slug, video=f'{RB}/{name}.mp4', capa=f'{RB}/{name}-capa.jpg',
                                         legenda=fix_tags(cap), musica=f"estilo({i}) {est['groove']} {est['bpm']} BPM {est['prog']}", status='programado'))
                print(name, est, flush=True)
    prev = json.load(open('/home/claude/work/semana08.json')) if Path('/home/claude/work/semana08.json').exists() else {}
    for k, v in res.items():
        if k == 'teaser': prev.setdefault('teaser', {}).update(v)
        elif v: prev[k] = v
    json.dump(prev, open('/home/claude/work/semana08.json', 'w'), ensure_ascii=False, indent=1)
    print({k: len(v) for k, v in prev.items()})

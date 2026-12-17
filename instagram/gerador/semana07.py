"""Conteúdo novo para 22–28/12/2026: 4 posts, 3 Reels, 14 dicas e 14 produtos para stories, teasers.
Produtos inéditos (nenhum PROD já usado nem variação/família de um usado). Reels com estilo(23), (24), (25)."""
import json, sys
from pathlib import Path
from layouts import *
from reel import bg, build, estilo
from reels_semana01 import top3, dica
from semana01 import P, TAGS as TAGS_OLD, WPP, big_icon
from perfil import ICONS
from semana03_stories import dica_story, prod_story

R = REPO/'instagram'
SEM = 'semana-07'
SB = 'https://www.lumifa.com.br/instagram/stories/banco'
PB = f'https://www.lumifa.com.br/instagram/posts/{SEM}'
RB = f'https://www.lumifa.com.br/instagram/reels/{SEM}'
TAGS = "#lumifa #iluminacao #iluminacaodecorativa #decoracao #designdeinteriores"
G = "<span class='gold'>"; E = "</span>"

# ---------------- POSTS
posts = []
n = 6
posts.append(P(22, '19:00', 'Dica', 'varal-de-luzes', 'Dica: varal de luzes para as festas', [
    cover('Especial de festas', 'Varal de luzes: o clima da festa', 'Quintal, varanda ou área gourmet com cara de comemoração.', n,
          f"<div style='margin-top:56px;display:flex;justify-content:center'>{card(photo('PROD-1363'), 820, 420, pad=30)}</div>", 100),
    slide(2, n, 'IP66', 'Feito para área externa', 'Em lugar aberto, use varal com proteção contra chuva e mantenha a tomada e as emendas abrigadas da água.'),
    slide(3, n, 'LED', 'Lâmpadas de baixa potência', 'Lâmpadas LED de 1W esquentam pouco e gastam pouco: 20 delas somam cerca de 20W ligadas a noite toda.'),
    slide_photo(4, n, 'Varal de Luzes 10 m · PROD-1363', '20 pontos de luz em 10 metros', 'Soquetes E27 e proteção IP66: é só escolher as lâmpadas e pendurar.', photo('PROD-1363')),
    slide(5, n, 'Fixe', 'nas pontas, não no fio', 'Prenda as pontas em ganchos ou num cabo de aço esticado, longe do alcance das mãos. Assim o fio não fica forçado.'),
    cta(6, n, 'Festa com luz', 'Quer montar a iluminação da sua área externa? Fale com nossa especialista.'),
], "Varal de luzes: o jeito mais fácil de dar clima de festa ao quintal ✨🎉\n\n💧 Área externa pede varal com proteção contra chuva (IP66) e tomada abrigada\n💡 Lâmpadas LED de 1W: esquentam pouco e gastam pouco\n🪝 Fixe as pontas em ganchos ou cabo de aço, sem forçar o fio\n\nNo post: Varal de Luzes 10 metros com 20 soquetes E27, IP66\n🔎 Código LumiFa: PROD-1363\n💰 A partir de R$ 197,46\n\nSugestão de lâmpada: S14 Meteoro 1W IP65 (pack com 10)\n🔎 Código LumiFa: PROD-1328\n💰 A partir de R$ 10,38 a unidade\n\nSalve para a sua festa! 📌\n\n" + WPP + "\n\n" + TAGS + " #varaldeluzes #areagourmet #reveillon"))

posts.append(P(24, '19:00', 'Produto', 'prod-3645', 'Pendente LED Anelli Cobre 49W', [
    produto(dict(code='PROD-3645', selo='Feliz Natal', categoria='Pendentes', titulo='Pendente Anelli Cobre', chips=['LED 49W', '3000K · luz quente', 'Anéis de luz', 'Acabamento cobre'])),
], "Feliz Natal! 🎄✨ Que a sua casa se encha de luz, encontros e boas conversas.\n\nPara celebrar, uma peça que é pura escultura: o Pendente Anelli, com anéis de luz em acabamento cobre sobre uma haste linear. Lindo sobre a mesa de jantar ou a bancada.\n\n• LED integrado de 49W\n• Luz quente 3000K\n• Acabamento cobre\n\n🔎 Código LumiFa: PROD-3645\n💰 A partir de R$ 1.756,98\n\n" + WPP + "\n\n" + TAGS + " #natal #pendente #saladejantar"))

n = 6
posts.append(P(26, '19:00', 'Lojista', 'lojista-venda-em-kit', 'Lojista: venda o projeto, não só a peça', [
    cover('Para lojistas', 'Venda o projeto, não só a peça', 'Kits que aumentam o ticket e resolvem a vida do cliente.', n, big_icon(ICONS['orcamento']), 96),
    slide(2, n, '01', 'Trilho + spots', 'Quem leva o trilho precisa dos spots e dos conectores. Ofereça o conjunto já calculado para o ambiente.'),
    slide(3, n, '02', 'Luminária + lâmpada', 'Pendente com bocal E27 sai junto com a lâmpada certa: filamento âmbar para decorar, LED comum para iluminar.'),
    slide_photo(4, n, '03 · Spot para trilho 10W · PROD-3187', 'O item que gira todo mês', 'Spot de LED integrado para trilho: entra em lojas, salas e vitrines e volta na reposição.', photo('PROD-3187')),
    slide(5, n, '04', 'Fita + perfil + fonte', 'Fita de LED vende melhor com o perfil, o difusor e a fonte do tamanho certo. O cliente sai com tudo funcionando.'),
    cta(6, n, 'Monte seu pedido', 'Condições especiais para revenda. Fale com nossa especialista e receba sua tabela.'),
], "🏬 Lojista: venda o projeto, não só a peça\n\nKits aumentam o ticket médio e o cliente sai da loja com tudo resolvido:\n\n1️⃣ Trilho + spots + conectores\n2️⃣ Luminária + a lâmpada certa\n3️⃣ Spots de reposição, os itens que giram todo mês\n4️⃣ Fita de LED + perfil + fonte\n\nNo post: Spot para trilho 2 fios, LED integrado 10W, branco 3000K (também preto 6000K)\n🔎 Código LumiFa: PROD-3187 (preto: PROD-3188)\n💰 A partir de R$ 60,48\n\nCondições especiais para revenda!\n\n" + WPP + "\n\n" + TAGS + " #lojista #revenda #trilhodeluz"))

posts.append(P(28, '19:00', 'Produto', 'prod-2342', 'Plafon LED Yael 36W Dourado e Branco', [
    produto(dict(code='PROD-2342', selo='Ano novo, luz nova', categoria='Painéis de LED', titulo='Plafon Yael Quadrado 50cm', chips=['LED 36W', '3000K · 4000K · 6500K', '50 cm', 'Dourado e branco'])),
], "Ano novo, luz nova ✨ O Plafon Yael une o difusor branco a um contorno dourado: ilumina o ambiente inteiro e ainda decora o teto.\n\n• LED integrado de 36W\n• Temperaturas: 3000K, 4000K ou 6500K\n• Quadrado, 50 cm\n• Bivolt (127/220V)\n\nÓtimo para quartos, salas e escritórios.\n\n🔎 Código LumiFa: PROD-2342\n💰 A partir de R$ 402,48\n\n" + WPP + "\n\n" + TAGS + " #plafon #paineldeled #anonovo"))

# ---------------- REELS (data, slug, (scenes, cap), indice_estilo)
REELS = [
 ('2026-12-23', 'brilho-dourado', top3('Festas de fim de ano', f"Brilho {G}dourado{E}<br>para a virada", [
    ('PROD-3663', 'Pendente King III', 'Anel dourado · LED 12W · 3000K', '💰 a partir de R$ 192,06'),
    ('PROD-057', 'Pendente Axioma', 'Acrílico e dourado · LED 7W · 3 temperaturas', '💰 a partir de R$ 183,84'),
    ('PROD-1776', 'Pendente Vidro Dourado', 'Bastão de vidro · 30 cm · cabo 2 m', '💰 a partir de R$ 136,80')],
    'Três pendentes dourados para a casa brilhar nas festas (e o ano todo) ✨ Qual é o seu?', '#pendente #dourado #reveillon'), 23),
 ('2026-12-25', 'dica-quarto-de-hospedes', dica('Dica rápida', f"Quarto de<br>{G}hóspedes{E} pronto<br>para as festas", [
    ('Luz ao alcance da cama', 'Abajur ou arandela na cabeceira: o hóspede apaga a luz sem levantar.'),
    ('Luz quente', 'De 2700K a 3000K: o quarto fica aconchegante e convida a descansar.'),
    ('Uma luz suave à noite', 'Uma luminária baixa ou fita com sensor ajuda a achar o caminho sem acender tudo.')],
    'Vai receber família nas festas? Deixe o quarto de hóspedes com a luz certa 🛏️✨', '#quartodehospedes #dicasdeiluminacao #decoracaocomluz'), 24),
 ('2026-12-27', 'area-externa-verao', top3('Verão', f"Área externa<br>pronta para<br>o {G}verão{E}", [
    ('PROD-2541', 'Balizador Gabbia Slim', 'Preto · IP65 · LED 6W · 3000K', '💰 a partir de R$ 277,11'),
    ('PROD-2550', 'Arandela Bold Quadrada', 'IP65 · LED 8W · 3000K', '💰 a partir de R$ 132,21'),
    ('PROD-1557', 'Arandela Solar com Sensor', 'Placa solar · sensor de presença · IP54', '💰 a partir de R$ 111,84')],
    'Noites de verão pedem área externa iluminada ☀️🌙 Qual você colocaria na sua casa?', '#areaexterna #jardim #verao'), 25),
]

# ---------------- STORIES
DICAS = [
 ('leitura-no-sofa', f"Luz de leitura no <span class='gold'>sofá</span>", 'Uma luminária de chão ou de leitura ao lado da poltrona, com a luz vindo por cima do ombro, evita sombra no livro e cansaço nos olhos.'),
 ('lampadas-coloridas', f"Lâmpadas <span class='gold'>coloridas</span> na festa", 'Use as coloridas como efeito, em varais e jardins. Para iluminar a mesa e o rosto das pessoas, fique com a luz branca quente.'),
 ('led-e-calor', f"LED e o <span class='gold'>calor</span> do verão", 'Lâmpadas incandescentes e halógenas transformam boa parte da energia em calor. O LED esquenta bem menos o ambiente e gasta menos.'),
 ('espacamento-pendentes', f"Pendentes na <span class='gold'>bancada</span>", 'Distribua os pendentes por igual ao longo da bancada, com cerca de 60 a 80 cm entre eles (peças pequenas), sem passar das pontas.'),
 ('luz-para-fotos', f"Luz para <span class='gold'>fotos e vídeos</span>", 'Fique de frente para a fonte de luz, de preferência suave e difusa. Luz só de cima ou atrás de você cria sombras no rosto e contraluz.'),
 ('formato-da-mesa', f"Mesa redonda ou <span class='gold'>retangular</span>?", 'Mesa redonda ou quadrada combina com um pendente central. Mesa retangular pede um pendente linear ou dois ou três pendentes alinhados.'),
 ('luz-de-emergencia', f"Luz de <span class='gold'>emergência</span>", 'Com as chuvas de verão, a energia pode cair. A luminária de emergência acende sozinha na falta de luz e ajuda a circular com segurança.'),
 ('dps-temporais', f"Temporais: proteja a <span class='gold'>instalação</span>", 'O DPS, instalado no quadro de energia por um eletricista, ajuda a proteger a instalação e as luminárias contra surtos de raios e oscilações.'),
 ('fotocelula', f"<span class='gold'>Fotocélula</span> na área externa", 'O relé fotoelétrico acende a luz externa ao anoitecer e apaga ao amanhecer, sozinho. Ninguém mais esquece a luz acesa de dia.'),
 ('led-acesa-fraquinha', f"LED acesa <span class='gold'>fraquinha</span>?", 'Brilho fraco com o interruptor desligado costuma ser interruptor com luz indicadora ou ligado no neutro em vez da fase. Chame um eletricista.'),
 ('potencia-maxima', f"Respeite a <span class='gold'>potência máxima</span>", 'Toda luminária e bocal indicam uma potência máxima. Lâmpada acima disso esquenta a peça e pode danificar a fiação. Confira antes de trocar.'),
 ('luz-e-sombra', f"Luz e <span class='gold'>sombra</span> também decoram", 'Não precisa iluminar tudo por igual. Áreas mais suaves ao lado de pontos de destaque criam profundidade e deixam o ambiente mais bonito.'),
 ('luminaria-solar', f"Luminária <span class='gold'>solar</span> funciona?", 'Funciona bem quando a placa recebe sol direto durante o dia. Em local com sombra, a bateria carrega menos e a luz dura menos à noite.'),
 ('luz-e-insetos', f"Menos <span class='gold'>insetos</span> na varanda", 'Muitos insetos são atraídos por luz fria e azulada. Na varanda e no jardim, luz quente ou âmbar tende a atrair menos.'),
]
PRODS = [
 ('PROD-007', 'Arandela Acrilux Constela', 'Cristal facetado · LED 32W · 3 temperaturas'),
 ('PROD-096', 'Luminária de Chão Textura', 'Cúpula dupla · haste preta · bocal E27'),
 ('PROD-1502', 'Arandela Duo Dourada', 'Globo + spot de leitura · LED 6W · 3000K'),
 ('PROD-1833', 'Plafon Cristal Quadrado', 'Cristal e cromado · LED · com controle'),
 ('PROD-3592', 'Lâmpada Balloon Fumê', 'Filamento · 4W · luz âmbar · E27'),
 ('PROD-225', 'Filamento Diamante Pirâmide', '4W · 2200K · luz âmbar · E27'),
 ('PROD-128', 'Arandela Altisse Gold', 'Dourada · LED 9W · 3 temperaturas'),
 ('PROD-1312', 'Pendente Bastão de Cristal', 'Dourado · LED 6W · 3000K'),
 ('PROD-1842', 'Plafon Acrílico Dourado', '99 x 67 cm · LED 3500K a 6500K'),
 ('PROD-3675', 'Pendente Profillo', 'Linear dourado · LED 40W · 3000K'),
 ('PROD-065', 'Luminária de Leitura Lector', 'Braço articulado · LED 6W · 3 temperaturas'),
 ('PROD-1286', 'Pendente Orion', 'Rose gold ou grafite · LED 6+2W · 3000K'),
 ('PROD-1455', 'Arandela One Way 60cm', 'Luz indireta · LED 12W · 3 temperaturas'),
 ('PROD-1440', 'Arandela Mirror 50cm', 'Para espelhos e quadros · LED 12W'),
]

TT = {'varal-de-luzes': 'Varal de luzes para as festas', 'prod-3645': 'Pendente Anelli Cobre',
      'lojista-venda-em-kit': 'Lojista: venda em kit', 'prod-2342': 'Plafon Yael Dourado'}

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
                    name = f"d{p['day']}-{p['slug']}" + (f"-{k}" if len(p['slides']) > 1 else '') + '.jpg'
                    r.render(s, R/'posts'/SEM/name); files.append(f'{PB}/{name}')
                first = R/'posts'/SEM/files[0].split('/')[-1]
                t = r.render(teaser_post(img(first), TT[p['slug']]), R/'stories'/'banco'/f"teaser-post-{p['slug']}.jpg", 1080, 1920)
                res['teaser'][p['titulo']] = f'{SB}/{t.name}'
                res['posts'].append(dict(data=f"2026-12-{p['day']}", titulo=p['titulo'], imagens=files, legenda=p['caption']))
        if not only or 'stories' in only:
            for slug, t, x in DICAS:
                out = r.render(dica_story(t, x), R/'stories'/'banco'/f'dica-{slug}.jpg', 1080, 1920); res['dica'].append(f'{SB}/{out.name}')
            for code, nm, info in PRODS:
                out = r.render(prod_story(code, nm, info), R/'stories'/'banco'/f'produto-{code}.jpg', 1080, 1920); res['produto'].append(f'{SB}/{out.name}')
        if not only or 'reels' in only:
            for data, slug, (scenes, cap), i in REELS:
                est = estilo(i); name = f"r{i:02d}-{data[8:]}-{slug}"
                out = build(scenes, R/'reels'/SEM/f'{name}.mp4', r, est, work=f'/home/claude/work/_reel_{i}')
                capa = out.with_name(out.stem + '-capa.jpg')
                t = r.render(story_post(img(capa), 'Reel novo no feed', 'Dá o play lá no perfil ▶', 'Comenta e compartilha · @lumifa.br'), R/'stories'/'banco'/f'teaser-reel-{slug}.jpg', 1080, 1920)
                res['teaser'][slug] = f'{SB}/{t.name}'
                res['reels'].append(dict(id=f'reel-{i:02d}', data=data, hora='19:00', titulo=slug, video=f'{RB}/{name}.mp4', capa=f'{RB}/{name}-capa.jpg',
                                         legenda=fix_tags(cap), musica=f"estilo({i}) {est['groove']} {est['bpm']} BPM {est['prog']}", status='programado'))
                print(name, est, flush=True)
    prev = json.load(open('/home/claude/work/semana07.json')) if Path('/home/claude/work/semana07.json').exists() else {}
    for k, v in res.items():
        if k == 'teaser': prev.setdefault('teaser', {}).update(v)
        elif v: prev[k] = v
    json.dump(prev, open('/home/claude/work/semana07.json', 'w'), ensure_ascii=False, indent=1)
    print({k: len(v) for k, v in prev.items()})

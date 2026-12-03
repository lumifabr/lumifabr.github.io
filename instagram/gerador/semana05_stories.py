"""Stories novos para 08–14/12/2026: 14 dicas inéditas, 14 produtos inéditos e teasers dos 3 Reels do estoque."""
import json
from layouts import *
from reel import bg
from semana03_stories import dica_story, prod_story
R = REPO/'instagram'
OUT = R/'stories'/'banco'
SB = 'https://www.lumifa.com.br/instagram/stories/banco'

DICAS = [
 ('luzes-de-natal', f"Luzes de <span class='gold'>Natal</span> com segurança", 'Prefira cordões de LED: esquentam menos e gastam pouco. Não sobrecarregue benjamins e, na área externa, use só peças próprias para uso externo.'),
 ('tamanho-do-lustre', f"O tamanho certo do <span class='gold'>lustre</span>", 'Some comprimento e largura da sala, em metros, e multiplique por 8: é o diâmetro aproximado em cm. Sala de 4 x 5 m → lustre de cerca de 70 cm.'),
 ('embutir-ou-sobrepor', f"Painel de <span class='gold'>embutir</span> ou de sobrepor?", 'O de embutir precisa de forro (gesso ou PVC) com recorte na medida. Sem forro, direto na laje, o certo é o de sobrepor.'),
 ('lavanderia', f"Luz na <span class='gold'>lavanderia</span>", 'Luz neutra (4000K) e bem distribuída ajuda a enxergar manchas e as cores reais das roupas. Perto do tanque, prefira luminárias protegidas contra umidade.'),
 ('garagem', f"<span class='gold'>Garagem</span> bem iluminada", 'Plafons ou painéis de sobrepor com luz neutra ou fria (4000K a 6500K) dão boa visibilidade para manobrar e ver obstáculos no chão.'),
 ('quarto-do-bebe', f"Luz no <span class='gold'>quarto do bebê</span>", 'O bebê passa muito tempo olhando para o teto: evite spot ou lâmpada aparente sobre o berço. Para as mamadas da noite, uma luz baixa e quente.'),
 ('ventilador-de-teto', f"<span class='gold'>Ventilador</span> de teto com luz", 'Deixe as pás a pelo menos 2,30 m do piso. O modelo com luz LED integrada ilumina e ventila usando um ponto só no teto.'),
 ('spot-direcionavel', f"Spot fixo ou <span class='gold'>direcionável</span>?", 'O fixo joga a luz reto para baixo: ótimo para luz geral. O direcionável gira e mira em quadros, nichos e paredes de destaque.'),
 ('altura-do-abajur', f"A altura certa do <span class='gold'>abajur</span>", 'Na mesa lateral, a borda de baixo da cúpula deve ficar mais ou menos na altura dos olhos de quem está sentado: ilumina sem ofuscar.'),
 ('cintilacao', f"O teste da <span class='gold'>cintilação</span>", 'Aponte a câmera do celular para a lâmpada acesa: listras escuras na tela podem indicar cintilação (flicker), que cansa a vista. Bons drivers evitam o efeito.'),
 ('selo-inmetro', f"Procure o selo do <span class='gold'>Inmetro</span>", 'Lâmpadas LED vendidas no Brasil precisam de certificação do Inmetro. O selo indica que potência, fluxo luminoso e segurança foram avaliados.'),
 ('corredor', f"Corredor <span class='gold'>acolhedor</span>", 'Arandelas na parede a cada 2 a 3 m criam ritmo e deixam o corredor seguro sem luz forte. Luz quente torna a passagem para os quartos mais acolhedora.'),
 ('area-gourmet', f"Luz na <span class='gold'>área gourmet</span>", 'Combine luz direta na bancada e na churrasqueira, para preparar tudo com segurança, com luz quente e indireta onde as pessoas ficam conversando.'),
 ('nichos', f"<span class='gold'>Nichos</span> que brilham", 'Uma fita de LED com perfil no topo do nicho ou um mini spot valoriza objetos e livros. Luz quente deixa madeira e cerâmica ainda mais bonitas.'),
]
PRODS = [
 ('PROD-086', 'Pendente Acrilux Eterna', 'Rose gold · LED 57W · 3 temperaturas'),
 ('PROD-1850', 'Plafon Efeito Madeira', 'Acabamento madeira · LED · bivolt'),
 ('PROD-097', 'Pendente Infina Ring', 'Anéis dourados · LED 56W · 3 temperaturas'),
 ('PROD-2088', 'Tiny Spot Haste Longa', 'Sobrepor · 24V · 3000K · IRC 90'),
 ('PROD-1251', 'Arandela Helix', 'Espiral · LED 6W · 3 temperaturas'),
 ('PROD-2368', 'Arandela Pit', 'Área externa · IP65 · 3000K'),
 ('PROD-123', 'Pendente Altisse Gold', 'Tubo dourado · LED 9W · 3 temperaturas'),
 ('PROD-2066', 'Luminária 10 Spots Dot-Light', 'Embutir · direcionável · 20W · 3000K'),
 ('PROD-3660', 'Pendente Diagon', 'Esfera espelhada · ⌀20 cm · bocal E27'),
 ('PROD-213', 'Lâmpada Filamento G95', 'Luz âmbar 2200K · 4W · bocal E27'),
 ('PROD-052', 'Pendente Bambu Forma', 'Bambu natural · 53 x 40 cm · bocal E27'),
 ('PROD-644', 'Spot Sobrepor Matrix', 'Duplo · LED 4W · 3000K · facho 24°'),
 ('PROD-1269', 'Pendente Auréola 123 cm', 'Linear · LED 36W · 3 temperaturas'),
 ('PROD-2259', 'Spot no Frame Recuado', 'Para 3 lâmpadas PAR20 · bocal E27'),
]
TEASERS = ['luminarias-mesa', 'luz-caminho', 'dica-vitrine']

if __name__ == '__main__':
    reels = {c['titulo']: c for c in json.load(open(R/'calendario-reels-semana-01.json'))}
    res = {'dica': [], 'produto': [], 'teaser': {}}
    with Renderer() as r:
        for slug, t, x in DICAS:
            out = r.render(dica_story(t, x), OUT/f'dica-{slug}.jpg', 1080, 1920); res['dica'].append(f'{SB}/{out.name}')
        for code, n, info in PRODS:
            out = r.render(prod_story(code, n, info), OUT/f'produto-{code}.jpg', 1080, 1920); res['produto'].append(f'{SB}/{out.name}')
        for slug in TEASERS:
            capa = R/'reels'/'semana-01'/reels[slug]['capa'].split('/')[-1]
            out = r.render(story_post(img(capa), 'Reel novo no feed', 'Dá o play lá no perfil ▶', 'Comenta e compartilha · @lumifa.br'), OUT/f'teaser-reel-{slug}.jpg', 1080, 1920)
            res['teaser'][slug] = f'{SB}/{out.name}'
    json.dump(res, open('/home/claude/work/semana05_stories.json', 'w'), indent=1)
    print({k: len(v) for k, v in res.items()})

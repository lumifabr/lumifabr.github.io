"""Acrescenta 22–28/12/2026 ao agenda.json: 4 posts e 3 Reels novos (semana07.py) + 14 dicas, 14 produtos, teasers e chamadas."""
import json, re, datetime as dt
from pathlib import Path
R = Path('/home/claude/lumifabr.github.io/instagram')
SB = 'https://www.lumifa.com.br/instagram/stories/banco'
novos = json.load(open('/home/claude/work/semana07.json'))
ag = json.load(open(R/'agenda.json'))
assert max(e['data'] for e in ag) == '2026-12-21'

def leg(t):
    t = t.replace('💰 R$', '💰 A partir de R$')
    lines = t.split('\n'); last = lines[-1]
    if last.startswith('#'):
        seen = []; [seen.append(h) for h in last.split() if h not in seen]; lines[-1] = ' '.join(seen)
    return '\n'.join(lines)

P = {p['titulo']: p for p in novos['posts']}; NR = {r['titulo']: r for r in novos['reels']}
feed = [('post', 'Dica: varal de luzes para as festas'), ('reel', 'brilho-dourado'), ('post', 'Pendente LED Anelli Cobre 49W'),
        ('reel', 'dica-quarto-de-hospedes'), ('post', 'Lojista: venda o projeto, não só a peça'), ('reel', 'area-externa-verao'),
        ('post', 'Plafon LED Yael 36W Dourado e Branco')]
dicas, produtos = novos['dica'], novos['produto']
assert len(dicas) == 14 and len(produtos) == 14
cal_r = []
d0 = dt.date(2026, 12, 22)
for i, (tipo, chave) in enumerate(feed):
    d = (d0 + dt.timedelta(days=i)).isoformat()
    if tipo == 'post':
        c = P[chave]; assert c['data'] == d, (c['data'], d)
        ag.append(dict(data=d, hora='19:00', tipo='post', titulo=chave, imagens=c['imagens'], legenda=leg(c['legenda']), status='programado'))
    else:
        c = NR[chave]; assert c['data'] == d
        c['legenda'] = leg(c['legenda'])
        ag.append(dict(data=d, hora='19:00', tipo='reel', titulo=chave, video=c['video'], capa=c['capa'], legenda=c['legenda'], status='programado'))
        cal_r.append(dict(c, status=f'agendado ({d} 19:00, agenda.json)'))
    teaser = novos['teaser'][chave]
    st = [('08:30', dicas[2*i]), ('10:30', produtos[2*i]), ('12:30', dicas[2*i+1]), ('15:30', produtos[2*i+1]), ('19:30', teaser), ('21:30', f'{SB}/cta-{[3,1,2][i % 3]}.jpg')]
    for h, u in st: ag.append(dict(data=d, hora=h, tipo='story', imagem=u, status='programado'))
calp = [dict(id=f'semana-07-{k:02d}', data=p['data'], hora='19:00', titulo=p['titulo'], imagens=p['imagens'], legenda=leg(p['legenda']),
             story=novos['teaser'][p['titulo']], status=f"agendado ({p['data']} 19:00, agenda.json)") for k, p in enumerate(novos['posts'], 1)]
json.dump(ag, open(R/'agenda.json', 'w'), ensure_ascii=False, indent=2)
json.dump(calp, open(R/'calendario-semana-07.json', 'w'), ensure_ascii=False, indent=1)
json.dump(cal_r, open(R/'calendario-reels-semana-07.json', 'w'), ensure_ascii=False, indent=1)
print(len(ag), ag[-1]['data'])

"""Acrescenta 15–21/12/2026 ao agenda.json: Reel do estoque (lampadas-decorativas) + 3 posts e 3 Reels novos (semana06.py) + stories novos."""
import json, re, datetime as dt
from pathlib import Path
R = Path('/home/claude/lumifabr.github.io/instagram')
SB = 'https://www.lumifa.com.br/instagram/stories/banco'
novos = json.load(open('/home/claude/work/semana06.json'))
calr = json.load(open(R/'calendario-reels-semana-01.json')); RL = {c['titulo']: c for c in calr}
ag = json.load(open(R/'agenda.json'))
assert max(e['data'] for e in ag) == '2026-12-14'

def leg(t):
    t = re.sub(r'(PROD-\d+) · R\$ ([\d.,]+)', r'\1 · 💰 a partir de R$ \2', t)
    t = re.sub(r'(PROD-\d+) · a partir de R\$', r'\1 · 💰 a partir de R$', t)
    t = t.replace('💰 R$', '💰 A partir de R$')
    lines = t.split('\n'); last = lines[-1]
    if last.startswith('#'):
        seen = []; [seen.append(h) for h in last.split() if h not in seen]; lines[-1] = ' '.join(seen)
    return '\n'.join(lines)

P = {p['titulo']: p for p in novos['posts']}; NR = {r['titulo']: r for r in novos['reels']}
feed = [('reel', 'lampadas-decorativas'), ('post', 'Dica: a luz certa para a ceia'), ('reel', 'centro-da-mesa'),
        ('post', 'Pendente LED Prisma Cristal D600mm'), ('reel', 'dica-hall-de-entrada'),
        ('post', 'Lojista: como expor luminárias e vender mais'), ('reel', 'pendentes-bambu')]
dicas, produtos = novos['dica'], novos['produto']
assert len(dicas) == 14 and len(produtos) == 14
cal_new = []
d0 = dt.date(2026, 12, 15)
for i, (tipo, chave) in enumerate(feed):
    d = (d0 + dt.timedelta(days=i)).isoformat()
    if tipo == 'post':
        c = P[chave]
        ag.append(dict(data=d, hora='19:00', tipo='post', titulo=chave, imagens=c['imagens'], legenda=leg(c['legenda']), status='programado'))
        teaser = novos['teaser'][chave]
    else:
        c = RL.get(chave) or NR[chave]
        c['legenda'] = leg(c['legenda'])
        ag.append(dict(data=d, hora='19:00', tipo='reel', titulo=chave, video=c['video'], capa=c['capa'], legenda=c['legenda'], status='programado'))
        teaser = novos['teaser'][chave]
        if chave in RL: RL[chave]['status'] = f'agendado ({d} 19:00, agenda.json)'
        else: cal_new.append(dict(c, data=d, hora='19:00', status=f'agendado ({d} 19:00, agenda.json)'))
    st = [('08:30', dicas[2*i]), ('10:30', produtos[2*i]), ('12:30', dicas[2*i+1]), ('15:30', produtos[2*i+1]), ('19:30', teaser), ('21:30', f'{SB}/cta-{[3,1,2][i % 3]}.jpg')]
    for h, u in st: ag.append(dict(data=d, hora=h, tipo='story', imagem=u, status='programado'))
# calendário dos posts novos (registro)
calp = [dict(id=f'semana-06-{k:02d}', data=f"{p['data']}", hora='19:00', titulo=p['titulo'], imagens=p['imagens'], legenda=leg(p['legenda']),
             story=novos['teaser'][p['titulo']], status=f"agendado ({p['data']} 19:00, agenda.json)") for k, p in enumerate(novos['posts'], 1)]
json.dump(ag, open(R/'agenda.json', 'w'), ensure_ascii=False, indent=2)
json.dump(calr, open(R/'calendario-reels-semana-01.json', 'w'), ensure_ascii=False, indent=1)
json.dump(calp, open(R/'calendario-semana-06.json', 'w'), ensure_ascii=False, indent=1)
json.dump(cal_new, open(R/'calendario-reels-semana-06.json', 'w'), ensure_ascii=False, indent=1)
print(len(ag), ag[-1]['data'])

"""Raggruppa i run del logbook. uso: python3 group_runs.py  (legge logbook_2026-12-01.csv)"""
import csv, re
from itertools import groupby

REF = 'FE4519 (DM348, ASIC4)'
# conf -> (DUT, REF), letti dalle intestazioni CONF del foglio
MISLAB = 'FE4587 (ASIC{}; loggato FE3871, ALDO off ~0.25V)'
CONF = {'74.00': (MISLAB.format(6) + ' [beam su ASIC7]', 'FE4502 (DM317, ASIC4)'),
        '75.00': (MISLAB.format(7), 'FE4502 (DM317, ASIC4)'),
        '76.00': (MISLAB.format(7), REF),
        '77.00': ('FE4405 (PKU R,D)', REF), '79.00': ('FE4405 (PKU R,D)', REF),
        '80.00': ('FE3871 vero (PKU A,R)', REF),
        '82.00': ('FE3966 (DM9000)', REF), '84.00': ('FE3959 (DM9003)', REF),
        '85.00': ('FE4008 (DM9005)', REF), '91.00': ('FE4008 (DM9005)', REF),
        '87.00': ('FE3904 (DM9001)', REF), '89.00': ('FE3903 (DM9004)', REF),
        '93.00': ('FE3799 (DM9002)', REF),
        '95.00': ('FE4519 (DM348, ASIC4) @45deg', 'FE4587 (ASIC7) @52deg')}
CONF.update({c: ('FE4587 (PKU AA)', REF) for c in ('78.00', '81.00', '83.00', '86.00', '88.00', '90.00', '92.00', '94.00')})

# primo run del blocco -> (lettura MCP, motivo). * = dedotto, non scritto esplicitamente
READOUT = [
    (3807, 'antecedente', 'prima di "Digitizer Included in H4DAQ"'),
    (3920, 'digitizer', '"Digitizer Included in H4DAQ"'),
    (3970, 'dubbio', '"we remove the MCP and digitizer in the following runs"; poi HV MCP rimossa; nessuna lettura dichiarata'),
    (3989, 'assente', 'run 3989-3994: MCP non presente (indicazione esterna, non scritta nel log)'),
    (3995, 'dubbio', '"we remove the MCP and digitizer in the following runs"; poi HV MCP rimossa; nessuna lettura dichiarata'),
    (4022, 'dubbio', '"MCP in", ma lettura non dichiarata'),
    (4076, 'digitizer', 'run 4076-4100: MCP letto dal digitizer (indicazione esterna, non scritta nel log)'),
    (4101, 'dubbio', 'come da 4022: lettura non dichiarata'),
    (4173, 'oscilloscopio', '"oscilloscope" (CONF 83)'),
    (4193, 'dubbio', 'CONF 84-85: non dichiarato, tra due CONF a oscilloscopio'),
    (4237, 'oscilloscopio', '"oscilloscope" (CONF 86)'),
    (4248, 'dubbio', 'CONF 87: non dichiarato'),
    (4268, 'digitizer', '"digitizer" (CONF 88)'),
    (4289, 'dubbio', 'CONF 89: non dichiarato (probabile digitizer, come CONF 88 e 90)'),
    (4303, 'digitizer*', 'CONF 90: dedotto da "digitizer disabled" a 4361'),
    (4361, 'oscilloscopio', '"digitizer disabled. triggered by the scope"'),
    (4368, 'oscilloscopio', 'run 4368, 4369, 4371 (v_max): MCP letto dall\'oscilloscopio (indicazione esterna, non scritta nel log)'),
    (4378, 'dubbio', 'CONF 91-94: non dichiarato'),
    (4391, 'digitizer', 'run 4391: MCP letto dal digitizer (indicazione esterna, non scritta nel log)'),
    (4392, 'dubbio', 'CONF 91-94: non dichiarato'),
    (4404, 'digitizer', 'run 4404-4409: MCP letto dal digitizer (indicazione esterna, non scritta nel log)'),
    (4427, 'digitizer', '"Wire chambers + MCP read by digitizer"'),
    (4441, 'oscilloscopio', '"oscilloscope"'),
    (4479, 'digitizer', '"digitizer"'),
    (4488, 'dubbio', '"MCP photonis #1": lettura non dichiarata'),
    (4490, 'oscilloscopio', '"MCP oscilloscope config"'),
    (4517, 'oscilloscopio*', '"photonis tests", canali scope nei commenti 4521-4528'),
    (4529, 'digitizer', '"moving to digitizer"'),
    (4530, 'dubbio', '"forgot to include digitizer": MCP non letto'),
    (4531, 'digitizer', '"moving to digitizer"')]

NOTES = {3810: 'attGain incerto: "comment attgain in .ini"', 3811: 'loggato attGain=0 ma commento "set attgain to 7"',
         3820: 'RED alarm', 3873: 'loggato due volte (ithE 4 e 6)', 4036: 'riga vuota nel log (MCP alignment)',
         3970: 'ambiguo se il digitizer sia già rimosso qui', 4146: 'stesse impostazioni di 4150 ma solo ith1=3',
         4128: 'spill vuoti', 4143: 'spill centrali vuoti', 4150: 'spill 20-29 mancanti',
         4174: 'delayE loggato 0b11111111 (8 bit), letto 0b1111111', 4175: 'delayE loggato 0b11111111 (8 bit), letto 0b1111111',
         4249: 'delayE forse errato: a 4258 si dice che il valore era 0b0111111', 4252: 'OV 3.00 impostato per errore',
         4304: 'riga vuota nel log', 4324: 'ithE=1 (gli altri 20)', 4340: 'loggato due volte', 4463: 'loggato due volte',
         4335: 'picco energia troppo alto con attGain=1', 4400: 'delayE e attGain troppo bassi',
         4477: 'RAW CANCELLATO', 4516: 'ultimi spill vuoti', 4511: 'fermato con ctrl+c', 4529: 'muoni',
         4521: 'lo scope non salva C3 e C4', 4303: 'ithE=5 probabilmente errato'}
for lo, hi, t in [(4013, 4022, 'config errata ("bad runs")'), (4173, 4175, 'DAQ config errata secondo il log'),
                  (4457, 4467, 'range_e errato'), (4218, 4220, 'nessun dato sul DUT (validi per REF+MCP)'),
                  (4294, 4296, '"wrong delayE"'), (4386, 4389, 'energia molto bassa'),
                  (3941, 3952, '"ithE scan for DUT" ma fixedAsic=7'), (3989, 3994, 'ith1 vuoto nel log, 10 da indicazione esterna')]:
    for r in range(lo, hi + 1):
        NOTES[r] = '; '.join(filter(None, [NOTES.get(r), t]))

ITH1 = {r: '10' for r in range(3989, 3995)}   # vuoto nel log; 10 da indicazione esterna


def readout(run):
    return [x for x in READOUT if x[0] <= run][-1]

def thr(v):
    v = v.replace(', not used', '').strip()
    if not v: return 'vuoto'
    return 'scan' if not v.isdigit() and v != 'not used' else v.replace('not used', 'non usato')

rows, conf, fixed_asic = [], None, ''
for r in csv.reader(open('logbook_2026-12-01.csv', newline='')):
    s = [c.strip() for c in r]
    if s[0].startswith('CONF'):
        conf = s[0].split()[1]
    if not s[0].isdigit():
        continue
    run, dq = int(s[0]), s[6]
    wrong = ' (versione errata: CONF 84)' if 'wrong version' in dq else ''
    asic4 = 'ASIC 7 fixed' in dq or any('fixedAsic = 7' in c for c in s)
    scanned = 'ASIC4 scansionato, ASIC7 fisso' if asic4 else ''
    base = re.split(r'[; (]', dq)[0].replace('.ini', '')
    ov = 'scan' if 'scan' in s[7] else s[7] or 'vuoto'
    delay = s[12].split(' ')[0].replace('0b11111111', '0b1111111') or 'vuoto'
    i1, i2 = thr(s[8]), thr(s[9])
    i1 = ITH1.get(run, i1)
    dut, ref = CONF[conf]
    key = (dut, ref, readout(run)[1], (base or 'vuoto') + wrong, scanned, ov, delay, s[13] or 'vuoto', i1, i2)
    angle = s[5].replace(' deg', '')
    rows.append((key, run, conf, angle, s[10], '/'.join((s[14], s[16], s[17], s[19].replace('0b', ''), s[20])) if s[14] else ''))

groups = {}
for x in rows:
    groups.setdefault(x[0], []).append(x)

uniq = lambda it: list(dict.fromkeys(i for i in it if i))
def runs_txt(rs):  # lista completa: un intervallo includerebbe run non presenti nel log
    return ' '.join(map(str, sorted(set(rs))))

out = []
for k, m in groups.items():
    rs = [x[1] for x in m]
    out.append(dict(zip(('DUT', 'REF', 'MCP', 'DAQ', 'scansionato', 'OV', 'delayE', 'attGain', 'ith1', 'ith2'), k),
        n=len(set(rs)), run=runs_txt(rs), CONF=' '.join(uniq(x[2][:2] for x in m)), angolo=' '.join(uniq(x[3] for x in m)),
        ithE=' ; '.join(uniq(x[4] for x in m)), fixed=' ; '.join(uniq(x[5] for x in m)),
        note=' | '.join(f'{t}: {" ".join(str(r) for r in sorted(set(rs)) if t in NOTES.get(r, ""))}'
                        for t in uniq(p for r in rs for p in NOTES.get(r, '').split('; ')))))
# ordina per primo run, tenendo insieme DUT+REF+lettura+DAQ
first, last = {}, {}
sec = lambda g: (g['DUT'], g['REF'], g['MCP'], g['DAQ'], g['scansionato'])
for g in out:
    first[sec(g)] = min(first.get(sec(g), 9999), int(g['run'][:4]))
top = {}
for g in out:
    top[g['DUT']] = min(top.get(g['DUT'], 9999), int(g['run'][:4]))
out.sort(key=lambda g: (top[g['DUT']], first[sec(g)], int(g['run'][:4])))
# numerazione congelata: un gruppo con gli stessi run di gruppi.csv tiene il suo G (output già prodotti),
# un gruppo nuovo prende il primo numero libero dopo il massimo
try:
    old = {g['run']: int(g['G']) for g in csv.DictReader(open('gruppi.csv'))}
except FileNotFoundError:
    old = {}
nxt = max(old.values(), default=0)
for g in out:
    if g['run'] not in old:
        nxt += 1
    g['G'] = old.get(g['run'], nxt)
assert len({g['G'] for g in out}) == len(out)

# autocontrollo: ogni riga del log in un solo gruppo, nessuna persa
logged = {int(m[1]) for m in re.finditer(r'^(\d{4}),', open('logbook_2026-12-01.csv').read(), re.M)}
assert logged == {int(r) for g in out for r in g['run'].split()}
assert sum(len(m) for m in groups.values()) == len(rows)

cols = ['G', 'DUT', 'REF', 'MCP', 'DAQ', 'scansionato', 'OV', 'delayE', 'attGain', 'ith1', 'ith2', 'n', 'run', 'CONF', 'angolo', 'ithE', 'fixed', 'note']
with open('gruppi.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, cols); w.writeheader(); w.writerows(sorted(out, key=lambda g: g['G']))

with open('gruppi.md', 'w') as f:
    p = lambda *a: print(*a, file=f)
    p(f'# Gruppi di run ({len(logged)} run, {len(out)} gruppi)\n')
    p('`fixed` = impostazioni del modulo fisso: OV/ith2/ithE/delayE/attGain. `*` = lettura MCP dedotta. "scan" = almeno un valore variabile nel run.\n')
    p('## Lettura MCP: da dove viene\n\n| dal run | lettura | motivo |\n|---|---|---|')
    for a, b, c in READOUT: p(f'| {a} | {b} | {c} |')
    for dut, gs in groupby(out, key=lambda g: g['DUT']):
        p(f'\n## DUT {dut}')
        for k, ss in groupby(gs, key=sec):
            p(f'\n### REF {k[1]} · MCP: {k[2]} · `{k[3]}`' + (f' · {k[4]}' if k[4] else ''))
            p('\n| G | OV | delayE | attGain | ith1 | ith2 | n | run | CONF | angolo | ithE | fixed | note |\n' + '|---' * 13 + '|')
            for g in ss:
                p('| ' + ' | '.join(str(g[c]).replace('|', '/') for c in ['G', 'OV', 'delayE', 'attGain', 'ith1', 'ith2', 'n', 'run', 'CONF', 'angolo', 'ithE', 'fixed', 'note']) + ' |')
print(len(rows), 'righe,', len(logged), 'run,', len(out), 'gruppi')

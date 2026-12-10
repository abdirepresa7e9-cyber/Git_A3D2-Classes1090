#!/usr/bin/env python3
"""Registre de pràctiques i generador estàtic. Només biblioteca estàndard."""
import argparse
import base64
import html
import json
import os
from pathlib import Path
import re
import subprocess
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
REG = ROOT / 'activitats.json'
INDEX = ROOT / 'index.html'
XP_ACTIVITAT = 100
XP_NIVELL = 500
MARK = 'PORTAL-ACTIVITAT:'


def load():
    return json.loads(REG.read_text(encoding='utf-8'))['activitats']


def save(records):
    REG.write_text(json.dumps({'activitats': records}, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')


def esc(s):
    return html.escape(str(s), quote=True)


def url(s):
    return esc(urllib.parse.quote(s, safe='/'))


def roots():
    return sorted(p.relative_to(ROOT).as_posix() for p in (ROOT/'practiques').iterdir()
                  if not p.name.startswith('.') and p.name.lower() not in {'readme.md', 'readme.txt'}
                  and not p.is_symlink() and (p.is_file() or any(q.is_file() and not q.is_symlink() and not any(part.startswith('.') for part in q.relative_to(p).parts) for q in p.rglob('*'))))


def pending(records):
    return sorted(set(roots()) - {r['arrel'] for r in records})


def files(root):
    p = ROOT/root
    if p.is_file():
        return [p]
    return sorted(q for q in p.rglob('*') if q.is_file() and not q.is_symlink()
                  and not any(part.startswith('.') for part in q.relative_to(p).parts))


def entry(record):
    root = record['arrel']
    if root is None:
        return record['entrada']
    p = ROOT/root
    if not p.exists():
        return None
    old = record['entrada']
    if old and old.startswith(root+'/') and (ROOT/old).is_file():
        return old
    if p.is_file():
        return root
    for name in ('index.html', 'index.htm'):
        if (p/name).is_file():
            return f'{root}/{name}'
    ff = files(root)
    pages = [q for q in ff if q.suffix.lower() in {'.html', '.htm'}]
    if len(pages) == 1:
        return pages[0].relative_to(ROOT).as_posix()
    if len(ff) == 1:
        return ff[0].relative_to(ROOT).as_posix()
    if not ff:
        return None
    # Diversos documents o pàgines: índex propi sense tocar els fitxers originals.
    dest = ROOT/'portals'/f"{record['id']}.html"
    dest.parent.mkdir(exist_ok=True)
    links = '\n'.join(f'<li><a href="../{url(q.relative_to(ROOT).as_posix())}">{esc(q.relative_to(p).as_posix())}</a></li>' for q in ff)
    dest.write_text(f'''<!doctype html>
<html lang="ca"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{esc(record['nom'])}</title><link rel="stylesheet" href="../css/style.css"></head>
<body><main class="wrap content"><p><a href="../index.html#activitats">Tornar a l’índex</a></p><section class="panel portal-content"><h1>{esc(record['nom'])}</h1><p>Fitxers de l’activitat</p><ul>{links}</ul></section></main></body></html>\n''', encoding='utf-8')
    return dest.relative_to(ROOT).as_posix()


def register(records, root, name, replace=None):
    if root not in pending(records):
        raise ValueError('La ruta no és una activitat nova pendent.')
    if replace:
        r = next((r for r in records if r['arrel'] == replace), None)
        if r is None or replace in roots():
            raise ValueError('La ruta antiga ha d’estar registrada i ja no ha d’existir.')
        r['arrel'] = root
        r['entrada'] = ''
        return r
    name = name.strip()
    if not name or len(name) > 100 or any(ord(c) < 32 for c in name):
        raise ValueError('Escriu un nom d’entre 1 i 100 caràcters.')
    r = {'id': f'activitat-auto-{len(records)+1:03d}', 'nom': name, 'arrel': root, 'entrada': '', 'original': False}
    records.append(r)
    return r


def card(r, number, href):
    button = (f'<a class="button primary" href="{url(href)}">Entrar al portal <span aria-hidden="true">›</span></a>'
              if href else '<p class="muted">Fitxers no disponibles</p>')
    return f'''      <article class="portal" id="{esc(r['id'])}">
       <div class="portal-art">
        <img alt="" height="136" loading="lazy" src="assets/images/portals/biblioteca.svg" width="240"/>
        <span aria-hidden="true" class="portal-glow ambient"></span>
        <span class="region-number">ACTIVITAT {number:02d}</span>
       </div>
       <div class="portal-content">
        <p class="eyebrow">Nova crònica</p>
        <h3>{esc(r['nom'])}</h3>
        <p class="subtitle">Pràctica del curs</p>
        <p>Consulta els fitxers d’aquesta activitat.</p>
        {button}
       </div>
      </article>'''


def block(text, label, content):
    start, end = f'<!-- {label}: INICI -->', f'<!-- {label}: FI -->'
    if text.count(start) != 1 or text.count(end) != 1:
        raise ValueError(f'No s’han trobat els marcadors únics de {label}.')
    a, b = text.index(start)+len(start), text.index(end)
    if b < a:
        raise ValueError('Marcadors desordenats.')
    return text[:a]+'\n'+content+'\n     '+(' ' if label == 'PORTALS AUTOMATICS' else '')+text[b:]


def render(records):
    s = INDEX.read_text(encoding='utf-8')
    added = []
    available = local = 0
    for number, r in enumerate(records, 1):
        href = entry(r)
        if href:
            available += 1
            local += r['arrel'] is not None
            r['entrada'] = href
        if r['original']:
            # Les quatre targetes inicials mantenen la seva il·lustració i el text.
            if r['arrel'] is not None:
                pattern = r'(<article class="portal" id="'+re.escape(r['id'])+r'">.*?</article>)'
                def replace_link(m):
                    return re.sub(r'(<a class="button primary" href=")[^"]*(")', lambda a: a[1]+url(href or r['entrada'])+a[2], m[0], count=1)
                s = re.sub(pattern, replace_link, s, count=1, flags=re.S)
        else:
            added.append(card(r, number, href))
    xp = len(records)*XP_ACTIVITAT
    level, remainder = 1+xp//XP_NIVELL, xp%XP_NIVELL
    progress = f'''     <section class="panel activity-progress" aria-labelledby="progres-title">
      <div>
       <p class="eyebrow">✦ REGISTRE DE L’AVENTURA</p>
       <h3 id="progres-title">Activitats publicades</h3>
       <p class="activity-count"><strong>{available}</strong> activitats disponibles</p>
       <p class="small muted">{local} pujades al repositori · {available-local} {"enllaç extern" if available-local == 1 else "enllaços externs"}</p>
      </div>
      <div>
       <div class="xp-header"><strong class="gold">NIVELL {level}</strong><span class="small">{xp} XP totals</span></div>
       <progress aria-label="Experiència cap al nivell següent" value="{remainder}" max="{XP_NIVELL}">{remainder} / {XP_NIVELL}</progress>
       <p class="small muted xp-note">{remainder} / {XP_NIVELL} XP · Cada activitat nova: +{XP_ACTIVITAT} XP. Les edicions no sumen XP.</p>
      </div>
     </section>'''
    s = block(s, 'PROGRES AUTOMATIC', progress)
    s = block(s, 'PORTALS AUTOMATICS', '\n'.join(added))
    INDEX.write_text(s, encoding='utf-8')
    save(records)


def api(path, data=None, method=None):
    req = urllib.request.Request('https://api.github.com'+path,
        data=json.dumps(data).encode() if data is not None else None,
        headers={'Authorization': 'Bearer '+os.environ['GH_TOKEN'], 'Accept': 'application/vnd.github+json', 'X-GitHub-Api-Version':'2022-11-28'}, method=method)
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read()
        return json.loads(raw) if raw else None


def marker(root):
    return MARK+base64.urlsafe_b64encode(root.encode()).decode()


def decode_issue(issue):
    if issue.get('user',{}).get('login') != 'github-actions[bot]' or 'pull_request' in issue:
        return None
    m = re.search(r'<!-- '+MARK+r'([A-Za-z0-9_=-]+) -->', issue.get('body') or '')
    if m:
        try: return base64.urlsafe_b64decode(m[1]).decode()
        except (ValueError, UnicodeError): return None
    return None


def git(*args):
    return subprocess.run(['git', *args], cwd=ROOT, check=True, text=True, capture_output=True).stdout


def github(records):
    repo = '/repos/'+os.environ['GITHUB_REPOSITORY']
    event = json.loads(Path(os.environ['GITHUB_EVENT_PATH']).read_text())
    issue_to_close = None
    if os.environ['GITHUB_EVENT_NAME'] == 'issue_comment':
        issue = event['issue']; root = decode_issue(issue)
        if not root or root not in pending(records):
            return
        login = event['comment']['user']['login']
        permission = api(repo+'/collaborators/'+urllib.parse.quote(login, safe='')+'/permission')['permission']
        if permission not in {'admin','write','maintain'}:
            raise PermissionError('Només les persones amb permís d’escriptura poden registrar activitats.')
        body = event['comment']['body'].strip()
        name = re.fullmatch(r'nom:\s*([^\r\n]+)', body, re.I)
        replacement = re.fullmatch(r'substitueix:\s*([^\r\n]+)', body, re.I)
        if not (name or replacement):
            return
        register(records, root, name[1] if name else '', replacement[1].strip() if replacement else None)
        issue_to_close = issue['number']
    render(records)
    git('add','--','index.html','activitats.json')
    if (ROOT/'portals').exists(): git('add','--','portals')
    if git('diff','--cached','--name-only').strip():
        git('-c','user.name=github-actions[bot]','-c','user.email=41898282+github-actions[bot]@users.noreply.github.com','commit','-m','Actualitza els portals i el progrés')
        git('push','origin','HEAD:refs/heads/'+event['repository']['default_branch'])
    if issue_to_close:
        api(f'{repo}/issues/{issue_to_close}/comments', {'body':'Activitat registrada. El portal i el progrés s’han actualitzat.'})
        api(f'{repo}/issues/{issue_to_close}', {'state':'closed'}, 'PATCH')
    existing = set()
    page = 1
    while True:
        batch = api(repo+f'/issues?state=open&per_page=100&page={page}')
        existing.update(decode_issue(i) for i in batch)
        if len(batch)<100: break
        page += 1
    for root in pending(records):
        if root in existing: continue
        api(repo+'/issues', {'title':f'Nom del portal: {root}'[:240], 'body':f'''S’ha detectat una activitat nova a `{root}`.

Quin nom vols que aparegui a l’índex? Respon amb un comentari, per exemple:

`nom: Flexbox`

Si és una substitució amb canvi de nom o de ruta (i has eliminat l’antiga), respon en canvi amb:

`substitueix: practiques/ruta-antiga`

No se sumarà XP fins que confirmis una activitat nova.

<!-- {marker(root)} -->'''})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['local','render','github'], nargs='?', default='local')
    mode = parser.parse_args().mode
    records = load()
    if mode == 'github': github(records)
    elif mode == 'render': render(records)
    else:
        for root in pending(records):
            answer = input(f'Nova activitat: {root}\nNom del portal (Enter per ometre, o substitueix: ruta-antiga): ').strip()
            if not answer: continue
            if answer.startswith('substitueix:'): register(records,root,'',answer.split(':',1)[1].strip())
            else: register(records,root,answer)
        render(records)
        print(f'{len(records)} activitats registrades. Índex actualitzat.')

if __name__ == '__main__':
    main()

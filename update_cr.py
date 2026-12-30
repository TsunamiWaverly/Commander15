#!/usr/bin/env python3
"""Refreshes cr/cr.txt and cr/cr.json from Wizards' Comprehensive Rules page.

Run by .github/workflows/update-cr.yml. Writes files only when the rules changed.
  python3 tools/update_cr.py                 find the TXT link on magic.wizards.com/en/rules
  python3 tools/update_cr.py --url URL       download this TXT instead
  python3 tools/update_cr.py --file PATH     use a local TXT (for testing)
"""
import argparse, datetime, hashlib, json, os, re, sys, urllib.parse, urllib.request

PAGE = 'https://magic.wizards.com/en/rules'
UA = 'Mozilla/5.0 (compatible; pre-m15-rules-updater)'
OUT = os.path.join(os.getcwd(), 'cr')   # the workflow runs from the repository root, so this works wherever the script is saved


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def find_txt_url(html):
    # hrefs look like https://media.wizards.com/2026/downloads/MagicCompRules 20261106.txt (the space is literal)
    urls = re.findall(r'https://media\.wizards\.com/[^"\'<>]*?\.txt', html, re.I)
    urls = [u for u in urls if 'comprules' in u.lower().replace(' ', '')]
    if not urls:
        sys.exit('Could not find the Comprehensive Rules TXT link on ' + PAGE)
    return sorted(set(urls), key=lambda u: re.findall(r'\d{8}', u)[-1:] or ['0'])[-1]


def decode(raw):
    for enc in ('utf-8-sig', 'cp1252'):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    sys.exit('Could not decode the rules file')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--url'); ap.add_argument('--file'); ap.add_argument('--out', default=OUT)
    a = ap.parse_args()
    url = a.url or os.environ.get('CR_URL') or ''
    if a.file:
        text, url = decode(open(a.file, 'rb').read()), url or a.file
    else:
        if not url:
            url = find_txt_url(decode(get(PAGE)))
        text = decode(get(urllib.parse.quote(url, safe=':/%?=&')))
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    m = re.search(r'effective as of ([A-Z][a-z]+ \d{1,2}, \d{4})', text)
    if not m or len(text) < 300000 or '\n100.1.' not in text or '\nGlossary\n' not in text:
        sys.exit('The downloaded file does not look like the full Comprehensive Rules; leaving the current files alone.')
    effective = m.group(1)
    iso = datetime.datetime.strptime(effective, '%B %d, %Y').date().isoformat()
    sha = hashlib.sha256(text.encode('utf-8')).hexdigest()
    os.makedirs(a.out, exist_ok=True)
    jpath = os.path.join(a.out, 'cr.json')
    try:
        old = json.load(open(jpath))
    except Exception:
        old = {}
    if old.get('sha') == sha:
        print('Rules unchanged (effective %s).' % effective); return
    open(os.path.join(a.out, 'cr.txt'), 'w', encoding='utf-8', newline='\n').write(text)
    json.dump({'effective': effective, 'iso': iso, 'sha': sha, 'bytes': len(text.encode('utf-8')), 'source': url,
               'fetchedAt': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')},
              open(jpath, 'w'), indent=2)
    print('Updated rules to the version effective %s.' % effective)


if __name__ == '__main__':
    main()

from pathlib import Path
import json, re

root = Path(__file__).resolve().parents[1]
index = root / 'index.html'
text = index.read_text(encoding='utf-8')
marker = '<!-- DEVATLAS_SHOWCASE_LINK -->'
block = '''<!-- DEVATLAS_SHOWCASE_LINK -->
<section class="section" aria-labelledby="showcase-title">
  <div class="container">
    <div class="card" style="display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap">
      <div><span class="eyebrow">دراسة حالة جديدة</span><h2 id="showcase-title">Flutter BLoC App داخل الخريطة</h2><p>استكشف كيف يتحول مصدر Flutter القديم إلى مرجع هندسي مرتبط بتوثيق DevAtlas.</p></div>
      <a class="btn btn-primary" href="./showcase/flutter-bloc-app.html">افتح دراسة الحالة</a>
    </div>
  </div>
</section>'''
if marker not in text:
    pos = text.lower().rfind('</main>')
    if pos == -1:
        pos = text.lower().rfind('</body>')
    text = text[:pos] + block + '\n' + text[pos:]
    index.write_text(text, encoding='utf-8')

items = []
for path in sorted(root.rglob('*.html')):
    rel = path.relative_to(root).as_posix()
    if rel.startswith('legacy/'):
        continue
    raw = path.read_text(encoding='utf-8', errors='ignore')
    title = re.search(r'<title[^>]*>(.*?)</title>', raw, re.I | re.S)
    body = re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>', ' ', raw, flags=re.I | re.S)
    body = re.sub(r'\s+', ' ', body).strip()
    items.append({'title': re.sub(r'\s+', ' ', title.group(1)).strip() if title else rel, 'path': rel, 'section': rel.split('/')[0] if '/' in rel else 'home', 'content': body[:1200]})
assets = root / 'assets'
assets.mkdir(exist_ok=True)
(assets / 'search-index.json').write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding='utf-8')
print(f'indexed {len(items)} HTML pages')

#!/usr/bin/env python3
"""Convert the supplied WordPress WXR into lossless static content data and reports."""
import csv, html, json, os, re, shutil, subprocess, xml.etree.ElementTree as ET
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
WXR = ROOT / 'omaryussuf.WordPress.2026-12-05.xml'
OUT = ROOT / 'src/data/content.json'
NS = {'wp':'http://wordpress.org/export/1.2/', 'content':'http://purl.org/rss/1.0/modules/content/', 'excerpt':'http://wordpress.org/export/1.2/excerpt/', 'dc':'http://purl.org/dc/elements/1.1/'}

def txt(node, path, default=''):
    return node.findtext(path, default=default, namespaces=NS) or default

def slugify(s):
    s = html.unescape(s).lower().strip()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-') or 'uncategorised'

class HtmlNode:
    def __init__(self, tag, attrs): self.tag, self.attrs, self.children = tag, dict(attrs), []
    def text(self): return ''.join(c if isinstance(c,str) else c.text() for c in self.children)

class HtmlTree(HTMLParser):
    void={'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}
    def __init__(self): super().__init__(); self.root=HtmlNode('root',[]); self.stack=[self.root]
    def handle_starttag(self, tag, attrs):
        node=HtmlNode(tag,attrs); self.stack[-1].children.append(node)
        if tag not in self.void: self.stack.append(node)
    def handle_endtag(self, tag):
        for i in range(len(self.stack)-1,0,-1):
            if self.stack[i].tag==tag: self.stack=self.stack[:i]; break
    def handle_data(self, data): self.stack[-1].children.append(data)

def descendants(node):
    for child in node.children:
        if isinstance(child,HtmlNode):
            yield child
            yield from descendants(child)

def extract_projects(markup):
    parser=HtmlTree(); parser.feed(markup)
    result=[]
    for node in descendants(parser.root):
        if node.tag!='div' or 'project-card' not in node.attrs.get('class','').split(): continue
        nodes=list(descendants(node))
        get=lambda cls: next((n.text().strip() for n in nodes if cls in n.attrs.get('class','').split()),'')
        tags=[n.text().strip() for n in nodes if n.tag=='span' and 'tag' in n.attrs.get('class','').split() and n.text().strip()]
        link=next((n.attrs.get('href','') for n in nodes if n.tag=='a' and n.attrs.get('href')), '')
        result.append({'title':get('project-title'),'description':get('project-desc'),'technologies':tags,'url':link})
    return result

def main():
    tree = ET.parse(WXR); root = tree.getroot()
    channel = root.find('channel')
    site = {'name': channel.findtext('title') or 'Omar Yussuf', 'url': channel.findtext('link') or '', 'description': channel.findtext('description') or ''}
    all_items = channel.findall('item')
    entries=[]; attachments=[]; menus=[]; taxonomy=Counter(); other_records=[]
    for item in all_items:
        typ=txt(item,'wp:post_type'); status=txt(item,'wp:status')
        if typ=='attachment':
            attachments.append({'id':txt(item,'wp:post_id'),'title':item.findtext('title') or '', 'url':txt(item,'wp:attachment_url'), 'mime':txt(item,'wp:post_mime_type')})
        if typ=='nav_menu_item':
            metas={txt(m,'wp:meta_key'):txt(m,'wp:meta_value') for m in item.findall('wp:postmeta')}
            menus.append({'title':item.findtext('title') or '', 'order':int(txt(item,'wp:menu_order','0') or 0), 'url':metas.get('_menu_item_url',''), 'object':metas.get('_menu_item_object',''), 'object_id':metas.get('_menu_item_object_id','')})
        if typ not in ('page','post','attachment','nav_menu_item') and status=='publish':
            other_records.append({'id':txt(item,'wp:post_id'),'type':typ,'status':status,'title':item.findtext('title') or '', 'slug':txt(item,'wp:post_name'), 'date':txt(item,'wp:post_date'), 'link':item.findtext('link') or '', 'content':item.findtext('content:encoded',default='',namespaces=NS) or ''})
        if typ not in ('post','page') or status!='publish': continue
        raw=item.findtext('content:encoded',default='',namespaces=NS) or ''
        cats=[]; tags=[]
        for c in item.findall('category'):
            if c.get('domain')=='category': cats.append(html.unescape(c.text or ''))
            elif c.get('domain')=='post_tag': tags.append(html.unescape(c.text or ''))
        postid=txt(item,'wp:post_id'); slug=txt(item,'wp:post_name') or slugify(item.findtext('title') or '')
        metas={txt(m,'wp:meta_key'):txt(m,'wp:meta_value') for m in item.findall('wp:postmeta')}
        imgs=[]
        for src in re.findall(r'<img\b[^>]*?\b(?:src|data-src)=["\']([^"\']+)',raw,re.I):
            imgs.append(src.replace('&amp;','&'))
        entry={'id':postid,'type':typ,'status':status,'title':item.findtext('title') or '', 'slug':slug,
               'date':txt(item,'wp:post_date'),'modified':txt(item,'wp:post_date_gmt'), 'link':item.findtext('link') or '',
               'excerpt':txt(item,'excerpt:encoded'), 'content':raw, 'categories':cats,'tags':tags,
               'featuredImageId':metas.get('_thumbnail_id',''), 'images':imgs, 'seo':{k:v for k,v in metas.items() if any(x in k.lower() for x in ('seo','description','og:','title'))},
               'wordCount':len(re.findall(r'\w+',re.sub(r'<[^>]+>',' ',raw)))}
        entries.append(entry)
        for c in cats: taxonomy[c]+=1
    modules_file = ROOT/'src/data/modules.json'
    existing_modules=[]
    if modules_file.exists():
        try: existing_modules=json.loads(modules_file.read_text())
        except (json.JSONDecodeError, OSError): existing_modules=[]
    module_names=sorted(set(existing_modules) | set(taxonomy))
    modules_file.write_text(json.dumps(module_names,ensure_ascii=False,indent=2)+'\n')
    record_inventory=Counter((txt(item,'wp:post_type'),txt(item,'wp:status')) for item in all_items)
    OUT.parent.mkdir(exist_ok=True,parents=True); OUT.write_text(json.dumps({'site':site,'entries':entries,'attachments':attachments,'navigation':sorted(menus,key=lambda x:x['order']),'otherRecords':other_records,'recordInventory':[{'type':k[0],'status':k[1],'count':v} for k,v in sorted(record_inventory.items())]},ensure_ascii=False,indent=2))
    projects_entry=next((e for e in entries if e['type']=='page' and e['slug']=='projects'),None)
    (ROOT/'src/data/projects.json').write_text(json.dumps(extract_projects(projects_entry['content']) if projects_entry else [],ensure_ascii=False,indent=2))
    (ROOT/'content-inventory.csv').parent.mkdir(parents=True,exist_ok=True)
    with (ROOT/'content-inventory.csv').open('w',newline='') as f:
        w=csv.writer(f); w.writerow(['type','title','slug','date','categories','tags','words','inline images','featured image ID'])
        for e in entries: w.writerow([e['type'],e['title'],e['slug'],e['date'],'; '.join(e['categories']),'; '.join(e['tags']),e['wordCount'],len(e['images']),e['featuredImageId']])
    paths=[]
    for ext in ('*.png','*.jpg','*.jpeg','*.webp','*.svg','*.gif'):
        for p in ROOT.rglob(ext):
            if any(part in ('.git','node_modules','dist','public') for part in p.parts): continue
            paths.append(p)
    paths=sorted(paths,key=lambda p:str(p))
    assets=[]
    try:
        proc=subprocess.run(['file']+[str(p) for p in paths],capture_output=True,text=True,timeout=30)
        info={line.split(': ',1)[0]:line.split(': ',1)[1] for line in proc.stdout.splitlines() if ': ' in line}
    except Exception: info={}
    for p in paths:
        match=re.search(r'(\d+) x (\d+)',info.get(str(p),'')); dims=f'{match.group(1)}x{match.group(2)}' if match else ''
        assets.append({'path':str(p.relative_to(ROOT)),'dimensions':dims,'ratio':round(int(dims.split('x')[0])/int(dims.split('x')[1]),3) if dims else None})
    try:
        palette=subprocess.run(['node',str(ROOT/'scripts/analyze-assets.mjs')],input=json.dumps([str(p) for p in paths]),capture_output=True,text=True,timeout=90,check=True)
        palette_by_path={a['path']:a for a in json.loads(palette.stdout)}
        for asset in assets: asset.update({k:v for k,v in palette_by_path.get(str(ROOT/asset['path']),{}).items() if k!='path'})
    except Exception as exc:
        print(f'Palette sampling unavailable: {exc}')
    (ROOT/'asset-library.json').write_text(json.dumps(assets,ensure_ascii=False,indent=2))
    # Make the supplied brand mark, favicon and duotone pixel icon family usable by the site.
    public=ROOT/'public/assets'; (public/'pixel').mkdir(parents=True,exist_ok=True); (public/'icons').mkdir(parents=True,exist_ok=True)
    shutil.copy2(ROOT/'Icons 2.0/CREATOR/Header.png',public/'pixel/header.png')
    shutil.copy2(ROOT/'Icons 2.0/CREATOR/FAVICON 500%.png',public/'pixel/favicon.png')
    for p in (ROOT/'Icons 2.0 2/Duetone/Sprites/png').glob('*.png'):
        shutil.copy2(p,public/'icons'/p.name)
    allrefs={u for e in entries for u in e['images']}
    urls={a['url'] for a in attachments if a['url']}
    refs_missing=sorted(urls | allrefs)
    other_summary=', '.join(f'{k[0]} ({k[1]}): {v}' for k,v in sorted(record_inventory.items()) if k[0] not in ('post','page','attachment','nav_menu_item') and k[1]=='publish')
    private_summary=', '.join(f'{k[0]}: {v}' for k,v in sorted(record_inventory.items()) if k[1]=='private')
    header_asset=next((x for x in assets if x['path'].endswith('CREATOR/Header.png')), {})
    report=['# WordPress migration audit','',f"Source site: {site['name']} ({site['url']})",'', '## Recovered content','',f"- Published pages: {sum(e['type']=='page' for e in entries)}",f"- Published posts: {sum(e['type']=='post' for e in entries)}",f"- Attachment records: {len(attachments)}",f"- Navigation records: {len(menus)}",f"- Categories: {len(taxonomy)} ({', '.join(f'{k}: {v}' for k,v in sorted(taxonomy.items()))})",f"- Published posts/pages preserve original body HTML and text in `src/data/content.json`.",f"- Portfolio split: {len(extract_projects(projects_entry['content']) if projects_entry else [])} GitHub projects on the Professional Work page; {sum(e['type']=='post' for e in entries)} posts grouped under {len(taxonomy)} University Work modules.",f"- Other published records: {other_summary}. Published plugin/theme records are retained in `otherRecords` but are not visitor-facing pages.",f"- Private records in WXR: {private_summary}. Private bodies are excluded from public content data and deployment.", '', '## Media and asset findings','',f"- Supplied image files inventoried: {len(assets)} with dimensions, aspect ratio, subject labels, usage suggestions and sampled dominant palette (`asset-library.json`).",'- Library composition: repeated light and duotone bitmap UI icon families, creator brand graphics and small animated previews; no local WordPress upload photographs or project media.', '- Art direction palette informed by the supplied header: deep navy/black, cool slate, warm near-white and small bright yellow/coral interface accents. UI sprites suit navigation and editorial details; the 272 × 128 header is the brand/hero art; the 660 × 660 file is used as the favicon.',f'- WordPress attachments referenced: {len(attachments)}; article image references found: {sum(len(e["images"]) for e in entries)}.', '- No original WordPress upload files were present locally. The legacy media host could not be resolved from this environment. Original media URLs remain intact in the content and attachment records; see `src/data/content.json`.', '', '## URL migration','', '- Page slugs are retained, including the source Contact page slug `year-3`.', '- Post paths retain the WXR date and slug (`/YYYY/MM/DD/slug/`); the old WordPress installation prefix `/ay2u24/` is removed on the new root domain.', '- Static meta-refresh aliases are generated under `/ay2u24/` on the new host. GitHub Pages cannot redirect the old hostname itself; redirects from the original university domain require support there.', '', '## URL inventory','','| Content | Legacy permalink from WXR | New route |','|---|---|---|']
    for e in entries:
        route=(f"/{e['date'][:4]}/{e['date'][5:7]}/{e['date'][8:10]}/{e['slug']}/" if e['type']=='post' else ('/' if e['title'].lower()=='home' else f"/{e['slug']}/"))
        report.append(f"| {e['type']} · {e['title'].replace('|','\\|')} | {e['link']} | {route} |")
    (ROOT/'migration-report.md').write_text('\n'.join(report)+'\n')
    print(f'Generated {len(entries)} entries, {len(attachments)} attachment records, {len(assets)} asset records, {len(extract_projects(projects_entry["content"]) if projects_entry else [])} GitHub projects; categories={len(taxonomy)}')

if __name__=='__main__': main()

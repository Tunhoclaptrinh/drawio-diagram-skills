"""Generate a small static documentation site from the canonical skill sources."""
from pathlib import Path
import argparse,hashlib,html,json,posixpath,re,shutil,struct,unicodedata
ROOT=Path(__file__).resolve().parents[1]
GITHUB='https://github.com/Tunhoclaptrinh/drawio-diagram-skills'
class Site:
    def __init__(self,out):
        self.out=out;self.assets={};self.counter=0
        self.catalog=json.loads((ROOT/'docs/site/catalog.json').read_text())
        for item in self.catalog:
            item['version']=(ROOT/'skills'/item['name']/'VERSION').read_text().strip()
            item['previews']=sorted((ROOT/'skills'/item['name']/'assets/previews').rglob('*.png'))
        self.css=self.asset(ROOT/'docs/site/site.css','site')
        self.js=self.asset(ROOT/'docs/site/site.js','site')
        self.icon=self.asset(ROOT/'docs/site/favicon.svg','site')
    def asset(self,source,kind='media'):
        source=source.resolve()
        if source in self.assets:return self.assets[source]
        data=source.read_bytes();digest=hashlib.sha256(data).hexdigest()[:12]
        parts=source.relative_to(ROOT).parts
        prefix=parts[1] if parts[0]=='skills' else ('legacy-'+source.parent.name if 'images' in parts else '')
        stem=re.sub(r'[^a-zA-Z0-9_-]+','-',(prefix+'-' if prefix else '')+source.stem).strip('-')
        target=Path('assets')/kind/(stem+'.'+digest+source.suffix)
        dest=self.out/target;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
        self.assets[source]=target.as_posix();return target.as_posix()
    def rel(self,route,target):return posixpath.relpath(target,posixpath.dirname(route) or '.')
    def image(self,route,path,title,klass='',eager=False):
        width,height=struct.unpack('>II',path.read_bytes()[16:24]);url=self.rel(route,self.asset(path))
        return f'<button type="button" class="image-button {klass}" data-image="{url}" data-caption="{esc(title)}" aria-label="Phóng lớn: {esc(title)}"><img src="{url}" width="{width}" height="{height}" alt="{esc(title)}" loading="{"eager" if eager else "lazy"}" decoding="async"></button>'
    def code(self,text,language='bash'):
        self.counter+=1;key='snippet-'+str(self.counter)
        return f'<div class="code-block"><div class="code-toolbar"><span>{esc(language)}</span><button class="copy-button" type="button" data-copy="{key}" aria-label="Sao chép câu lệnh">Sao chép</button></div><pre><code id="{key}">{esc(text.rstrip())}</code></pre></div>'
    def inline(self,text,origin):
        text=esc(text)
        slots=[]
        def store(markup):slots.append(markup);return f'@@INLINE{len(slots)-1}@@'
        text=re.sub(r'`([^`]+)`',lambda m:store('<code>'+m[1]+'</code>'),text)
        def link(m):
            label,url=m.groups();url=html.unescape(url)
            if not url.startswith(('https://','http://','#')):
                full=(origin.parent/url.split('#')[0]).resolve()
                try:url=GITHUB+'/blob/main/'+full.relative_to(ROOT).as_posix()
                except ValueError:return label
            return store('<a href="'+esc(url)+'">'+label+'</a>')
        text=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',link,text)
        text=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',text)
        for i,markup in enumerate(slots):text=text.replace(f'@@INLINE{i}@@',markup)
        return text
    def markdown(self,path):
        lines=path.read_text().splitlines();out=[];i=0
        while i<len(lines):
            line=lines[i].strip()
            if not line or line.startswith('# '):i+=1;continue
            if line.startswith('```'):
                language=line[3:] or 'text';i+=1;body=[]
                while i<len(lines) and not lines[i].strip().startswith('```'):body.append(lines[i]);i+=1
                out.append(self.code('\n'.join(body),language));i+=1;continue
            if line.startswith('|') and i+1<len(lines) and re.match(r'^\|?\s*:?-{3}',lines[i+1].strip()):
                rows=[]
                while i<len(lines) and lines[i].strip().startswith('|'):
                    row=[x.strip() for x in lines[i].strip().strip('|').split('|')]
                    if not all(re.fullmatch(r':?-+:?',x) for x in row):rows.append(row)
                    i+=1
                head='<tr>'+''.join('<th scope="col">'+self.inline(x,path)+'</th>' for x in rows[0])+'</tr>'
                body=''.join('<tr>'+''.join('<td>'+self.inline(x,path)+'</td>' for x in row)+'</tr>' for row in rows[1:])
                out.append('<div class="table-wrap"><table><thead>'+head+'</thead><tbody>'+body+'</tbody></table></div>');continue
            if re.match(r'^#{2,5} ',line):
                depth=min(len(line.split()[0])+1,4);out.append(f'<h{depth}>'+self.inline(line.lstrip('# '),path)+f'</h{depth}>');i+=1;continue
            if re.match(r'^(?:- |\d+\. )',line):
                ordered=bool(re.match(r'^\d+\.',line));tag='ol' if ordered else 'ul';items=[]
                while i<len(lines) and re.match(r'^(?:- |\d+\. )',lines[i].strip()):
                    items.append('<li>'+self.inline(re.sub(r'^(?:- |\d+\. )','',lines[i].strip()),path)+'</li>');i+=1
                out.append('<'+tag+'>'+''.join(items)+'</'+tag+'>');continue
            paragraph=[line];i+=1
            while i<len(lines) and lines[i].strip() and not re.match(r'^(?:#|```|\||- |\d+\. )',lines[i].strip()):paragraph.append(lines[i].strip());i+=1
            out.append('<p>'+self.inline(' '.join(paragraph),path)+'</p>')
        return ''.join(out)
    def shell(self,route,title,body,kind='detail',active='skills',description=''):
        home=self.rel(route,'index.html');guide=self.rel(route,'guide/index.html');css=self.rel(route,self.css);js=self.rel(route,self.js);icon=self.rel(route,self.icon)
        logo='<svg viewBox="0 0 36 36" aria-hidden="true"><path d="M8 8h20v20H8z" fill="none" stroke="#245b86" stroke-width="2"/><path d="M8 18h20M18 8v20" stroke="#245b86" stroke-width="2"/><circle cx="8" cy="8" r="4" fill="#245b86"/><circle cx="28" cy="28" r="4" fill="#245b86"/></svg>'
        nav=f'<a href="{home}#new-skills"'+(' aria-current="page"' if active=='skills' else '')+'>Bộ skill</a><a href="'+guide+'"'+(' aria-current="page"' if active=='guide' else '')+'>Hướng dẫn</a><a class="nav-github" href="'+GITHUB+'">GitHub ↗</a>'
        return f'''<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{esc(description)}"><meta name="color-scheme" content="light"><title>{esc(title)} · Draw.io Skills</title><link rel="icon" type="image/svg+xml" href="{icon}"><link rel="stylesheet" href="{css}"><script src="{js}" defer></script></head><body data-page="{kind}"><a class="skip-link" href="#main">Đến nội dung</a><header class="site-header"><div class="container header-inner"><a class="brand" href="{home}">{logo}<span>Draw.io Skills<small>THƯ VIỆN SƠ ĐỒ</small></span></a><button class="menu-toggle" type="button" data-menu aria-expanded="false" aria-controls="site-navigation">Menu</button><nav id="site-navigation" class="top-nav" data-navigation aria-label="Điều hướng chính">{nav}</nav></div></header><main id="main" class="container">{body}</main><footer class="site-footer"><div class="container footer-inner"><p>Draw.io Skills · Apache-2.0 · <a href="{GITHUB}">Tunhoclaptrinh</a></p><p>Nguồn mở · Ví dụ minh họa · Không phải chứng nhận UML/BPMN</p></div></footer><dialog id="lightbox" class="lightbox" aria-labelledby="lightbox-title"><div class="lightbox-header"><h2 id="lightbox-title">Xem sơ đồ</h2><div class="lightbox-controls"><button class="icon-button" data-zoom-out aria-label="Thu nhỏ">−</button><button class="icon-button" data-zoom-reset aria-label="Kích thước ban đầu"><span data-zoom-level>100%</span></button><button class="icon-button" data-zoom-in aria-label="Phóng to">+</button><button class="icon-button" data-close aria-label="Đóng ảnh">×</button></div></div><div class="lightbox-canvas"><img id="lightbox-image" alt="Sơ đồ"></div><div class="lightbox-bottom"><span>Esc để đóng · Có thể cuộn khi phóng lớn</span><a data-original-image href="#" target="_blank" rel="noopener">Mở ảnh gốc ↗</a></div></dialog><p class="container live-status" data-copy-status role="status" aria-live="polite"></p></body></html>'''
    def write(self,route,title,body,**args):
        p=self.out/route;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(self.shell(route,title,body,**args))
    def home(self):
        route='index.html';cfg=next(x for x in self.catalog if x['name']=='cfg-drawio');loop=cfg['previews'][1]
        body='<section class="hero"><div><p class="eyebrow">TÀI LIỆU & BỘ MẪU</p><h1>Thư viện sơ đồ<br>và công cụ draw.io.</h1><p class="lead">Sáu bộ độc lập để dựng, rà soát và xuất sơ đồ từ yêu cầu hoặc mã nguồn. Mỗi bộ đi kèm hướng dẫn, ví dụ chỉnh sửa được và công cụ kiểm tra.</p><div class="actions"><a class="button primary" href="#new-skills">Khám phá bộ skill</a><a class="button" href="guide/">Bắt đầu sử dụng</a></div><p class="hero-meta">6 bộ độc lập · 14 trang ví dụ · Python 3.10+</p></div><figure class="hero-preview"><div class="preview-heading"><span>CFG · Vòng lặp có điều kiện</span><span>Draw.io chỉnh sửa được</span></div>'+self.image(route,loop,'CFG vòng lặp: các cạnh quay lại được tách rõ',eager=True)+'<figcaption><a href="skills/cfg-drawio/#example-2">Xem sơ đồ, ánh xạ mã và nguồn tải về →</a></figcaption></figure></section>'
        body+='<section id="new-skills" class="section"><div class="section-header"><div><p class="eyebrow">CATALOG</p><h2>Chọn đúng loại sơ đồ</h2><p>Cài một bộ là đủ; không có phụ thuộc giữa các skill.</p></div><div class="search-field"><label for="skill-search">Tìm theo tên hoặc mục đích</label><input id="skill-search" class="search-input" type="search" data-search placeholder="Ví dụ: CFG, trạng thái, backend…" autocomplete="off"><button class="search-reset" type="button" data-reset aria-label="Xóa tìm kiếm" hidden>×</button></div></div><div class="catalog">'
        for item in self.catalog:
            name=item['name'];path=f'skills/{name}/';release=GITHUB+'/releases/tag/'+name+'-v'+item['version'];search=' '.join(item[k] for k in ['name','label','category','summary','audience'])
            thumb=item['previews'][-1] if name in ['usecase-drawio','architecture-drawio','sequence-drawio'] else item['previews'][0]
            if name=='cfg-drawio':thumb=item['previews'][1]
            body+=f'<article class="skill-card" data-card data-search="{esc(search)}">'+self.image(route,thumb,item['label']+' · ví dụ minh họa','card-preview')+f'<div class="card-body"><div class="card-top"><a class="card-label" href="{path}">{esc(item["label"])}</a><span class="version">{item["version"]}</span></div><p>{esc(item["summary"])}</p><div class="card-code">{name}</div><div class="card-footer"><a href="{path}">Xem tài liệu →</a><a href="{release}">Tải ZIP ↗</a></div></div></article>'
        body+='</div><div class="empty-state" data-empty hidden><h3>Chưa tìm thấy bộ phù hợp</h3><p>Thử tên sơ đồ hoặc mục đích như “quy trình”, “mã nguồn”, “tương tác”.</p></div><p class="search-status" data-search-status role="status" aria-live="polite">Hiển thị 6 bộ độc lập</p></section><section class="principles" aria-label="Cách sử dụng bộ mẫu"><div><h3>Nguồn chỉnh sửa được</h3><p>Ví dụ dùng shape native, có draw.io, PNG và SVG; đi cùng giả định và ánh xạ.</p></div><div><h3>Mỗi bộ tự đầy đủ</h3><p>README, renderer, checker, test và công cụ đóng gói nằm trong cùng một thư mục.</p></div><div><h3>Kiểm tra có phạm vi rõ</h3><p>Đối chiếu nguồn và đọc lại ảnh sau render; một báo cáo đạt không thay thế review nghiệp vụ.</p></div></section>'
        self.write(route,'Thư viện sơ đồ',body,kind='home',description='Sáu bộ skill draw.io độc lập: BPMN, use case, trạng thái, CFG, kiến trúc và sequence. Hướng dẫn, ví dụ và nguồn tải về.')
    def detail(self,item):
        name=item['name'];route=f'skills/{name}/index.html';skill=ROOT/'skills'/name;release=GITHUB+'/releases/tag/'+name+'-v'+item['version'];base=GITHUB+'/blob/main/skills/'+name
        source=skill/'assets'/('example-equipment-reservation.drawio' if name=='bpmn-drawio' else 'examples.drawio');download=self.rel(route,self.asset(source,'sources'))
        sections=[('install','Cài đặt'),('examples','Ví dụ & nguồn'),('modeling','Cách lập mô hình'),('walkthrough','Giải thích ví dụ'),('checks','Kiểm và bàn giao'),('resources','Tài nguyên')]
        nav='<aside class="side-nav" aria-label="Mục lục trang"><strong>Trong tài liệu</strong>'+''.join(f'<a href="#{a}">{b}</a>' for a,b in sections)+'</aside>'
        body=f'<div class="breadcrumb"><a href="../../">Bộ skill</a> / {esc(item["label"])}</div><section class="page-hero"><p class="eyebrow">{esc(item["category"])}</p><div class="title-line"><h1>{esc(item["label"])}</h1><span class="version">{item["version"]}</span></div><p>{esc(item["summary"])}</p><div class="actions"><a class="button primary" href="{release}">Tải ZIP & SHA256 ↗</a><a class="button" href="{download}" download>Tải nguồn draw.io</a></div></section><div class="page-layout">{nav}<div class="content-panel">'
        install=f'''<p>Mỗi gói <code>{name}</code> chứa đầy đủ công cụ và ví dụ của chính bộ đó. Tải ZIP cùng SHA256, kiểm hash và giải nén giữ nguyên tên thư mục.</p><p>Với Codex, đặt vào <code>~/.codex/skills/</code>; với Claude Code, dùng <code>~/.claude/skills/</code>. Xem <a href="../../guide/">hướng dẫn cài đặt</a> nếu dùng lần đầu.</p>'''
        install+=self.code(f'python3 scripts/doctor.py --drawio-root PATH_TO_DRAWIO --output-dir output')
        install+='<div class="notice">Cần Python 3.10+, Chrome/Chromium và một checkout draw.io bên ngoài. Không cần cài skill khác. Thay PATH_TO_DRAWIO bằng đường dẫn thật.</div>'
        body+=self.section('install','Cài đặt và kiểm môi trường',install)
        figures='<p>Phóng lớn ảnh để đọc; tải draw.io để chỉnh sửa. Mỗi file nguồn có các trang ví dụ tương ứng.</p>'
        for i,png in enumerate(item['previews']):
            title=item['examples'][i];svg=self.rel(route,self.asset(png.with_suffix('.svg')));src=download
            if name=='bpmn-drawio' and '/color/' in png.as_posix():src=self.rel(route,self.asset(skill/'assets/example-equipment-reservation-color.drawio','sources'))
            figures+=f'<figure class="example" id="example-{i+1}">'+self.image(route,png,title)+f'<figcaption><strong>{i+1:02d} · {esc(title)}</strong><div class="figure-meta"><a href="{src}" download>Nguồn draw.io</a><a href="{svg}" target="_blank" rel="noopener">Mở SVG ↗</a><span>Ví dụ minh họa</span></div></figcaption></figure>'
        body+=self.section('examples','Ví dụ và nguồn chỉnh sửa',figures)
        model=skill/'references'/('bpmn-rules.md' if name=='bpmn-drawio' else 'modeling.md')
        body+=self.section('modeling','Cách lập mô hình và ký pháp',self.markdown(model))
        walkthrough=skill/'references'/('reservation-example.md' if name=='bpmn-drawio' else 'examples.md')
        body+=self.section('walkthrough','Giả định và giải thích ví dụ',self.markdown(walkthrough))
        if name=='bpmn-drawio':command='python3 scripts/render_drawio.py assets/example-equipment-reservation.drawio --drawio-root PATH_TO_DRAWIO --output-dir output/preview --text-mode plain\npython3 scripts/audit_drawio.py assets/example-equipment-reservation.drawio --render-dir output/preview --report output/checks.json'
        elif name=='sequence-drawio':command='python3 scripts/render_drawio.py assets/examples.drawio --drawio-root PATH_TO_DRAWIO --output-dir output/preview --text-mode preserve\npython3 scripts/check_overlap.py assets/examples.drawio output/preview'
        else:command='python3 scripts/render_drawio.py assets/examples.drawio --drawio-root PATH_TO_DRAWIO --output-dir output/preview --text-mode plain\npython3 scripts/inspect_drawio.py assets/examples.drawio'+(' --numbered-cfg' if name=='cfg-drawio' else '')+' --report output/checks.json'
        checks='<p>Xuất ảnh trước khi kiểm hình học. Sau khi sửa nguồn, render lại để báo cáo khớp đúng phiên bản.</p>'+self.code(command)+self.code('python3 -B -m unittest discover -s tests\npython3 scripts/package_skill.py --output-dir output/package')+'<p>Đọc lại nhãn, marker, đầu mũi tên và các chỗ đường có thể bị hiểu nhầm là nối. Helper chỉ kiểm phạm vi được mô tả; không chứng nhận toàn bộ ký pháp, coverage chương trình hoặc nghiệp vụ.</p>'
        body+=self.section('checks','Kiểm tra và bàn giao',checks)
        resources=f'<div class="resource-links"><a class="button small" href="{base}/README.md">README trên GitHub ↗</a><a class="button small" href="{base}/SKILL.md">Hướng dẫn cho agent ↗</a><a class="button small" href="{release}">Release & checksum ↗</a></div>'
        if name=='bpmn-drawio':resources+='<p style="margin-top:18px"><a href="../../bpmn/handbook/">Mở sổ tay BPMN: quy tắc, palette và lỗi bố cục →</a></p>'
        body+=self.section('resources','Tài nguyên của bộ',resources)+'</div></div>'
        self.write(route,item['label'],body,description=item['summary'])
    @staticmethod
    def section(key,title,content):return f'<section class="doc-section prose" id="{key}"><h2>{esc(title)}</h2>{content}</section>'
    def guide(self):
        route='guide/index.html';sections=[('choose','Chọn bộ'),('install','Cài đặt'),('render','Xuất ảnh'),('verify','Kiểm tra'),('migration','Đổi tên cũ')]
        nav='<aside class="side-nav" aria-label="Mục lục"><strong>Bắt đầu</strong>'+''.join(f'<a href="#{a}">{b}</a>' for a,b in sections)+'</aside>'
        body='<div class="breadcrumb"><a href="../">Bộ skill</a> / Hướng dẫn</div><section class="page-hero"><p class="eyebrow">BẮT ĐẦU SỬ DỤNG</p><h1>Từ gói tải đến sơ đồ đầu tiên</h1><p>Cài đúng bộ, xác nhận môi trường và kiểm lại bản xuất. Không cần dựng một hệ thống backend để dùng các công cụ sơ đồ.</p></section><div class="page-layout">'+nav+'<div class="content-panel">'
        choose='<div class="table-wrap"><table><thead><tr><th>Nhu cầu</th><th>Bộ phù hợp</th></tr></thead><tbody>'+''.join(f'<tr><td>{esc(i["category"])}</td><td><a href="../skills/{i["name"]}/">{i["name"]}</a></td></tr>' for i in self.catalog)+'</tbody></table></div>'
        body+=self.section('choose','1. Chọn mô hình cần dùng',choose)
        body+=self.section('install','2. Cài một bộ độc lập','<ol><li>Mở release của bộ đã chọn, tải ZIP và file SHA256 đi kèm.</li><li>Đối chiếu checksum rồi giải nén; giữ nguyên thư mục tên skill.</li><li>Đặt vào thư mục skill của agent. Không chép cả repo hoặc dự án môn học vào đó.</li></ol>'+self.code('sha256sum -c cfg-drawio-0.1.1.zip.sha256\nunzip cfg-drawio-0.1.1.zip')+'<p>Codex: <code>~/.codex/skills/</code>. Claude Code: <code>~/.claude/skills/</code>. Cập nhật tên skill trong prompt nếu trước đây dùng hai tên bao trùm.</p>')
        body+=self.section('render','3. Chuẩn bị hạ tầng xuất ảnh','<p>Công cụ lõi dùng Python 3.10+ và thư viện chuẩn. Render cần Chrome/Chromium cùng checkout draw.io do bạn cung cấp. Viewer đã kiểm ở commit <code>17b367b91dbab91804f852645788d7ffb46dcb79</code>.</p>'+self.code('python3 scripts/doctor.py --drawio-root PATH_TO_DRAWIO --output-dir output\npython3 scripts/render_drawio.py assets/examples.drawio --drawio-root PATH_TO_DRAWIO --output-dir output/preview --text-mode plain')+'<p>Lệnh trên là ví dụ chung. BPMN dùng file <code>example-equipment-reservation.drawio</code>; sequence dùng chế độ <code>preserve</code> trước overlap check. Mỗi trang skill có lệnh chính xác cho bộ đó.</p>')
        body+=self.section('verify','4. Kiểm và bàn giao','<p>Đối chiếu mô hình với nguồn, chạy helper và mở từng ảnh. Kết quả kiểm cấu trúc không tự xác nhận đúng nghiệp vụ. Gói bàn giao nên có draw.io, PNG/SVG, phạm vi, giả định và kiểm tra đã thực sự chạy.</p>'+self.code('python3 -B -m unittest discover -s tests\npython3 scripts/package_skill.py --output-dir output/package')+'<p>Công cụ đóng gói thử ZIP trong thư mục chỉ chứa đúng một skill. Thêm <code>--drawio-root PATH_TO_DRAWIO</code> để kiểm render từ bản giải nén.</p>')
        migration='<p><code>drawio-diagrams</code> được tách thành usecase/state/CFG/architecture. <code>uml-drawio</code> chuyển thành sequence-drawio. BPMN giữ tên cũ.</p><p>Sao lưu chỉnh sửa cục bộ trước khi thay. Sau khi cài và thử bộ mới, gỡ hai thư mục bao trùm cũ để tránh agent chọn nhầm.</p><p><a href="'+GITHUB+'/blob/main/docs/migration.md">Đọc bảng migration đầy đủ ↗</a></p>'
        body+=self.section('migration','5. Chuyển từ hai tên cũ',migration)+'</div></div>'
        self.write(route,'Hướng dẫn sử dụng',body,active='guide',description='Cài từng skill độc lập, chuẩn bị renderer, chạy ví dụ và kiểm bản bàn giao.')
    def handbook(self):
        route='bpmn/handbook/index.html';fragment=(ROOT/'docs/site/bpmn-handbook.html').read_text()
        def replace(m):return self.rel(route,self.asset(ROOT/'docs'/m.group(0)))
        fragment=re.sub(r'images/[A-Za-z0-9_./-]+\.png',replace,fragment)
        fragment=re.sub(r'(<table\b.*?</table>)',r'<div class="table-wrap">\1</div>',fragment,flags=re.S)
        ids=re.findall(r'<section id="([^"]+)"',fragment)
        labels=['Phạm vi BPMN','Cài đặt & prompt','CLI','Quy tắc OMG','Lỗi bố cục','Màu sắc','Ví dụ nâng cao','Xử lý sự cố']
        nav='<aside class="side-nav" aria-label="Mục lục BPMN"><strong>Sổ tay BPMN</strong>'+''.join(f'<a href="#{key}">{esc(label)}</a>' for key,label in zip(ids,labels))+'</aside>'
        body='<div class="breadcrumb"><a href="../../">Bộ skill</a> / <a href="../../skills/bpmn-drawio/">BPMN</a> / Sổ tay</div><section class="page-hero"><p class="eyebrow">THAM KHẢO CHUYÊN SÂU</p><h1>Sổ tay BPMN</h1><p>Quy tắc, diagnostic và bộ ví dụ mở rộng. Các hình cố ý sai được giữ để giải thích lỗi bố cục.</p></section><div class="page-layout">'+nav+'<div class="content-panel legacy-handbook">'+fragment+'</div></div>'
        self.write(route,'Sổ tay BPMN',body,description='Tài liệu BPMN chuyên sâu: ký pháp, palette, lỗi bố cục và ví dụ.')
    def build(self):
        self.home();self.guide()
        for item in self.catalog:self.detail(item)
        self.handbook()
        (self.out/'.nojekyll').write_text('')
        manifest={'pages':sorted(p.relative_to(self.out).as_posix() for p in self.out.rglob('*.html')),'files':sum(p.is_file() for p in self.out.rglob('*')),'bytes':sum(p.stat().st_size for p in self.out.rglob('*') if p.is_file()),'skills':[{'name':i['name'],'version':i['version'],'examples':len(i['previews'])} for i in self.catalog]}
        (self.out/'build-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n');return manifest

def esc(value):return html.escape(str(value),quote=True)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output-dir',type=Path,default=ROOT/'_site');a=p.parse_args();out=a.output_dir.resolve()
    # Cleanup is restricted to a generated site directory, never arbitrary repo/source paths.
    if out==ROOT or (ROOT in out.parents and out!=ROOT/'_site'):raise SystemExit('Refusing to overwrite source directory')
    if out.exists() and any(out.iterdir()):
        if not (out/'build-manifest.json').is_file():raise SystemExit('Output is non-empty and not a generated site')
        shutil.rmtree(out)
    out.mkdir(parents=True,exist_ok=True);print(json.dumps(Site(out).build(),ensure_ascii=False,indent=2))
if __name__=='__main__':main()

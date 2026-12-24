from pathlib import Path
import importlib.util,json,re,sys,zipfile

WORK=Path(__file__).resolve().parent
OUT=WORK.parent/'outputs'
files=[]
for episode in [0,1]:
    source=WORK/f'ep{episode:02d}';sys.path.insert(0,str(source))
    spec=importlib.util.spec_from_file_location(f'episode_{episode}',source/'lesson.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    folder=f'research-101-ep{episode:02d}';root=OUT/folder
    narration='第0期口播稿.md' if episode==0 else '第一期口播稿.md'
    md=(root/narration).read_text(encoding='utf-8')
    for s in m.DATA['slides']:
        if s['cls']=='sources-slide':continue
        for paragraph in re.split(r'\n\s*\n',s['script'].strip()):assert ' '.join(paragraph.strip().splitlines()) in md
    page=(root/'index.html').read_text(encoding='utf-8')
    data=json.loads(re.search(r'<script id="lesson-data" type="application/json">(.*?)</script>',page,re.S).group(1))
    assert data==json.loads((root/'lesson.json').read_text(encoding='utf-8'))
    assert not any('script' in s for s in data['slides'])
    assert not re.search(r'[\u4e00-\u9fff]',json.dumps(data,ensure_ascii=False))
    for name in ['index.html',narration,'lesson.json','使用说明.txt']:files.append((root/name,f'ResearchEssentials/{folder}/{name}'))
    if (root/'assets').exists():
        for asset in sorted((root/'assets').iterdir()):
            if asset.is_file():files.append((asset,f'ResearchEssentials/{folder}/assets/{asset.name}'))
for target in [OUT/'科研入门系列预览包.zip',OUT/'research-101-ep01'/'第一期预览包.zip']:
    with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as z:
        for source,name in files:z.write(source,name)
    with zipfile.ZipFile(target) as z:
        assert z.testzip() is None and len(z.infolist())==len(files)
        for source,name in files:assert z.read(name)==source.read_bytes()
print('Verified separate Markdown narration, public slide data, and synchronized archives for Episodes 0 and 1.')

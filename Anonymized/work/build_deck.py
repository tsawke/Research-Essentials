from pathlib import Path
import base64,html,importlib.util,json,re,subprocess,sys
from course_common import presenter_header,public_data,write_narration

WORK=Path(__file__).resolve().parent

def build(episode):
    source=WORK/f'ep{episode:02d}'
    sys.path.insert(0,str(source))
    spec=importlib.util.spec_from_file_location(f'episode_{episode}',source/'lesson.py')
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    data,out=module.DATA,module.OUT
    public=public_data(data)
    shared=WORK/'ep01'
    template=(shared/'template.html').read_text(encoding='utf-8').replace('Episode 1',f'Episode {episode}')
    template=re.sub(r'<title>.*?</title>','<title>'+html.escape(public['title'])+' | Research Essentials</title>',template)
    if episode==0:
        template=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Research Essentials: a short introduction to academic life, research papers, and practical tools. Topics evolve with practical needs and audience feedback.">',template)
    sections=[]
    for i,s in enumerate(public['slides']):
        title='' if s['cls']=='cover' else '<h2>'+html.escape(s['title'])+'</h2>'
        sections.append(f'<section class="slide {s["cls"]}{" active" if i==0 else ""}" id="slide-{i+1}" aria-label="Slide {i+1}: {html.escape(s["title"],quote=True)}">{presenter_header()}{title}<div class="slide-body">{s["html"]}</div><div class="slide-footer"><span class="foot-brand">Research Essentials / Episode {episode}</span><span>{html.escape(s["chapter"])}</span><span class="foot-page">{i+1:02d} / {len(public["slides"])}</span></div></section>')
    content=template.replace('__SLIDES__','\n'.join(sections)).replace('__DATA__',json.dumps(public,ensure_ascii=False).replace('</','<\\/')).replace('__PLAYER__',(WORK/'presentation.js').read_text(encoding='utf-8'))
    (out/'index.html').write_text(content,encoding='utf-8')
    narration=write_narration(data,out)
    print(json.dumps(dict(episode=episode,slides=len(public['slides']),narration=narration,characters=sum(len(''.join(s['script'].split())) for s in data['slides'] if s['cls']!='sources-slide')),ensure_ascii=True))

if __name__=='__main__':build(int(sys.argv[1]))

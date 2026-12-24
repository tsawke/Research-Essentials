"""Shared public slide metadata and separate Chinese narration files."""
import html
import json
import re

PRESENTER={'institution':'Research Essentials','name':'Anonymous'}

def presenter_header():
    return '<div class="presenter-header" aria-label="Presenter information"><span>'+html.escape(PRESENTER['institution'])+'</span><strong>'+html.escape(PRESENTER['name'])+'</strong></div>'

def public_data(data):
    return {'title':data['title'],'series':data['series'],'episode':data['episode'],'language':'en','mainCount':data['mainCount'],'presenter':PRESENTER,'slides':[{k:s[k] for k in ('title','chapter','html','steps','cls')} for s in data['slides']],'sources':[{k:s[k] for k in ('id','title','url','note')} for s in data.get('sources',[])]}

def write_narration(data,out):
    episode=data['episode'];filename='第0期口播稿.md' if episode==0 else '第一期口播稿.md';main=[(i,s) for i,s in enumerate(data['slides'],1) if s['cls']!='sources-slide']
    chars=sum(len(''.join(s['script'].split())) for _,s in main)
    paragraphs=[f'# 第 {episode} 期｜{data["titleZh"]}','讲解：匿名。',f'对应 {len(data["slides"])} 页英文演示，中文口播约 {chars} 字符。口播按页码排列，展示步骤跟随讲解推进。']
    for i,s in main:
        paragraphs.append(f'## 第 {i:02d} 页｜{s.get("titleZh",s["title"])}')
        paragraphs.extend(' '.join(p.strip().splitlines()) for p in re.split(r'\n\s*\n',s['script'].strip()))
    if data.get('sources'):
        paragraphs.extend(['## 备课来源','以下资料供核对概念和适用范围，录制时无需逐条念出。'])
        for source in data['sources']:paragraphs.append(f'[{source.get("titleZh",source["title"])}]({source["url"]})。{source.get("noteZh",source["note"])}')
    (out/filename).write_text('\n\n'.join(paragraphs)+'\n',encoding='utf-8')
    legacy='第0期口播稿.txt' if episode==0 else '第一期口播稿.txt'
    (out/legacy).write_text('\n\n'.join(re.sub(r'^#{1,2} ','',p) for p in paragraphs)+'\n',encoding='utf-8-sig')
    (out/'lesson.json').write_text(json.dumps(public_data(data),ensure_ascii=False,indent=2),encoding='utf-8')
    (out/'使用说明.txt').write_text(f'''科研入门必修课｜第 {episode} 期

双击 index.html，可离线演示。幻灯片和操作界面全部为英文。

中文口播稿单独保存在 {filename}；网页不包含讲稿面板或口播正文。

方向键、空格：逐步显示或翻页。G：目录。F：全屏。R：录制视图。Esc：关闭面板或退出录制视图。手机可使用底部按钮。

页首显示课程名称和匿名标记。

第 0 期和第 1 期可以互相跳转。请保留系列包里两个课程文件夹的相邻结构。
''',encoding='utf-8-sig')
    return filename

"""Verified academic-role additions to the concise Episode 1 sequence."""

from html import escape


ROLE_SOURCES = [
    dict(id='rap-sustech', title='SUSTech / Research Assistant Professors', url='https://phy.sustech.edu.cn/contact/recru/cid/278.html?lang=zh-cn', note='RAP, research duties and research professorial titles.', titleZh='南方科技大学物理系｜研究助理教授招聘', noteZh='明确使用 Research Assistant Professor（RAP），并列出研究副教授、研究教授等研究系列岗位。用于核对岗位名称与职责，不将该招聘的年限和待遇推广为统一标准。'),
    dict(id='ra-tasks', title='UChicago / Research Assistants', url='https://stonecenter.uchicago.edu/get-involved/work-with-us/', note='Undergraduate and graduate research assistant work.', titleZh='芝加哥大学 Stone Center｜研究助理岗位', noteZh='本科生和研究生可担任研究助理；示例职责包含数据处理、分析、可视化、统计模拟和代码工作。'),
    dict(id='ra-sustech', title='SUSTech / Research Assistant Recruitment', url='https://bio.sustech.edu.cn/contact/recru/cid/39.html?lang=zh-cn&page=20', note='Research assistant recruitment for degree holders.', titleZh='南方科技大学生命科学学院｜研究助理岗位', noteZh='面向已取得本科及以上学位人员的研究助理招聘，用于说明研究助理也可为毕业后的工作岗位。'),
    dict(id='ta-work', title='UChicago / Teaching Assistants', url='https://teaching.uchicago.edu/node/52', note='Teaching support and course responsibilities.', titleZh='芝加哥大学教学中心｜Teaching Assistant 的职责', noteZh='教学助理的课程支持职责；与中国高校教师职称中的助教分开解释。'),
    dict(id='china-teacher-titles', title='China / Teacher Title Levels', url='https://www.bjfsh.gov.cn/zsk/zcwd/202301/t20230118_40057150.shtml', note='Assistant lecturer, lecturer, associate professor and professor.', titleZh='北京市人社局政策问答｜高校教师职称层级和名称', noteZh='初级、中级、副高级、正高级依次对应助教、讲师、副教授、教授。正教授通常用于强调 Professor 或 Full Professor；正式教师职称名称为教授。'),
    dict(id='china-research-titles', title='China / Research Title Levels', url='https://www.mohrss.gov.cn/zyjsrygls/ZYJSRYGLSzhengcewenjian/201905/t20190510_317508.html', note='Research intern, assistant researcher, associate researcher and researcher.', titleZh='人社部、科技部｜自然科学研究人员职称制度改革指导意见', noteZh='研究实习员、助理研究员、副研究员、研究员依次为初级、中级、副高级、正高级。演示表中的英文用于描述对应中文名称，不把 RA 或 RAP 直接映射到这一职称系列。'),
    dict(id='faculty-titles', title='Stanford / Faculty and Staff Titles', url='https://facultyhandbook.stanford.edu/index/chapter-1-university', note='Professorial ranks, research staff and appointment types.', titleZh='斯坦福大学教师手册｜Faculty and Staff Titles', noteZh='Assistant Professor、Associate Professor、Professor，以及研究、教学序列、Research Scientist、Professor of the Practice 和访问、兼任等名称。手册也分别说明学术职级和院系行政职务。'),
    dict(id='chair-ustc', title='USTC / Chair Professor Appointments', url='https://hr.ustc.edu.cn/cn/personnel/uploadfile/P0327/638555962827765180.pdf', note='A university chair-professor appointment scheme.', titleZh='中国科学技术大学｜讲席教授岗位聘用实施办法（2024）', noteZh='讲席教授为学校设置的高级学术岗位及学术荣誉体系安排，用于解释讲席称号。与院系主任的行政职责分开。'),
    dict(id='endowed-stanford', title='Stanford / Endowed Chairs', url='https://ed.stanford.edu/news/stanford-receives-two-new-endowed-chairs-education', note='Named professorships supported by endowments.', titleZh='斯坦福大学教育学院｜捐赠冠名讲席', noteZh='介绍由捐赠设立并冠名的教授讲席，说明英文个人主页中长串冠名教授头衔的由来。'),
    dict(id='distinguished-colorado', title='Colorado / Distinguished Professorships', url='https://www.cu.edu/sites/default/files/1017.pdf', note='Recognition for outstanding academic contributions.', titleZh='科罗拉多大学｜Distinguished Professor 政策', noteZh='以学校对杰出学术贡献的表彰为例解释 Distinguished Professor。中文特聘教授也可能属于具体人才计划或聘任安排，不能把不同制度的用词视为同一资格。'),
    dict(id='appointment-labels', title='Washington / Faculty Appointments', url='https://ap.washington.edu/ahr/policies/uw-faculty-policy-primer/', note='Visiting, adjunct and teaching appointments.', titleZh='华盛顿大学｜教师聘任说明', noteZh='访问、兼任和教学序列的解释。该校 adjunct 还可用于本校跨单位的附加任职，因此口播不把所有 adjunct 都简单限定为外校兼职。'),
    dict(id='emeritus-uw', title='Washington / Emeritus Status', url='https://ap.washington.edu/ahr/academic-titles-ranks/emeritus-retiree-appointments/', note='Recognition conferred in connection with retirement.', titleZh='华盛顿大学｜Emeritus 与退休后任职', noteZh='Emeritus 是退休相关的荣誉身份，用于说明荣休教授；与更宽泛的名誉教授称号分开。'),
    dict(id='lecturer-oxford', title='Oxford / Academic Staff Titles', url='https://www.ox.ac.uk/about/how-we-are-run/governance-finance/legislation/statutes', note='An example of lecturer and associate-professor nomenclature.', titleZh='牛津大学章程｜学术人员职称', noteZh='部分原 university lecturer 岗位使用 associate professor 名称，说明英国 lecturer 的制度位置应结合学校理解，不能直接套入中国讲师的职称层级。'),
    dict(id='honorary-ucl', title='UCL / Honorary Appointments', url='https://www.ucl.ac.uk/human-resources/employees/working-ucl/honorary-staff-appointments-procedure', note='Honorary titles and academic collaboration.', titleZh='伦敦大学学院｜名誉任职程序', noteZh='Honorary Professor 等名誉任职可以用于与其他机构学者或专业人士建立合作关系；与 Emeritus 退休荣誉身份分别解释。'),
    dict(id='independent-pi-moe', title='China MOE / Independent PIs', url='https://www.moe.gov.cn/jyb_xwfb/moe_2082/zl_2020n/2020_zl66/202012/t20201218_506355.html', note='Autonomy in research, teams, funding and student training.', titleZh='教育部｜西安交通大学独立 PI 制实践', noteZh='独立 PI 制给予科研方向、平台建设、经费使用、团队组建和学生培养等方面的自主权，并结合科研责任进行评价。'),
    dict(id='independent-pi-sustech', title='SUSTech / An Independent PI', url='https://eicn.sustech.edu.cn/faculty/detail/id/80.html?lang=zh-cn', note='An assistant professor identified as an independent PI.', titleZh='南方科技大学｜独立 PI 师资实例', noteZh='官方简介同时标注助理教授、博士生导师和独立 PI，支持青年教师可独立带组的解释；课件使用通用情境，不引用个人科研指标。'),
]


def glossary(rows):
    return '<table class="roles-table"><thead><tr><th>Title</th><th>What it tells you</th></tr></thead><tbody>' + ''.join(
        '<tr' + (f' data-step="{i}"' if i else '') + f'><td><strong>{term}</strong></td><td>{meaning}</td></tr>'
        for i, (term, meaning) in enumerate(rows)
    ) + '</tbody></table>'


def slide(title, title_zh, body, script, refs, steps=0, chapter='Academic Roles', cls=''):
    return dict(title=title, titleZh=title_zh, html=body, script=script.strip(), refs=refs, steps=steps, chapter=chapter, cls=cls)


def extend(slides, sources):
    assert len(slides) == 12
    sources.extend(ROLE_SOURCES)

    pi_roles = slides[6].copy()
    pi_roles['html'] = slides[6]['html'].replace('class="role-compare"', 'class="role-compare pi-roles"').replace('A project or group role', 'Responsibility for a project') + '''
<section class="independent-pi" data-step="3"><h3>Independent PI System</h3><p>Lead a research group with autonomy over its direction, team and resources.</p><p class="pi-example">An assistant professor can lead an independent research group.</p></section>
'''
    pi_roles['refs'] = list(dict.fromkeys([*pi_roles['refs'], 'independent-pi-moe', 'independent-pi-sustech']))
    pi_roles['script'] = '''这里重点分清三个称呼。导师描述对学生的培养和指导关系；PI 的完整英文是 Principal Investigator，通常译作项目负责人或课题负责人，强调对科研项目承担的责任；教授则是教师职称或岗位。

进一步说，独立 PI 制，是以独立课题组为基本单位的科研组织方式。独立 PI 能自主确定研究方向、组建团队、申请和安排经费，并承担学生培养与科研管理责任。

例如，一位助理教授也可以作为独立 PI 建立自己的课题组，与资深教授合作。助理教授描述职级，独立 PI 描述带组方式；tenure-track 则描述聘任和考核路径。

所以，“某个项目的 PI”强调谁负责这个项目，“独立 PI”进一步强调独立带组与科研决策权。独立课题组也可以共享设备、联合申请项目或共同指导学生。

同一个人可以同时是教授、项目 PI 和学生的导师；实际合作最多的人，也可能与正式学位导师不同。因此，了解课题组时，要把项目负责人、正式导师和日常指导安排分别看清楚。'''

    research_roles = slide('RA, RAP and Research Appointments', 'RA、RAP，以及常见科研岗位', glossary([
        ('RA — Research Assistant', 'Contribute to research through code, data, experiments and analysis'),
        ('TA — Teaching Assistant', 'Support courses, tutorials, laboratory sessions and feedback'),
        ('RAP — Research Assistant Professor', 'A research-focused academic appointment'),
        ('Research Scientist', 'A staff appointment focused on scientific research'),
    ]) + '<div class="research-title-line"><span>Research professorial titles</span><strong>Research Assistant Professor → Research Associate Professor → Research Professor</strong></div>', '''
课题组招聘里，还有几组容易混淆的称呼。RA 的完整英文是 Research Assistant，中文是研究助理或科研助理，常见工作包括写代码、整理数据、做实验和分析结果。学生和已经毕业的人，都可能担任这类岗位。

TA 的完整英文是 Teaching Assistant，中文是教学助理，主要协助课程、习题课、实验课和作业反馈。它说的是教学工作，与后面要讲的教师职称“助教”需要分开理解。

RAP 的完整英文是 Research Assistant Professor，中文是研究助理教授。它属于研究型学术岗位，通常面向已经取得博士学位、具备科研经验的人。以南科大的招聘为例，工作可以包括开展研究、申请项目、指导学生和参与团队管理。

研究系列里，还会看到 Research Associate Professor，研究副教授，以及 Research Professor，研究教授。Research Scientist 通常译作研究科学家，强调科研工作岗位。了解这些名称时，要把工作内容、岗位序列和聘任状态分别读清楚。
''', ['ra-tasks', 'ra-sustech', 'ta-work', 'rap-sustech', 'faculty-titles'], steps=3)

    ranks = slides[7].copy()
    ranks.update(title='Assistant, Associate and Full Professor', titleZh='助理教授、副教授和正教授', steps=2, refs=['faculty-titles', 'ranks'], html='''
<div class="rank-row"><div><strong>Assistant<br>Professor</strong></div><span aria-hidden="true">→</span><div><strong>Associate<br>Professor</strong></div><span aria-hidden="true">→</span><div><strong>Full<br>Professor</strong></div></div>
<div class="rank-focus" data-step="1"><div><strong>Research Professor</strong><span>Research focus</span></div><div><strong>Teaching Professor</strong><span>Teaching focus</span></div><div><strong>Professor of Practice</strong><span>Professional practice</span></div></div>
<div class="appointment-strip" data-step="2"><span>Appointment status</span><strong>Tenure-track</strong><strong>Tenured</strong><strong>Other appointments</strong></div>
'''.strip(), script='''
接着看教授职级。Assistant Professor 是助理教授，Associate Professor 是副教授，Professor 或 Full Professor 通常就是教授，也常被称为正教授。这里的 Assistant Professor 是一个完整的教师职级名称，不能按字面理解成“教授的助手”。

在个人主页里，Professor 这个词有时用于一般称呼，有时明确表示正教授职级，要结合完整职位来看。

岗位名称还可能说明工作方向。Research Professor 强调研究，Teaching Professor 强调教学，Professor of Practice 通常译作实践教授，强调专业实践。它们帮助我们理解这份工作的重点。

另一个维度是聘任状态。一位助理教授或副教授，可能处于 tenure-track 阶段，也可能采用其他聘任安排；一位副教授也可能已经获得长聘。职级和长聘状态，需要分别读。
'''.strip())

    chinese_titles = slide('Professional Title Levels in China', '讲师、教授，以及副高、正高', '''
<table class="title-level-table"><thead><tr><th>Title level</th><th>University teaching titles</th><th>Natural-science research titles</th></tr></thead><tbody>
<tr><td>Junior</td><td>Assistant Lecturer</td><td>Research Intern</td></tr>
<tr data-step="1"><td>Intermediate</td><td>Lecturer</td><td>Assistant Researcher</td></tr>
<tr data-step="2"><td>Associate senior</td><td>Associate Professor</td><td>Associate Researcher</td></tr>
<tr data-step="3"><td>Full senior</td><td>Professor</td><td>Researcher</td></tr>
</tbody></table>
''', '''
在国内，你还会听到初级、中级、副高和正高。它们说的是专业技术职称的层级。其中，高级又分为副高级和正高级，简称副高、正高。

在传统高校教师职称系列中，助教对应初级，讲师对应中级，副教授对应副高级，教授对应正高级。我们口头说的“正教授”，是在强调完整的教授职级；这套正式职称名称里通常写“教授”。

自然科学研究人员还有另一套名称：研究实习员、助理研究员、副研究员、研究员，依次对应初级、中级、副高和正高。所以，研究助理、助理研究员和研究助理教授，是三个需要区分的名称。

这里还要留意两个实际问题。新型高校的助理教授、副教授岗位，可能另外认定副高或正高等资格，单看岗位名称还读不全这些信息。英文 Lecturer 也要放回学校的制度里理解；英国高校的 Lecturer，和国内中级职称的讲师，不能直接画等号。
''', ['china-teacher-titles', 'china-research-titles', 'ranks', 'lecturer-oxford'], steps=3, chapter='Titles and Appointments')

    chairs = slide('Chairs, Distinctions and Leadership', '讲席教授、特聘教授与院系负责人', glossary([
        ('Chair Professor', 'A senior academic appointment or distinction'),
        ('Named / Endowed Professor', 'A named professorship, often supported by an endowment'),
        ('Distinguished / Specially Appointed Professor', 'Recognition or appointment under a specific university or talent scheme'),
        ('Department Chair / Dean', 'Leadership of a department or school'),
    ]), '''
讲席教授的英文常见写法是 Chair Professor，有的地方也译作讲座教授。它通常是学校设置的高级学术岗位或讲席称号，用于聘任和支持有较大学术影响力的学者。

英文主页上，有时会看到一长串人名后面跟着 Professor。这常常是冠名讲席，也就是 Named Professorship；如果由捐赠基金支持，也会称 Endowed Professorship。名称可能来自捐赠人或纪念对象。

Distinguished Professor 常译作杰出教授，有些机构也使用特聘教授等译法。中文“特聘教授”还可能属于具体的人才计划或特别聘任安排。阅读时，把它对应到学校或项目给出的完整名称，会更准确。

另外，Chair Professor 里的 Chair，与 Department Chair 的含义不同。Department Chair 或 Head 是系主任，Dean 是院长，属于行政和组织管理职责。同一个人可以既是教授，也担任系主任或院长。
''', ['chair-ustc', 'ranks', 'endowed-stanford', 'distinguished-colorado', 'faculty-titles'], steps=3, chapter='Titles and Appointments')

    other_titles = slide('Visiting, Adjunct, Emeritus and Honorary', '访问、兼职、荣休和名誉教授', glossary([
        ('Visiting Professor', 'A temporary academic appointment at a host institution'),
        ('Adjunct Professor', 'A part-time or additional academic affiliation'),
        ('Professor Emeritus / Emerita', 'Recognition associated with retirement'),
        ('Honorary Professor', 'An honorary academic title'),
    ]), '''
最后补上几类个人主页中常见的称呼。Visiting Professor 是访问教授，通常描述在接收学校的一段访问任职或合作经历。

Adjunct Professor 常译作兼职教授或兼任教授，强调某种兼任或附加任职关系。有的学校也用 adjunct 表示本校教师在另一个院系的附属任职，所以还要看这位老师的主要工作单位。

Professor Emeritus，女性形式也会写 Emerita，通常译作荣休教授，是与退休相关的荣誉身份。获得这一称号后，有的人仍会继续研究、合作或指导工作。

Honorary Professor 通常译作名誉教授或荣誉教授，可以表示学校授予的名誉称号，也可能用于建立学术合作关系。访问、兼职、荣休、名誉这些词，分别补充了合作关系、任职方式或荣誉身份的信息。读懂它们之后，老师主页上的一长串头衔就更容易拆开了。
''', ['appointment-labels', 'emeritus-uw', 'honorary-ucl', 'faculty-titles'], steps=3, chapter='Titles and Appointments')

    # These parts change only to introduce and recap the expanded role coverage.
    opening = slides[0].copy()
    opening['script'] = '''博士毕业后为什么还会做博士后？RA 和 RAP 有什么区别？助理教授、副教授、正教授，以及讲席教授，又分别在说什么？

这一期，我们用一张清楚的地图，把培养阶段、学位、科研岗位、教师职级和聘任方式分别放到对应的位置。看完之后，你再打开一位老师的主页，就能更容易理解这些称呼。'''
    group = slides[5].copy()
    group['script'] = group['script'].replace('也有博士后、其他科研人员、博士生、硕士生，以及参与研究的本科生。', '也有博士后、研究助理、研究助理教授、其他科研人员、博士生、硕士生，以及参与研究的本科生。')
    recap = slides[10].copy()
    recap['html'] = '<div class="summary-map"><div><span>Education and qualifications</span><strong>Students and degrees<br>Undergraduate to doctoral</strong></div><div><span>Research and responsibilities</span><strong>Postdocs / RA / RAP<br>Advisers and PIs</strong></div><div><span>Titles and appointments</span><strong>Ranks and title levels<br>Chairs / Tenure-track / Tenure</strong></div></div><p class="summary-action">Find a faculty profile and identify each kind of information.</p><div class="next-episode"><span>Next episode</span><strong>Papers, conferences, journals and rankings: how do they fit together?</strong></div>'
    recap['script'] = '''这期最重要的是，把不同维度的信息分开理解。培养阶段和学位，回答学了什么、取得什么资格；研究助理、博士后和研究系列岗位，回答在做什么工作；导师和 PI，强调指导关系与项目责任。

教授职级、副高正高、讲席与冠名头衔，以及 tenure-track、访问和荣休身份，又分别补充职位、职称层级和任职方式的信息。

你可以找一位感兴趣的老师，打开主页，试着把这些信息认出来，再了解他的研究方向和具体指导安排。下一期，我们进入论文、会议、期刊，以及分区和推荐目录，看看研究成果怎样交流、发表和评价。'''

    old_sources = slides[11].copy()
    old_sources['title'] = 'Sources: Training and Careers'
    selected = ['rap-sustech', 'ra-tasks', 'china-teacher-titles', 'china-research-titles', 'faculty-titles', 'chair-ustc', 'endowed-stanford', 'appointment-labels', 'emeritus-uw', 'independent-pi-moe']
    lookup = {s['id']: s for s in sources}
    body = '<div class="source-grid">' + ''.join(f'<a href="{escape(lookup[k]["url"], quote=True)}" target="_blank" rel="noopener noreferrer"><strong>{lookup[k]["title"]}</strong><span>{lookup[k]["note"]}</span></a>' for k in selected) + '</div>'
    new_sources = slide('Sources: Academic Roles', '学术岗位与职称备课来源', body, '本页供备课与查阅。', selected, chapter='Sources', cls='sources-slide')

    closing = slide('Thanks for Watching', '感谢观看', '<div class="closing-message"><p>Your questions and feedback are welcome.</p><p>Leave a comment and tell me what you\'d like to see next.</p></div>', '''感谢观看！如果你对这期内容有疑问，或者有想补充、希望讲得更清楚的地方，欢迎在评论区留言。

也可以告诉我，你还想了解哪些科研入门知识。后续内容会结合实际需要和大家的反馈继续调整和扩展。我们下期见！''', [], chapter='Thank You', cls='closing-slide')

    result = [opening, *slides[1:5], group, pi_roles, research_roles, ranks, chinese_titles, chairs, other_titles, slides[8], recap, old_sources, new_sources, closing]
    assert len(result) == 17
    assert all('class="qualification"' not in s['html'] for s in result)
    return result

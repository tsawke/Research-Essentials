"""The current concise teaching sequence; original evidence and references are retained."""

def compact(original):
    def keep(i,script=None,**changes):
        s=original[i].copy()
        if script is not None:s['script']=script.strip()
        s.update(changes)
        return s
    result=[]
    result.append(keep(0,'''
博士毕业后为什么还会做博士后？助理教授能不能负责科研项目？导师、PI 和教授，又是什么关系？

这一期，我们用一张清楚的地图，把培养阶段、学位、研究经历和教师岗位分别放到对应的位置。看完之后，你再打开一位老师的主页，就能更容易理解这些称呼。
'''))
    result.append(keep(2,'''
先区分学生身份、学历和学位。以中国高等教育常见情况为例，本科生是在接受本科教育；完成相应教育后，学历是本科，达到学位授予条件可以获得学士学位。

硕士生和博士生都属于研究生，完成相应培养、达到要求后，分别取得相应的研究生学历和硕士、博士学位。毕业和学位授予各有条件。

所以，博士生描述的是正在接受培养的身份，博士学位描述的是已经获得的资格。实际培养路径也有分支，例如符合条件的直接攻博和硕博贯通；每个阶段之后，也可以选择就业或继续学习。
'''))
    result.append(dict(title='Training Goals at a Glance',titleZh='本科、硕士与博士的培养重点',chapter='Education and Degrees',cls='',steps=2,refs=['degree','degree-types'],html='''
<table class="training-matrix"><thead><tr><th>Stage</th><th>Training focus</th><th>Example: program performance</th></tr></thead><tbody><tr><td>Undergraduate</td><td>Build foundations and apply established methods</td><td>Understand a bottleneck and implement an optimization</td></tr><tr data-step="1"><td>Master's</td><td>Develop depth in a field and evaluate possible approaches</td><td>Compare methods in a specific setting and explain the results</td></tr><tr data-step="2"><td>Doctoral</td><td>Frame research questions and establish original contributions</td><td>Identify a limitation, then propose and test a new approach</td></tr></tbody></table>
''',script='''
这几个阶段的区别，可以先从培养重点来理解。本科重在建立专业基础和学习方法，硕士通常围绕一个方向接受更深入的训练，博士则进一步强调独立研究和创新能力。

比如，让一个程序运行得更快。本科训练可能是理解瓶颈、用已有方法完成优化；硕士阶段可能深入一个场景，比较不同方法，解释改进为什么有效；博士研究则可能继续追问，现有方法遇到了什么共同困难，能否提出新的机制，并用证据说明贡献。

这只是帮助理解的例子，真实工作会交叉。本科生也能做科研，硕士和博士也需要不断补基础。硕士、博士培养还包含不同的学术研究与专业实践路线，具体目标要看项目规定。
'''.strip()))
    result.append(dict(title='A Doctorate and a Postdoc',titleZh='博士学位与博士后研究',chapter='Postdocs and Careers',cls='',steps=1,refs=['degree','postdoc-cn','postdoc','phd-name'],html='''
<div class="degree-comparison"><div><h3>PhD</h3><p class="comparison-term">Doctor of Philosophy</p><p>A research doctorate awarded across disciplines</p><small>Philosophy here refers broadly to the pursuit of knowledge.</small></div><div data-step="1"><h3>Postdoc</h3><p class="comparison-term">Postdoctoral Researcher</p><p>A temporary research appointment with professional development</p></div></div><div class="takeaway">A doctorate is a degree; a postdoc is research experience.</div>
''',script='''
接下来区分博士学位和博士后。你经常看到的 PhD，完整英文是 Doctor of Philosophy，字面译作哲学博士。这里的 Philosophy 采用更广义的求知含义，这个名称用于很多学科的研究型博士。

因此，PhD in Computer Science 是计算机科学博士；PhD in Philosophy 才是哲学专业博士。PhD 是学位名称，具体专业是另一个信息，博士也还有其他学位类型。

博士后的英文可以写作 Postdoctoral Researcher，中文是博士后研究人员。它描述取得博士学位后，一段阶段性的研究和专业发展经历，而不是新的学位层级。不同国家和机构的身份管理、期限与安排会有差异。
'''.strip()))
    result.append(keep(9,'''
博士已经接受过研究训练了，为什么还会选择博士后？常见目的有三个：拓展新的方向和方法，积累成果与合作关系，以及进一步形成自己的研究方向，为下一阶段职业作准备。

例如，一个人博士期间擅长算法，接下来希望进入有真实系统平台的团队，补充实验和工程经验。博士后期间也要承担实际科研工作，所以这段经历是否值得，需要结合岗位资源、指导支持和个人目标判断。

博士后是博士毕业后的一个选择。有人直接进入企业、研究机构，或在符合要求时申请教职，也有人先做博士后，再转向其他岗位。
''',title='Why Do a Postdoc?',titleZh='博士后为什么存在及职业去向',html=original[9]['html']))
    result.append(keep(11,'''
科研通常由团队共同推进。一个课题组里，可能有负责方向和资源的老师，也有博士后、其他科研人员、博士生、硕士生，以及参与研究的本科生。

大家围绕研究问题合作，同时承担不同任务。例如，有人设计方法，有人搭建系统，有人组织实验；学生也在这个过程中接受培养。

图里是一种常见示意。实际团队可能有多位负责人，也可能跨组、跨机构合作，具体指导关系和项目分工需要另外了解。
'''))
    result.append(keep(13,'''
这里重点分清三个称呼。导师描述对学生的培养和指导关系；PI 的完整英文是 Principal Investigator，通常译作项目负责人或课题负责人，强调对科研项目承担的责任；教授则是教师职称或岗位。

PI 的职责通常涉及研究推进、资源与经费协调、人员合作，以及相应规范要求。日常也会用 PI 指独立研究团队的负责人，正式资格仍要看机构和资助方规则。

同一个人可以同时是教授、项目 PI 和学生的导师；实际合作最多的人，也可能与正式学位导师不同。因此，了解课题组时，要把项目负责人、正式导师和日常指导安排分别看清楚。
''',html='<p class="role-definition">PI = Principal Investigator: responsibility for a research project</p>'+original[13]['html'].split('<div class="takeaway"')[0]))
    result.append(keep(14,'''
一些高校使用 Assistant Professor，助理教授；Associate Professor，副教授；Professor，教授，这些教师职级名称。国内高校也有讲师、副教授、教授等设置，不同制度之间需要结合学校理解。

另一个维度是聘任状态。一位副教授可能已经获得长聘，也可能仍处于预聘或考核阶段。只看到职级，还不足以判断聘任状态；能否担任某个项目的 PI 或某类研究生导师，也各有资格规定。
'''))
    result.append(keep(15,'''
Tenure-track 通常译作终身教职轨道，或者预聘长聘轨道。可以把它理解为一种聘任与考核路径：进入相应岗位后，教师开展研究、教学与服务等工作，再按机构规则接受长聘评审。处于轨道中，表示拥有相应路径和机会，结果取决于评审。

在美国学术语境里，tenure 的重要目的包括保障学术自由，为长期研究、学生培养和团队建设提供稳定条件。它通常涉及长期、无预先固定终止日期的任职资格，同时保留工作责任及按制度终止聘任的情形。

各校的年限、标准和具体安排不同，国内预聘长聘与美国制度也需要分别理解。判断一个岗位，最终要看所在机构的正式规定。
''',title='Tenure-Track and Tenure',titleZh='tenure-track 与 tenure',refs=['review','tenure'],html=original[15]['html']+'<p class="tenure-purpose-note">Tenure supports academic freedom and stable conditions for long-term work.</p>'))
    result.append(keep(17,'''
用一位虚构的林老师把这些信息合起来。林老师拥有博士学位，曾做过博士后，目前是某高校的助理教授，处于 tenure-track 阶段，同时担任一个项目的 PI。

这些称呼可以同时成立，因为它们分别描述学位、研究经历、职级、聘任状态和项目职责。至于能否正式指导某类研究生，还要看学校的导师资格认定。
'''))
    result.append(keep(20,'''
这期最重要的是，把不同维度的信息分开理解。培养阶段和学位、博士后经历、科研职责，以及教师职级和聘任状态，各自回答不同的问题。

你可以找一位感兴趣的老师，打开主页，试着把这些信息认出来，再了解他的研究方向和具体指导安排。

下一期，我们进入论文、会议、期刊，以及分区和推荐目录，看看研究成果怎样交流、发表和评价。
'''))
    result.append(keep(21))
    assert len(result)==12
    return result

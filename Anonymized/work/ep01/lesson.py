from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'outputs' / 'research-101-ep01'
OUT.mkdir(parents=True, exist_ok=True)

SOURCES = [
    dict(id='degree', title='教育部｜中华人民共和国学位法', url='https://www.moe.gov.cn/jyb_sjzl/sjzl_zcfg/zcfg_jyfl/202404/t20240426_1127804.html', note='2024年通过，2025年起施行；学位层级、学术学位与专业学位、授予条件。'),
    dict(id='degree-types', title='教育部｜学位法答记者问', url='https://www.moe.gov.cn/jyb_xwfb/s271/202404/t20240426_1127774.html', note='学术研究能力与专业实践能力的不同培养导向。'),
    dict(id='postdoc-cn', title='吉林大学｜博士后进站常见问答', url='https://bsh.jlu.edu.cn/info/1036/1296.htm', note='中国语境中的博士后研究经历与身份说明；不泛化其具体招聘条件。'),
    dict(id='postdoc', title='Stanford｜Postdoc Basics for New Faculty', url='https://postdocs.stanford.edu/faculty-mentors/postdoc-basics-new-faculty', note='博士后的研究、训练、指导与职业发展目的；具体身份管理因机构而异。'),
    dict(id='pi', title='NIH｜Principal Investigator 角色说明', url='https://www.era.nih.gov/erahelp/commons/Commons/roles/PI.htm?TocPath=Commons+Basics%7CUser+Roles+Summary%7C_____8', note='科研项目负责人的职责；本课将项目 PI 与口语中的团队负责人区分说明。'),
    dict(id='pi-rights', title='Harvard｜PI Eligibility', url='https://research.fas.harvard.edu/pi-eligibility', note='PI 资格取决于机构及资助方规则，不能只依据职称判断。'),
    dict(id='tenure', title='AAUP｜Tenure', url='https://www.aaup.org/tenure', note='美国学术语境中的 tenure、学术自由与长期稳定任职；不作为全球统一聘任规则。'),
    dict(id='review', title='AAUP｜Evaluations and Reviews', url='https://www.aaup.org/evaluations-and-reviews', note='考核路径、标准与机会；处于轨道中并不保证通过长聘评审。'),
    dict(id='ranks', title='南方科技大学｜师资列表', url='https://sustech.edu.cn/zh/colleges/', note='职级与长聘状态可以分别标注，例如助理教授、长聘副教授。'),
]

slides = []
def add(title, chapter, body, script, refs=(), cls='', steps=0):
    slides.append(dict(title=title, chapter=chapter, html=body, script=script.strip(), refs=list(refs), cls=cls, steps=steps))

add('本科、硕士、博士、博士后，到底是什么关系？', '开场', '''
<div class="cover-layout">
  <div class="cover-copy"><h1>本科、硕士、博士、博士后，<br><em>到底是什么关系？</em></h1><p class="cover-sub">从学生身份，到课题组与教师职业路径</p><div class="cover-baseline"><span>科研入门必修课</span><span>第一期</span></div></div>
  <div class="cover-map" aria-label="本期讲解的三个层面"><div class="cover-band"><span>学习与培养</span><strong>本科生 → 硕士生 → 博士生</strong></div><div class="cover-band accent"><span>研究与职业发展</span><strong>博士后 · 科研人员</strong></div><div class="cover-band"><span>职责与聘任</span><strong>导师 · PI · 教授<br>tenure-track</strong></div></div>
</div>''', '''
一个人博士毕业了，接下来去做博士后。另一个人刚成为助理教授，却已经在负责科研项目、指导博士生。你可能会问：博士后是不是比博士更高一级？助理教授到底算不算教授？导师和大家说的 PI，又是什么关系？

这期我们就把这些称呼放到一张地图里。先看本科、硕士、博士分别在培养什么，再看博士后为什么存在，最后走进一个课题组，弄清楚导师、PI、教授，以及 tenure-track。看完以后，你再打开一位老师的主页，应该就能读懂这些身份标签了。
''', cls='cover')

add('这些称呼，回答的是不同问题', '概念地图', '''
<div class="dimension-list"><div><span>培养身份</span><strong>现在处于什么学习阶段？</strong><small>本科生 · 硕士生 · 博士生</small></div><div data-step="1"><span>学历与学位</span><strong>完成了什么教育，取得什么资格？</strong><small>本科／研究生学历 · 学士／硕士／博士学位</small></div><div data-step="2"><span>岗位与职责</span><strong>现在做什么，负责什么？</strong><small>博士后 · 导师 · PI</small></div><div data-step="3"><span>职级与聘任</span><strong>处于哪类职位，按什么制度聘用？</strong><small>助理教授／副教授／教授 · tenure-track／长聘</small></div></div>
''', '''
先记住一个最重要的区别：这些称呼，回答的其实是不同问题。

本科生、硕士生、博士生，说的是正在接受什么阶段的培养。学历和学位，说的是完成了什么教育、获得了什么资格。博士后、导师和 PI，涉及正在从事的研究工作，以及承担的职责。教授、副教授这些称呼，还有 tenure-track 和长聘，则涉及职位与聘任制度。

同一个人可以同时拥有其中好几个标签。我们接下来逐个拆开，最后再把它们合起来。
''', steps=3)

add('学生身份、学历和学位', '培养与学位', '''
<table class="degree-table"><thead><tr><th>正在学习时的身份</th><th>完成相应教育后的学历</th><th>达到授予条件的学位</th></tr></thead><tbody><tr><td>本科生</td><td>本科</td><td><strong>学士</strong><span>Bachelor\u0027s degree</span></td></tr><tr data-step="1"><td>硕士研究生</td><td>硕士研究生</td><td><strong>硕士</strong><span>Master\u0027s degree</span></td></tr><tr data-step="2"><td>博士研究生</td><td>博士研究生</td><td><strong>博士</strong><span>Doctoral degree</span></td></tr></tbody></table><p class="qualification">以中国高等教育常见语境说明。毕业与学位授予分别有条件；其他国家及项目的制度有所不同。</p>
''', '''
我们先用中国高等教育里最常见的情况来理解。本科生是在接受本科教育的学生，完成相应教育后，学历是本科；符合学位授予条件，可以获得学士学位。

硕士生和博士生都属于研究生。完成相应培养后，可以分别取得硕士研究生、博士研究生学历；达到相应学位授予条件，则获得硕士、博士学位。

所以，“正在读博士”和“已经拿到博士学位”是两种状态。毕业证书和学位证书也各自对应不同的要求。我们日常说“他是个博士”，通常是在说他已经取得博士学位；说“他是博士生”，则是在说他正在接受博士培养。
''', refs=('degree',), steps=2)

add('本科：建立专业基础与学习方法', '培养与学位', '''
<div class="training-head"><strong>建立一套能继续学习、分析和解决问题的基础</strong></div><div class="training-columns"><div><span class="big-word">知识</span><h3>理解专业基础</h3><p>数据结构、算法<br>计算机系统与数学基础</p></div><div data-step="1"><span class="big-word">方法</span><h3>学会调用工具</h3><p>读资料、写程序<br>做实验、分析结果</p></div><div data-step="2"><span class="big-word">综合</span><h3>完成具体任务</h3><p>课程设计、项目实践<br>毕业设计与初步研究</p></div></div><p class="qualification">这里概括培养侧重点；本科阶段也可以参与科研、提出有价值的问题。</p>
''', '''
本科阶段，最重要的是建立比较系统的专业基础，同时学会继续学习的方法。

以计算机专业为例，你需要逐步理解数据结构、算法、计算机系统和必要的数学知识；也要练习查资料、写代码、做实验，把学到的东西用来完成一个具体任务。

这个阶段的价值，是让你面对一个新问题时，知道可以调用哪些知识、需要补什么、怎样验证自己的想法。本科生当然也可以参与科研，甚至做出很好的研究。这里讲的是培养重点，而不是给个人能力设上限。
''', refs=('degree',), steps=2)

add('硕士：围绕一个方向深入训练', '培养与学位', '''
<div class="split-compare"><div><h3>学术研究导向</h3><p class="large-copy">理解领域问题<br>掌握研究方法<br>完成有依据的研究</p></div><div data-step="1"><h3>专业实践导向</h3><p class="large-copy">深入专业场景<br>运用专门知识<br>解决实际专业问题</p></div></div><div class="takeaway" data-step="2">共同点：在一个方向上，接受更深入、更有针对性的训练</div><p class="qualification">两种导向可以交叉；具体目标、课程与成果要求以项目规定为准。</p>
''', '''
到了硕士阶段，训练通常会更集中。你可能开始围绕某个方向，系统地读文献、掌握专门方法，或者进入更具体的专业场景。

这里要注意，硕士培养有不同路线。学术研究导向的项目，更强调研究方法和学术问题；专业实践导向的项目，更强调专门知识在实际场景中的应用。两者之间也会交叉，比如专业学位项目同样可能有很强的研究训练。

所以，判断一个硕士项目在培养什么，最有用的办法，是看它的培养目标、课程和成果要求，而不只是看名字。你可以先把硕士理解为：在一个方向上，接受更深入、更有针对性的训练。
''', refs=('degree-types',), steps=2)

add('博士：独立研究与创新能力', '培养与学位', '''
<p class="lead-sentence">逐步形成提出问题、组织研究并建立可靠证据的能力</p><div class="research-flow"><div><span>提出问题</span><small>为什么值得研究？</small></div><b aria-hidden="true">→</b><div data-step="1"><span>设计方法</span><small>准备怎样解决？</small></div><b aria-hidden="true" data-step="1">→</b><div data-step="2"><span>检验证据</span><small>结果支持什么？</small></div><b aria-hidden="true" data-step="2">→</b><div data-step="3"><span>解释贡献</span><small>新增了什么认识？</small></div></div><p class="term-note">PhD = Doctor of Philosophy，哲学博士／常见的学术型博士学位名称，覆盖许多学科。</p><p class="qualification">博士也有专业学位类型；创新成果可体现于学术研究或专业实践。</p>
''', '''
博士培养的核心，是逐步形成独立开展研究、或者在专业实践中进行创新的能力。

这意味着，你需要理解一个问题为什么值得研究，现有方法还留下什么空间，然后设计自己的研究，收集和分析证据，解释结果到底支持哪些结论。

博士期间会得到导师和合作者的帮助。“独立”强调的是，你最终需要有能力对研究作出判断、承担学术责任，而不是任何事情都一个人完成。

你还会经常看到 PhD，完整英文是 Doctor of Philosophy，字面上译作哲学博士。这里的 Philosophy 采用更广义的“追求知识”之意，这个名称用于许多学科的研究型博士学位。

例如，PhD in Computer Science 是计算机科学博士；PhD in Philosophy，才是哲学专业的博士。你可以把 PhD 理解为学位名称，再看具体的学科和研究方向。博士学位同时还包括其他类型。
''', refs=('degree',), steps=3)

add('同一个方向，训练重点怎样变化', '培养与学位', '''
<p class="example-title">以“让一个程序运行得更快”为例</p><div class="example-ladder"><div><strong>本科</strong><p>理解性能瓶颈，运用已有方法完成优化</p></div><div data-step="1"><strong>硕士</strong><p>深入一个场景，比较方法并分析改进效果</p></div><div data-step="2"><strong>博士</strong><p>识别现有方法的边界，提出并验证创新贡献</p></div></div><p class="qualification">示意性的训练模型。实际任务会交叉，具体要求随项目与研究方向变化。</p>
''', '''
我们用同一个计算机问题举例：让一个程序运行得更快。

本科训练可能是先理解程序为什么慢，再学会使用性能分析工具，用已有算法或者系统方法完成优化。

到了硕士阶段，你可能围绕一个具体场景，深入比较几种方法，分析为什么一种方法更合适，以及改进在什么条件下有效。

博士研究则可能进一步追问：现有方法为什么在某类场景中普遍遇到困难？能不能提出一个新的机制，并用充分证据说明它带来了什么贡献？

这个例子帮助我们理解训练侧重点。真实研究里，这些工作会相互交叉，也会反复回到基础问题。
''', steps=2)

add('培养路径有分支', '培养与学位', '''
<div class="path-main"><div>本科</div><span aria-hidden="true">→</span><div>硕士</div><span aria-hidden="true">→</span><div>博士</div></div><div class="path-branch" data-step="1"><span>其他培养路径</span><strong>符合条件的直接攻博、硕博贯通等</strong></div><div class="exit-row" data-step="2"><span>就业与专业实践</span><span>继续深造与科研</span><span>其他个人发展选择</span></div><p class="qualification">路径与资格条件以招生和培养规定为准；不同阶段都可以作出不同发展选择。</p>
''', '''
把这些阶段放到一起，你会看到一条常见路径：本科、硕士、博士。但实际培养路径有分支。符合相应条件的人，可以选择直接攻读博士，也有硕博贯通等安排。

另外，每个阶段之后，都可以根据自己的目标选择就业、继续学习，或者进入不同类型的实践和研究工作。

因此，这张图表达的是培养路径，不是人生排名。学位主要说明你接受过什么训练、达到了相应项目的什么要求。具体做事的能力、兴趣和发展方向，还需要看一个人实际的经历与工作。
''', steps=2)

add('博士后：取得博士学位之后的研究经历', '博士后与去向', '''
<div class="postdoc-layout"><div class="degree-line"><span>学士</span><span>硕士</span><span class="current">博士</span><small>学位层级</small></div><div class="postdoc-block" data-step="1"><h3>博士后</h3><p>Postdoctoral Researcher<br>博士后研究人员</p><strong>一段阶段性的研究工作与专业发展经历</strong></div></div><div class="takeaway" data-step="2">博士后不是新的学位层级</div><p class="qualification">这里说明共同特征；各国及各机构的聘任身份、期限和管理方式存在差异。</p>
''', '''
现在来看最容易混淆的博士后。博士后的英文可以写作 Postdoctoral Researcher，中文是博士后研究人员。

抓住一个区别就好：博士是学位，博士后是一段研究与职业发展经历。取得博士学位以后，一个人可以进入博士后岗位，在一定阶段内从事研究，并继续接受指导和专业训练。

所以，博士后并不是在博士之上的另一个学位。在中国语境里，通常会说“做博士后研究”，以及“进站”“出站”。到了其他国家和机构，具体称谓和身份管理可能不同，我们可以先理解其中共同的研究与发展目的。
''', refs=('postdoc-cn','postdoc'), steps=2)

add('为什么博士毕业后，还要做博士后', '博士后与去向', '''
<div class="reason-rows"><div><strong>拓展</strong><h3>新的方向与方法</h3><p>换一个研究环境，补充技术与经验</p></div><div data-step="1"><strong>积累</strong><h3>成果与合作关系</h3><p>推进研究，建立更广的学术连接</p></div><div data-step="2"><strong>发展</strong><h3>更独立的科研能力</h3><p>形成研究方向，为下一阶段职业作准备</p></div></div><p class="qualification">博士后同时承担真实科研工作；具体发展目标应结合岗位、指导和个人计划。</p>
''', '''
你可能会问：博士已经训练独立研究能力了，为什么还有博士后？

因为获得博士学位，意味着达到了相应培养要求；进入下一阶段职业时，一个人可能还希望进一步拓展方法、转换研究方向，或者积累更成熟的研究经验。

比如，你博士期间擅长算法，接下来想把方法放到真实系统里验证。换到一个有系统平台和合作资源的团队，就可能帮助你把能力补齐。也有人希望继续推进成果、建立合作关系，为申请教职或其他研究岗位作准备。

博士后岗位同时承担实际科研工作。对个人来说，它能不能成为有价值的过渡，要看研究机会、指导支持、资源条件，以及它和自己职业目标的关系。
''', refs=('postdoc',), steps=2)

add('博士毕业后的去向，可以有很多种', '博士后与去向', '''
<div class="career-map"><div class="career-center">博士毕业</div><div class="career-options"><div><strong>高校教职</strong><small>教学、研究与人才培养</small></div><div><strong>博士后</strong><small>阶段性研究与职业发展</small></div><div><strong>企业研发</strong><small>产品、技术与研究工作</small></div><div><strong>研究机构等岗位</strong><small>专业研究与其他发展方向</small></div></div></div><p class="qualification">这是可能去向的示意；岗位要求和个人选择各不相同，博士后是其中一种选择。</p>
''', '''
把视野放宽，博士毕业之后有很多可能的去向：高校教职、博士后、企业研发、研究机构，以及其他适合自己的工作。

博士后是其中一种选择。有人直接进入企业，有人在符合岗位要求的情况下申请教职，也有人先做博士后，再转向其他岗位。

对于新手来说，理解这一点很有用：你可以倒过来思考，先看自己希望从事什么工作，再看那个方向看重哪些训练、经历与能力。这样，学位和博士后经历，才会和真实的职业目标联系起来。
''')

add('一个课题组怎样运转', '课题组与职责', '''
<div class="lab-map"><div class="lab-top"><strong>项目／团队负责人</strong><span>研究方向、项目组织、资源与指导</span></div><div class="lab-collaboration"><div><strong>博士后与其他科研人员</strong><span>开展研究 · 方法支持 · 合作指导</span></div><div><strong>博士生与硕士生</strong><span>研究训练 · 课题推进 · 学位培养</span></div><div><strong>参与研究的本科生</strong><span>学习方法 · 承担任务 · 逐步深入</span></div></div><div class="lab-result">共同推进研究问题、实验与成果</div></div><p class="qualification">示意结构；团队可能有多位负责人，也可能跨课题组、跨机构合作。</p>
''', '''
接下来，我们走进一个课题组。你可以把它理解为，围绕一些研究方向和项目开展合作的团队。

团队里可能有负责方向和资源的老师，有博士后、专职科研人员，也有博士生、硕士生，以及参与研究的本科生。不同成员承担的任务会有交叉，既有合作推进，也有具体分工。

比如，同一个系统项目里，有人负责整体方案，有人设计算法，有人搭建平台，还有人组织实验。学生也会在这个过程中接受培养。

图里画的是一种常见示意。实际团队可能有多位负责人，也可能通过跨组合作完成研究，所以不能只用一条行政上下级关系理解它。
''')

add('PI：负责科研项目的人', '课题组与职责', '''
<div class="pi-definition"><strong>PI</strong><div><h3>Principal Investigator</h3><p>项目负责人／课题负责人</p></div></div><div class="responsibility-grid"><div><strong>研究</strong><span>方向与项目实施</span></div><div><strong>资源</strong><span>经费与条件协调</span></div><div><strong>团队</strong><span>人员与合作组织</span></div><div><strong>责任</strong><span>规范与项目要求</span></div></div><p class="qualification">日常也常用 PI 指独立团队负责人；正式职责、申报资格以项目及机构规则为准。</p>
''', '''
PI 的完整英文是 Principal Investigator，中文通常译为项目负责人或者课题负责人。

在正式科研项目里，PI 要对项目的组织实施承担责任，通常涉及研究推进、经费和资源协调、人员合作，以及相应的研究规范要求。日常聊天时，大家也经常用 PI 指一个独立研究团队的负责人。

所以，当你听到“这个组的 PI 是谁”，对方通常是在问：谁在负责这个团队的研究方向和组织工作？

PI 首先是一种职责角色。一个人能否担任某个项目的 PI，需要看机构和资助方的具体规则。仅凭教授、助理教授这样的职称，还不能完整判断他的项目资格。
''', refs=('pi','pi-rights'))

add('导师、PI 和教授，分别描述什么', '课题组与职责', '''
<div class="role-compare"><div><strong>导师</strong><p>对谁承担培养与指导职责？</p><small>学位培养关系</small></div><div data-step="1"><strong>PI</strong><p>对哪个科研项目承担负责职责？</p><small>项目或团队角色</small></div><div data-step="2"><strong>教授</strong><p>处于哪类教师职称或岗位？</p><small>教师职级</small></div></div><div class="takeaway" data-step="3">同一个人可以同时担任多个角色</div>
''', '''
现在我们把三个称呼并排放在一起。导师，强调的是对学生的培养和指导关系；PI，强调对科研项目或者团队承担的负责职责；教授，强调教师的职称或者岗位。

同一个老师可以同时是教授、项目 PI，也是某位学生的导师。但这三个身份各自有自己的条件和责任。

例如，学生在一个大团队里做研究，实际合作最多的人可能是博士后或其他老师，而正式的学位导师是另一位老师。有些项目还会有联合指导安排。

因此，选择课题组时，除了看负责人是谁，还要了解谁实际指导、怎样讨论问题、资源怎样安排，以及团队如何支持学生成长。
''', refs=('pi','pi-rights'), steps=3)

add('教师职级与聘任状态，需要分别看', '职级与聘任', '''
<p class="lead-sentence">在部分高校，你会看到这样的教师职级名称</p><div class="rank-row"><div><strong>助理教授</strong><span>Assistant Professor</span></div><span aria-hidden="true">→</span><div><strong>副教授</strong><span>Associate Professor</span></div><span aria-hidden="true">→</span><div><strong>教授</strong><span>Professor</span></div></div><div class="appointment-strip" data-step="1"><span>另一个维度</span><strong>预聘／准聘</strong><strong>长聘</strong><strong>其他聘任类型</strong></div><p class="qualification">职级名称、晋升路径和长聘制度因国家与高校而异；“助理教授”不能跨制度直接等同于“讲师”。</p>
''', '''
你在一些高校主页上，会看到 Assistant Professor，助理教授；Associate Professor，副教授；以及 Professor，教授。这些是教师职位或者职级名称。

国内高校也有讲师、副教授、教授等不同设置。由于制度背景不同，我们要结合具体学校理解，尤其不要把助理教授和讲师做简单的一一对应。

还有一个需要单独看的维度，是聘任状态。比如，一位副教授可能已经获得长聘，也可能仍处于某种预聘或考核阶段。你在主页上看到“副教授”三个字，还需要继续看有没有相应的聘任说明。

这也就是为什么，有些老师会同时标注自己的职级和是否长聘。
''', refs=('ranks','review'), steps=1)

add('tenure-track：通向长聘评审的轨道', '职级与聘任', '''
<div class="term-heading"><strong>tenure-track</strong><span>终身教职轨道／预聘长聘轨道</span></div><div class="tenure-flow"><div><strong>受聘</strong><small>进入相应岗位</small></div><b aria-hidden="true">→</b><div><strong>发展与考核</strong><small>研究 · 教学 · 服务等</small></div><b aria-hidden="true">→</b><div><strong>长聘评审</strong><small>按机构规则评估</small></div></div><div class="tenure-outcomes" data-step="1"><span>通过后取得相应长聘资格</span><span>其他结果按机构制度处理</span></div><p class="qualification">各校的年限、标准与安排不同；国内预聘长聘与美国 tenure-track 需要结合具体制度理解。</p>
''', '''
接着是 tenure-track，通常译为终身教职轨道，或者预聘长聘轨道。

你可以先把它理解为一种聘任与考核路径。教师进入相应岗位以后，在一段发展和考核期内开展研究、教学与服务等工作，再按照机构的规则接受长聘评审。

这里的“轨道”，表达的是通向评审的路径与机会，并不等于已经获得长聘。通过以后取得什么资格，其他结果怎样处理，都要看具体制度。

国内一些高校使用预聘、准聘、长聘等称呼，和美国 tenure-track 的安排可能有联系，也有差异。因此，我们理解共同逻辑，同时把年限、考核要求这些细节留给学校的正式规定。
''', refs=('review','tenure'), steps=1)

add('tenure 为什么存在', '职级与聘任', '''
<div class="tenure-purpose"><div><h3>给长期研究以稳定条件</h3><p>研究可能需要持续积累<br>学生培养与团队建设也需要时间</p></div><div data-step="1"><h3>为学术自由提供保障</h3><p>支持基于证据开展探索<br>允许讨论和检验不同观点</p></div></div><div class="takeaway" data-step="2">tenure 通常指长期、无固定终止期限的任职资格，并伴随相应责任</div><p class="qualification">本页参考美国学术语境；长聘并不免除工作职责，也存在按制度终止聘任的情形。</p>
''', '''
那 tenure 为什么存在？在美国学术语境里，一个重要目的，是保护学术自由，并为长期的教学和研究提供稳定条件。

因为有些研究需要持续积累，结果也有不确定性。相对稳定的任职安排，有助于研究者开展长期探索，依据证据讨论问题，也有助于持续指导学生、建设团队。

Tenure 通常涉及长期、没有预先固定终止日期的任职资格。不过，教师仍然承担工作职责，制度里也会规定特定情形下的终止安排。

所以，我们可以把它理解为一套兼顾评审、稳定任职与学术责任的制度；真正判断一个岗位时，还是要回到所在学校的具体规则。
''', refs=('tenure',), steps=2)

add('把这些标签，放到同一个人身上', '综合示例', '''
<div class="person-example"><div class="person-name"><strong>林老师</strong><span>虚构示例</span><p>某高校计算机相关院系</p></div><div class="person-labels"><div><span>学位</span><strong>博士</strong></div><div data-step="1"><span>研究经历</span><strong>曾任博士后</strong></div><div data-step="2"><span>教师职级</span><strong>助理教授</strong></div><div data-step="3"><span>聘任状态</span><strong>tenure-track</strong></div><div data-step="4"><span>科研职责</span><strong>某项目 PI</strong></div></div></div><p class="qualification">是否具备研究生导师资格，以及具体项目申报资格，另按学校和项目规定认定。</p>
''', '''
我们用一位虚构的林老师，把整张地图合起来。

林老师取得了博士学位，毕业后做过博士后研究，后来受聘为某高校的助理教授，处于 tenure-track 阶段，同时负责一个科研项目，担任这个项目的 PI。

你看，这几句话完全可以同时成立。博士描述学位，博士后描述一段研究经历，助理教授描述现在的教师职级，tenure-track 描述聘任状态，PI 描述项目职责。

至于林老师能不能正式招收和指导某类研究生，还要看学校的导师资格认定。我们把每个标签放回对应维度，就能读懂一个人的学术经历和目前角色。
''', refs=('pi-rights','review'), steps=4)

add('打开教师主页，先读懂这几项', '综合示例', '''
<div class="profile-demo"><div class="profile-header"><strong>林老师</strong><span>教师主页示意 · 虚构信息</span></div><div><span>教育背景</span><p>在哪个方向接受过训练，获得什么学位</p></div><div><span>研究经历</span><p>做过什么工作，形成哪些研究积累</p></div><div><span>当前职位</span><p>职级与聘任状态分别是什么</p></div><div><span>团队与招生</span><p>研究问题、指导安排、合作与培养机会</p></div></div><p class="qualification">对科研新手来说，头衔提供背景；具体研究方向和指导方式帮助判断是否适合。</p>
''', '''
现在，你可以打开一位老师的主页，试着按这几个问题去读。

先看教育背景，理解他在哪些方向接受过训练；再看研究经历，了解他做过什么工作。接着，把当前职级和聘任状态分别看清楚。最后，回到对你最有用的内容：团队究竟研究什么，有哪些项目和培养机会，具体怎样指导学生。

如果你准备加入一个课题组，主页可以作为起点。后续还可以读一读相关工作，听团队介绍，和老师及学生交流。称呼帮你认识一个人的角色，实际研究与指导方式，则帮助你判断彼此是否合适。
''')

add('三个小问题，检查是否分清了', '回顾', '''
<div class="quiz-list"><div><strong>博士后，是新的学位层级吗？</strong><p data-step="1">它是一段研究工作与专业发展经历。</p></div><div><strong>助理教授，可以担任项目 PI 吗？</strong><p data-step="2">可能可以；资格需要看机构与项目规则。</p></div><div><strong>看到“副教授”，就能判断已经长聘吗？</strong><p data-step="3">还需要单独查看聘任状态。</p></div></div>
''', '''
我们用三个小问题检查一下。第一个，博士后是不是新的学位层级？你现在应该能分清，它是一段研究工作与专业发展经历。

第二个，助理教授能不能担任项目 PI？可能可以，需要看机构和项目的资格规则。职级与职责是两个维度。

第三个，看到一位老师是副教授，就能判断他已经获得长聘吗？还需要单独查看聘任状态。

如果这三个问题你都能解释清楚，这期最重要的概念就已经建立起来了。
''', refs=('postdoc-cn','pi-rights','review'), steps=3)

add('认识科研里的“人”，再认识科研成果', '回顾', '''
<div class="summary-map"><div><span>培养与资格</span><strong>本科／硕士／博士培养<br>学历与学位</strong></div><div><span>研究与职责</span><strong>博士后<br>导师与 PI</strong></div><div><span>职级与聘任</span><strong>助理教授／副教授／教授<br>tenure-track 与长聘</strong></div></div><p class="summary-action">找一位老师的主页，把这些信息分别认出来。</p><div class="next-episode"><span>下一期</span><strong>论文、会议、期刊和“分区”，到底是什么关系？</strong></div>
''', '''
今天我们先认识了科研里的人。本科、硕士、博士培养，描述的是学习阶段；学士、硕士、博士，才是相应的学位层级。博士后，是取得博士学位后的一段研究与发展经历。导师和 PI，涉及培养关系与科研职责；教授等职级，以及 tenure-track 和长聘，则描述职位与聘任制度。

你可以做一个很小的练习：找一位感兴趣的老师，打开他的主页，把这些信息分别认出来，再看看他的团队正在研究什么问题。

接下来，我们就能进入科研成果的世界了。下一期，我们会讲论文、会议、期刊，以及大家经常提到的分区和等级，看看一项研究是怎样被交流、发表和评价的。
''')

main_count = len(slides)
source_html = '<div class="source-grid">' + ''.join(f'<a href="{s["url"]}" target="_blank" rel="noopener noreferrer"><strong>{s["title"]}</strong><span>{s["note"]}</span></a>' for s in SOURCES) + '</div><p class="qualification">资料核验：2026-11-10。培养目标的归纳、程序优化例子与林老师案例属于教学解释或示意。</p>'
add('资料来源与适用范围', '参考资料', source_html, '本页供备课与查阅。国内学位以中国高等教育语境为起点；博士后身份和教师聘任制度存在地区与机构差异。具体申请条件、任职年限、考核标准和资格，以相应机构的正式规定为准。', cls='sources-slide')

from english_slides import localize
localize(slides, SOURCES)
from compact_episode import compact
slides=compact(slides)
from academic_roles import extend
slides=extend(slides, SOURCES)
main_count=len(slides)-2
DATA = dict(title=slides[0]['title'], titleZh=slides[0]['titleZh'], series='Research Essentials', language='en', scriptLanguage='zh-CN', episode=1, checked='2026-11-13', mainCount=main_count, slides=slides, sources=SOURCES)

if __name__ == '__main__':
    (OUT / 'lesson.json').write_text(json.dumps(DATA, ensure_ascii=False, indent=2), encoding='utf-8')
    script_chars = sum(len(''.join(s['script'].split())) for s in slides if s['cls']!='sources-slide')
    lines = [f'科研入门必修课 · 第一期\n{DATA["titleZh"]}', f'共 {main_count} 页讲解及收尾，另附 2 页参考资料。\n口播正文约 {script_chars} 字符。语速、停顿和演示时间会影响成片时长。', '以下为逐页可直接讲述的口播正文。页码与 HTML 演示一一对应；画面按键逐步显示时，可按自然语意推进。']
    for i, s in enumerate(slides, 1):
        if s['cls']=='sources-slide':continue
        lines.append(f'第 {i:02d} 页｜{s["titleZh"]}\n\n{s["script"]}')
    lines.append('参考资料与说明\n\n资料核验日期：2026-11-10。以下为备课来源，不需要逐条口播。\n\n' + '\n\n'.join(f'{s["titleZh"]}\n{s["url"]}\n{s["noteZh"]}' for s in SOURCES))
    (OUT / '第一期口播稿.txt').write_text('\n\n\n'.join(lines) + '\n', encoding='utf-8-sig')
    print(json.dumps(dict(slides=len(slides), main=main_count, script_chars=script_chars, estimated_minutes=round(script_chars/250,1)), ensure_ascii=False))

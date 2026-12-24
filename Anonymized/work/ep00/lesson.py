from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'outputs'/'research-101-ep00'
OUT.mkdir(parents=True,exist_ok=True)
slides=[
dict(title='Research Essentials: Start Here',chapter='Series Introduction',cls='cover',steps=0,refs=[],html='''
<div class="cover-layout"><div class="cover-copy"><h1>Research Essentials<br><em>Start Here</em></h1><p class="cover-sub">A beginner's guide to academic life, research papers, and practical tools</p><div class="cover-baseline"><span>For newcomers to computing research</span><span>Episode 0</span></div></div><div class="cover-map" aria-label="The scope of the series"><div class="cover-band"><span>Academic life</span><strong>Understand the academic landscape</strong></div><div class="cover-band accent"><span>Research papers</span><strong>Find your way through the literature</strong></div><div class="cover-band"><span>Practical tools</span><strong>Learn through concrete examples</strong></div></div></div>
'''.strip(),script="大家好，欢迎来到《科研入门必修课》，这将会是我最近开的一个新坑，也就是新的一个系列的视频。\n\n做这个系列，主要是因为我发现，很多同学已经开始尝试科研了，但对其中一些很基础、也很重要的知识，还没有系统的了解。比如，博士和博士后有什么区别？会议和期刊，以及他们的分区、评级又是什么？这些词在日常科研中可能经常听见，却未必有人把它去系统地讲清楚。\n\n所以，我想结合自己的学习和科研经历，把科研入门需要了解的概念、常用工具和基本操作，整理成一系列视频。\n\n希望这个系列能帮计算机方向刚接触科研的同学补上这些基础信息。"),
dict(title='Who This Series Is For',chapter='Introduction',cls='',steps=0,refs=[],html='<div class="intro-outline"><div><h3>Starting a research project</h3><p>Learn how people in a lab work together.</p></div><div><h3>Reading your first paper</h3><p>Find out how researchers share and review their work.</p></div></div>',script='如果你正准备参加第一个科研项目，或者刚开始阅读论文，这个系列会带你了解课题组如何分工，以及研究者怎样发表和评审论文。'),
dict(title='What Comes Next',chapter='Future Topics',cls='',steps=1,refs=[],html='''
<div class="intro-outline"><div><h3>Academic life and publications</h3><p>Degrees, research roles, papers, conferences, journals, and rankings</p></div><div><h3>Practical research skills</h3><p>Linux, remote servers, experiments, and other useful tools</p></div></div><div class="takeaway" data-step="1">Future topics will evolve with practical needs and audience feedback.</div><div class="intro-next"><span>Next: Academic Training and Careers</span><a href="../research-101-ep01/index.html">Open Episode 1</a></div>
'''.strip(),script='所以呢，我们后面会先从比如本科、硕博、博士后，这种课题组里的常见身份讲起，再去介绍会议、期刊区别呀，投稿流程，和分区、分级等。\n\n之后也可能讲到 Linux 基础操作、远程 server 的使用等等各种实用操作。\n\n当然具体的内容呢，可能会根据实际需要和大家的反馈逐步调整与扩展。也欢迎大家把想了解的问题留在评论区，如果是我能讲明白的呢可能就会放在后面的视频里来进行阐释，谢谢大家。所以废话不多说，那让我们来直接进入chapter 1吧。'),
]
DATA=dict(title=slides[0]['title'],titleZh='科研入门必修课：系列开场',series='Research Essentials',episode=0,language='en',mainCount=3,slides=slides,sources=[])

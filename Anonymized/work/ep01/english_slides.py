"""English slide copy; the original Chinese narration is preserved."""

def localize(slides, sources):
    chapters = {
        '开场': 'Introduction', '概念地图': 'The Big Picture',
        '培养与学位': 'Education and Degrees', '博士后与去向': 'Postdocs and Careers',
        '课题组与职责': 'Research Groups and Roles', '职级与聘任': 'Rank and Appointment',
        '综合示例': 'Putting It Together', '回顾': 'Recap', '参考资料': 'Sources',
    }
    copy = [
('Undergraduate, Master\u0027s, PhD, Postdoc: How Do They Fit Together?', '''
<div class="cover-layout"><div class="cover-copy"><h1>Undergraduate, Master\u0027s, PhD, Postdoc:<br><em>How Do They Fit Together?</em></h1><p class="cover-sub">Understanding academic training, research groups and faculty careers</p><div class="cover-baseline"><span>Research Essentials</span><span>Episode 1</span></div></div><div class="cover-map" aria-label="Three parts of this episode"><div class="cover-band"><span>Education</span><strong>Undergraduate → Master\u0027s → Doctoral</strong></div><div class="cover-band accent"><span>Research and careers</span><strong>Postdoctoral research</strong></div><div class="cover-band"><span>Roles and appointments</span><strong>Adviser / PI / Professor<br>Tenure-track</strong></div></div></div>
'''),
('Different Labels Answer Different Questions', '''
<div class="dimension-list"><div><span>Student status</span><strong>What stage of education are you in?</strong><small>Undergraduate / Master\u0027s / Doctoral student</small></div><div data-step="1"><span>Education and degrees</span><strong>What education and qualifications have you completed?</strong><small>Educational attainment / Bachelor\u0027s, master\u0027s or doctoral degree</small></div><div data-step="2"><span>Positions and roles</span><strong>What work do you do, and what are you responsible for?</strong><small>Postdoc / Adviser / Principal Investigator</small></div><div data-step="3"><span>Rank and appointment</span><strong>What position do you hold, and how are you appointed?</strong><small>Assistant, associate or full professor / Tenure-track or tenured</small></div></div>
'''),
('Student Status, Education and Degrees', '''
<table class="degree-table"><thead><tr><th>Student status</th><th>Education completed in China</th><th>Degree, if requirements are met</th></tr></thead><tbody><tr><td>Undergraduate student</td><td>Undergraduate education</td><td><strong>Bachelor\u0027s degree</strong></td></tr><tr data-step="1"><td>Master\u0027s student</td><td>Master\u0027s-level graduate education</td><td><strong>Master\u0027s degree</strong></td></tr><tr data-step="2"><td>Doctoral student</td><td>Doctoral-level graduate education</td><td><strong>Doctoral degree</strong></td></tr></tbody></table>
'''),
('Undergraduate Study: Building Foundations', '''
<div class="training-head"><strong>Build a foundation for learning, analysis and problem-solving</strong></div><div class="training-columns"><div><span class="big-word">Knowledge</span><h3>Understand the fundamentals</h3><p>Data structures and algorithms<br>Systems and mathematics</p></div><div data-step="1"><span class="big-word">Methods</span><h3>Learn to use the tools</h3><p>Read, program and experiment<br>Analyze the results</p></div><div data-step="2"><span class="big-word">Practice</span><h3>Bring skills together</h3><p>Coursework and projects<br>Capstones and early research</p></div></div>
'''),
('Master\u0027s Study: Going Deeper in a Field', '''
<div class="split-compare"><div><h3>Research-oriented training</h3><p class="large-copy">Understand a research area<br>Learn research methods<br>Conduct a rigorous study</p></div><div data-step="1"><h3>Professional training</h3><p class="large-copy">Explore a professional setting<br>Apply specialist knowledge<br>Address practical problems</p></div></div><div class="takeaway" data-step="2">Shared goal: deeper, more focused training in a field</div>
'''),
('Doctoral Study: Independent Research', '''
<p class="lead-sentence">Develop the ability to frame questions, organize research and build reliable evidence</p><div class="research-flow"><div><span>Ask</span><small>Why does it matter?</small></div><b aria-hidden="true">→</b><div data-step="1"><span>Design</span><small>What will you do?</small></div><b aria-hidden="true" data-step="1">→</b><div data-step="2"><span>Test</span><small>What do results show?</small></div><b aria-hidden="true" data-step="2">→</b><div data-step="3"><span>Explain</span><small>What is new?</small></div></div><p class="term-note">PhD = Doctor of Philosophy, a research doctorate across disciplines.<br>Here, Philosophy refers broadly to the pursuit of knowledge.</p>
'''),
('One Problem, Different Training Goals', '''
<p class="example-title">Example: making a program run faster</p><div class="example-ladder"><div><strong>Undergraduate</strong><p>Understand the bottleneck and apply established methods</p></div><div data-step="1"><strong>Master\u0027s</strong><p>Study a specific setting, compare methods and explain improvements</p></div><div data-step="2"><strong>Doctoral</strong><p>Identify a limitation, then propose and test an original contribution</p></div></div>
'''),
('Education Has More Than One Path', '''
<div class="path-main"><div>Undergraduate<br>study</div><span aria-hidden="true">→</span><div>Master\u0027s<br>study</div><span aria-hidden="true">→</span><div>Doctoral<br>study</div></div><div class="path-branch" data-step="1"><span>Other routes</span><strong>Direct-entry doctoral and integrated master\u0027s–doctoral programs</strong></div><div class="exit-row" data-step="2"><span>Employment and professional practice</span><span>Further study and research</span><span>Other personal goals</span></div>
'''),
('A Postdoc Is a Research Appointment', '''
<div class="postdoc-layout"><div class="degree-line"><span>Bachelor\u0027s</span><span>Master\u0027s</span><span class="current">Doctorate</span><small>Degree levels</small></div><div class="postdoc-block" data-step="1"><h3>Postdoc</h3><p>Postdoctoral Researcher</p><strong>A temporary period of research and professional development</strong></div></div><div class="takeaway" data-step="2">A postdoc is not an additional degree level</div>
'''),
('Why Do a Postdoc After a Doctorate?', '''
<div class="reason-rows"><div><strong>Explore</strong><h3>New directions and methods</h3><p>Develop skills and experience in a different research environment</p></div><div data-step="1"><strong>Build</strong><h3>Research and collaborations</h3><p>Advance work and build a wider network of collaborators</p></div><div data-step="2"><strong>Develop</strong><h3>Greater research independence</h3><p>Shape a research agenda and prepare for the next career stage</p></div></div>
'''),
('Career Paths After a Doctorate', '''
<div class="career-map"><div class="career-center">Doctoral<br>graduate</div><div class="career-options"><div><strong>Faculty positions</strong><small>Teaching, research and mentoring</small></div><div><strong>Postdoctoral research</strong><small>Research and career development</small></div><div><strong>Industry research</strong><small>Products, technology and research</small></div><div><strong>Research institutes and more</strong><small>Specialist research and other careers</small></div></div></div>
'''),
('How a Research Group Works', '''
<div class="lab-map"><div class="lab-top"><strong>Project / group lead</strong><span>Direction, projects, resources and guidance</span></div><div class="lab-collaboration"><div><strong>Postdocs and research staff</strong><span>Research / Methods / Collaborative guidance</span></div><div><strong>Doctoral and master\u0027s students</strong><span>Research training / Projects / Degree work</span></div><div><strong>Undergraduate researchers</strong><span>Learning methods / Contributing / Exploring</span></div></div><div class="lab-result">Working together on research questions, experiments and outcomes</div></div>
'''),
('PI: Responsibility for a Research Project', '''
<div class="pi-definition"><strong>PI</strong><div><h3>Principal Investigator</h3><p>The person responsible for a research project</p></div></div><div class="responsibility-grid"><div><strong>Research</strong><span>Direction and delivery</span></div><div><strong>Resources</strong><span>Funding and coordination</span></div><div><strong>Team</strong><span>People and collaboration</span></div><div><strong>Accountability</strong><span>Standards and obligations</span></div></div>
'''),
('Adviser, PI and Professor: Different Roles', '''
<div class="role-compare"><div><strong>Adviser</strong><p>Whose education and research do you supervise?</p><small>A supervision relationship</small></div><div data-step="1"><strong>PI</strong><p>Which research project are you responsible for?</p><small>A project or group role</small></div><div data-step="2"><strong>Professor</strong><p>What faculty rank or position do you hold?</p><small>A faculty rank</small></div></div><div class="takeaway" data-step="3">One person can hold several roles at the same time</div>
'''),
('Faculty Rank and Appointment Status', '''
<p class="lead-sentence">Examples of faculty rank titles used in some university systems</p><div class="rank-row"><div><strong>Assistant<br>Professor</strong></div><span aria-hidden="true">→</span><div><strong>Associate<br>Professor</strong></div><span aria-hidden="true">→</span><div><strong>Full<br>Professor</strong></div></div><div class="appointment-strip" data-step="1"><span>A separate dimension</span><strong>Probationary</strong><strong>Tenured</strong><strong>Other appointments</strong></div>
'''),
('Tenure-Track: A Path to Tenure Review', '''
<div class="term-heading"><strong>tenure-track</strong><span>An appointment and review pathway</span></div><div class="tenure-flow"><div><strong>Appointment</strong><small>Enter an eligible faculty position</small></div><b aria-hidden="true">→</b><div><strong>Development and review</strong><small>Research / Teaching / Service</small></div><b aria-hidden="true">→</b><div><strong>Tenure review</strong><small>Assessment under institutional rules</small></div></div><div class="tenure-outcomes" data-step="1"><span>Tenure following a successful review</span><span>Other outcomes follow institutional policy</span></div>
'''),
('Why Tenure Exists', '''
<div class="tenure-purpose"><div><h3>Stability for long-term research</h3><p>Time for sustained investigation<br>Continuity in mentoring and teams</p></div><div data-step="1"><h3>Protection for academic freedom</h3><p>Freedom to follow the evidence<br>Room to discuss and test ideas</p></div></div><div class="takeaway" data-step="2">Tenure generally means an indefinite appointment, with continuing responsibilities</div>
'''),
('One Person, Several Labels', '''
<div class="person-example"><div class="person-name"><strong>Dr. Lin</strong><span>Fictional example</span><p>A university computing department</p></div><div class="person-labels"><div><span>Degree</span><strong>Doctorate</strong></div><div data-step="1"><span>Experience</span><strong>Former postdoc</strong></div><div data-step="2"><span>Faculty rank</span><strong>Assistant professor</strong></div><div data-step="3"><span>Appointment</span><strong>Tenure-track</strong></div><div data-step="4"><span>Project role</span><strong>Principal Investigator</strong></div></div></div>
'''),
('How to Read a Faculty Profile', '''
<div class="profile-demo"><div class="profile-header"><strong>Dr. Lin</strong><span>Illustrative profile / Fictional information</span></div><div><span>Education</span><p>Fields of training and degrees awarded</p></div><div><span>Research</span><p>Previous work and research experience</p></div><div><span>Position</span><p>Faculty rank and appointment status</p></div><div><span>Group</span><p>Research questions, supervision, collaborations and opportunities</p></div></div>
'''),
('Three Questions to Check Your Understanding', '''
<div class="quiz-list"><div><strong>Is a postdoc another degree level?</strong><p data-step="1">It is a period of research and professional development.</p></div><div><strong>Can an assistant professor be a project PI?</strong><p data-step="2">Possibly. Eligibility depends on institutional and project rules.</p></div><div><strong>Does “associate professor” automatically mean “tenured”?</strong><p data-step="3">Check appointment status separately.</p></div></div>
'''),
('From the People to the Research', '''
<div class="summary-map"><div><span>Education and qualifications</span><strong>Students and degrees<br>Undergraduate to doctoral</strong></div><div><span>Research and responsibilities</span><strong>Postdoctoral appointments<br>Advisers and PIs</strong></div><div><span>Rank and appointment</span><strong>Faculty rank<br>Tenure-track and tenure</strong></div></div><p class="summary-action">Find a faculty profile and identify each kind of information.</p><div class="next-episode"><span>Next episode</span><strong>Papers, conferences, journals and rankings: how do they fit together?</strong></div>
'''),
('Sources', ''),
    ]
    source_copy = [
        ('China MOE / Academic Degrees Law', 'Degree levels and award requirements.'),
        ('China MOE / Degree Types', 'Research and professional degree routes.'),
        ('Jilin University / Postdoc FAQ', 'Postdoctoral status in the Chinese context.'),
        ('Stanford / Postdoc Training', 'Research, mentoring and career development.'),
        ('US NIH / Principal Investigator', 'Responsibilities for leading a research project.'),
        ('Harvard / PI Eligibility', 'Institutional and funder eligibility rules.'),
        ('AAUP / Tenure', 'US tenure, stability and academic freedom.'),
        ('AAUP / Evaluations and Reviews', 'Review processes and appointment outcomes.'),
        ('SUSTech / Faculty Directory', 'Faculty rank and tenure status as separate labels.'),
    ]
    assert len(copy) == len(slides) == 22
    for slide, (title, body) in zip(slides, copy):
        slide['titleZh'] = slide['title']
        slide['title'] = title.replace('\u0027', "'")
        slide['chapter'] = chapters[slide['chapter']]
        slide['html'] = body.strip().replace('\u0027', "'")
    for source, (title, note) in zip(sources, source_copy):
        source['titleZh'], source['noteZh'] = source['title'], source['note']
        source['title'], source['note'] = title, note
    sources.append(dict(id='phd-name', title='Penn / The Meaning of PhD', url='https://globalyouth.wharton.upenn.edu/glossary/phd/', note='The broad meaning of Philosophy in the degree name.', titleZh='宾夕法尼亚大学｜PhD 名称中的 Philosophy', noteZh='PhD 的完整名称，以及 Philosophy 在学位名称中的广义含义。'))
    slides[5]['refs'].append('phd-name')
    slides[-1]['html'] = '<div class="source-grid">' + ''.join(f'<a href="{s["url"]}" target="_blank" rel="noopener noreferrer"><strong>{s["title"]}</strong><span>{s["note"]}</span></a>' for s in sources) + '</div>'

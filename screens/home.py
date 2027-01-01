import base64
from pathlib import Path
import streamlit as st

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def image_uri(filename):
    path = ASSETS / filename
    mime = 'image/jpeg' if path.suffix.lower() == '.jpg' else 'image/png'
    return f'data:{mime};base64,' + base64.b64encode(path.read_bytes()).decode('ascii')


def heading(anchor, label, title, description):
    st.html(f'''<section id="{anchor}" class="cl-heading"><div class="eyebrow">{label}</div><h2>{title}</h2><p>{description}</p></section>''')


def home_screen(navigate):
    st.html('''<section id="cl-home" class="cl-hero">
      <div class="hero-grid"></div>
      <div class="hero-copy"><span class="hero-pill"><i></i> THE SMART CAMPUS WORKSPACE</span>
      <h1>Less roll call.<br><span>More learning.</span></h1>
      <div class="rotating" aria-hidden="true"><span>AI-assisted attendance</span><span>Connected classrooms</span><span>Meaningful insights</span></div>
      <p>One workspace for students and educators to manage classroom attendance, subjects and academic records.</p>
      <a class="hero-link" href="#cl-portals" target="_self">Explore your workspace ↓</a></div>
      <div class="orbit-stage" aria-hidden="true"><div class="orbit orbit-a"></div><div class="orbit orbit-b"></div>
      <div class="hero-dashboard"><div class="dash-top"><span>◈ ClassLens</span><small>DEMO</small></div><div class="dash-label">Attendance overview</div><div class="dash-value">87.5<span>%</span></div><div class="bars"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div><div class="dash-bottom">Weekly attendance <b>✓</b></div></div>
      <div class="float-card float-one"><b>◎</b><div>Face recognition<small>Planned technology</small></div></div>
      <div class="float-card float-two"><b>≋</b><div>Voice recognition<small>Planned technology</small></div></div>
      <div class="float-card float-three"><b>✓</b><div>Attendance records<small>Unified workspace</small></div></div>
      <div class="float-card float-four"><b>▥</b><div>Analytics<small>Classroom insights</small></div></div></div>
    </section>''')
    heading('cl-portals','YOUR WORKSPACE','One platform. Two experiences.','Choose your role to explore the ClassLens workspace.')
    for col, role, icon, title, text, features in zip(st.columns(2,gap='medium'), ['student','teacher'], ['🎓','▤'], ['Student portal','Teacher portal'], ['Stay connected to your academic journey.','A clearer view of every classroom.'], [['Attendance overview','Subjects and timetable','Academic records'],['Classroom and subject management','Attendance monitoring','Student records']]):
        with col:
            with st.container(key=f'portal_{role}', border=True):
                items = ''.join(f'<li>{f}</li>' for f in features)
                st.html(f'''<div class="portal-inner"><span class="portal-symbol">{icon}</span><small>FOR {role.upper()}S</small><h3>{title}</h3><p>{text}</p><ul>{items}</ul></div>''')
                if st.button(f'Enter {role} portal →', key=f'{role}_portal', type='primary', use_container_width=True):
                    navigate('login', role)
    technology_section()
    workflow_section()
    faq_section()
    st.html('''<section class="end-banner"><div class="eyebrow">BUILT FOR BETTER CLASSROOMS</div><h2>Education comes first.</h2><p>Less paperwork. Better insights. More time for learning.</p><a class="hero-link" href="#cl-portals" target="_self">Explore ClassLens ↑</a></section>''')


def technology_section():
    heading('cl-tech','THE TECHNOLOGY','Intelligence behind the experience.','Explore the optional AI attendance features planned for ClassLens.')
    cards = [
        ('face_recognition.jpg','Face recognition illustration','COMPUTER VISION','Face Recognition','A planned camera-based attendance experience with consent, teacher review and a manual alternative.'),
        ('voice_recognition.png','Voice waveform illustration','AUDIO INTELLIGENCE','Voice Recognition','An optional voice-based attendance concept, designed to complement existing check-in methods.')
    ]
    html = '<div class="tech-grid">'
    for filename, alt, tag, title, desc in cards:
        try:
            visual = f'<img src="{image_uri(filename)}" alt="{alt}">'
        except FileNotFoundError:
            visual = f'<div class="image-fallback">{alt} — image missing</div>'
        html += f'''<article class="tech-card">{visual}<div class="tech-body"><div class="eyebrow">{tag} · PLANNED</div><h3>{title}</h3><p>{desc}</p><span class="tech-note">Optional · Privacy-conscious design</span></div></article>'''
    st.html(html + '</div>')


def workflow_section():
    heading('cl-workflow','HOW IT WORKS','From lecture to insight.','A proposed four-step attendance workflow.')
    steps = [('＋','Create session','Select the subject and start a lecture session.'),('◎','Record attendance','Use an available check-in method.'),('✓','Review records','Teachers confirm and correct attendance entries.'),('▥','View analytics','Explore subject-wise records and classroom insights.')]
    html = '<div class="workflow-grid">'
    for i,(icon,title,desc) in enumerate(steps,1):
        html += f'''<article class="workflow"><div class="step-icon">{icon}</div><div class="eyebrow">STEP {i:02}</div><h3>{title}</h3><p>{desc}</p></article>'''
    st.html(html + '</div>')


def faq_section():
    heading('cl-faq','QUESTIONS & ANSWERS','Frequently asked questions.','Everything you need to know about the current preview.')
    questions = [('Is ClassLens ready to record attendance?','Not yet. This is a frontend preview with demonstration data.'),('Who can use ClassLens?','The planned platform includes separate student and teacher workspaces.'),('Are face and voice recognition mandatory?','No. The proposed AI methods are optional, with manual attendance alternatives.'),('Can I create a real account?','Registration and login authentication will be integrated in a later phase.'),('Can I switch between light and dark mode?','Yes. Use the theme button in the navigation bar.')]
    for q,a in questions:
        with st.expander(q):
            st.write(a)

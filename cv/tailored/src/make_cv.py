import json, sys, html, subprocess, os
spec = json.load(open(sys.argv[1])); out = sys.argv[2]
E = html.escape
P = {
 "iams": ("IAMS (MSc thesis)", "Python · Multi-agent LLM · Dify", "Multi-agent AI decision-support system for off-grid solar-plus-storage (PV-BESS) feasibility in emerging markets."),
 "redteam": ("AI-Agent-Red-Team", "Python · FastAPI · LangGraph · React", "Red-teaming for tool-calling and RAG-backed agents: multi-turn attacks, injection via retrieved documents and a self-growing daily findings log."),
 "pis": ("Prompt Injection Scanner", "Python · LLM-as-judge", "Tests LLM system prompts against 22 injection payloads across 7 categories, with keyword and LLM-judge scoring."),
 "rag": ("RAG Assistant", "LangChain · ChromaDB · Streamlit", "Chat with your documents: grounded answers with inline citations, conversation memory, RAGAS evaluation and LangSmith tracing."),
 "nta": ("Network Traffic Analyzer", "Python · Scapy", "TCP sniffer that flags port scans and cleartext credentials in live traffic."),
 "vpn": ("vpn-fleet-manager", "Java 17 · Spring Boot · PostgreSQL · Redis · Docker", "Back office for a VPN fleet covering node management and client configuration issuance."),
 "sql": ("SQL Data Analyst Assistant", "LangChain · Streamlit · PostgreSQL", "Natural-language-to-SQL engine with automatic charts, AI summaries and a guard that blocks mutating queries."),
 "rl": ("RL Solar-Battery Energy Management", "Python · Q-learning · DQN · PPO", "Reinforcement-learning controllers for a PV-plus-battery system, benchmarked against rule-based baselines."),
 "web": ("MovieTracker · helloworldEdu", "Next.js · TypeScript · Prisma · PostgreSQL", "Live full-stack apps: a recommendation and watchlist tracker, and a learning platform with courses, quizzes and certificates."),
 "vuln": ("Vulnerable Web App (teaching)", "Python · Flask", "Deliberately vulnerable app with 6 documented flaws (XSS, SQLi, CSRF, IDOR among them) for secure-coding training."),
 "email": ("Todo & Email Automation Agent", "Python · LangChain", "Turns plain-English reminders into emails and sends them on schedule."),
 "maze": ("Maze Robot (competition)", "Robotics · Embedded", "Autonomous maze-solving robot; won 3rd Prize at the World Vocational College Skills Competition."),
 "energy": ("Energy project designs (Ethiopia)", "EV charging · PV · BESS · Microgrids", "960 kW fast-charging hub (8 dual-gun 120 kW DC chargers); 818 kWp PV + 261 kWh BESS hospital microgrid; 7 MW PV + 2 MW BESS off-grid mining microgrid."),
}
proj = "".join(f'<div class="p"><div class="ph"><b>{E(P[k][0])}</b><span>{E(P[k][1])}</span></div><div>{E(P[k][2])}</div></div>' for k in spec["projects"])
star = "".join(f"<li>{E(b)}</li>" for b in spec["star_bullets"])
skills = "".join(f'<div class="sk"><b>{E(k)}</b><br>{E(v)}</div>' for k,v in spec["skills"])
doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@page {{ size: A4; margin: 9mm 12mm; }}
body {{ font-family: 'DejaVu Sans', Arial, sans-serif; font-size: 8.5pt; color:#1a1a1a; line-height:1.25; margin:0 }}
h1 {{ font-size: 20pt; margin:0; letter-spacing:.5px }}
.t {{ font-size: 10.5pt; color:#1f4e79; font-weight:bold; margin:2px 0 4px }}
.c {{ font-size: 8.6pt; color:#333 }} .c a {{ color:#1f4e79; text-decoration:none }}
h2 {{ font-size: 9.6pt; color:#1f4e79; letter-spacing:1.5px; border-bottom:1.2px solid #1f4e79; margin:7px 0 3px; padding-bottom:1px }}
.r {{ display:flex; justify-content:space-between; gap:10px }} .r span {{ white-space:nowrap }} ul {{ margin:2px 0 0 15px; padding:0 }} li {{ margin:1px 0 }}
.p {{ margin:0 0 3px }} .ph {{ display:flex; justify-content:space-between }} .ph span {{ color:#555; font-size:8.3pt }}
.skills {{ display:grid; grid-template-columns:1fr 1fr; gap:3px 14px }} .sk {{ font-size:8.8pt }}
</style></head><body>
<h1>DAWIT ABDISA <span style="font-size:11pt;font-weight:normal">(David)</span></h1>
<div class="t">{E(spec["headline"])}</div>
<div class="c">Suzhou, China · open to relocation · available immediately · +86 132-3517-8205 · davidabdisa40@gmail.com<br>
<a href="https://www.linkedin.com/in/helloworldceo">linkedin.com/in/helloworldceo</a> · <a href="https://github.com/Helloworldceo">github.com/Helloworldceo</a> · <a href="https://dawit-abdisa.netlify.app/">dawit-abdisa.netlify.app</a></div>
<h2>PROFILE</h2><div>{E(spec["summary"])}</div>
<h2>EXPERIENCE</h2>
<div class="r"><b>Solution Engineer &amp; Pre-sales Technical Engineer, New Energy &amp; EV Charging, Star Charge</b><span>2025 – 2026</span></div><ul>{star}</ul>
<div class="r" style="margin-top:4px"><b>Freelance Full-Stack Developer &amp; IT Tutor</b><span>2019 – 2025</span></div><ul>
<li>Designed, built and launched client websites and platforms, including Ethioweb.net, a community platform for Ethiopians in China.</li>
<li>Provided IT tutoring and technical consulting to students and small businesses.</li></ul>
<div class="r" style="margin-top:4px"><b>Innovation &amp; Entrepreneurship Program, Tsinghua University</b><span>2021</span></div><ul>
<li>Completed "Innovation &amp; Entrepreneurship in the Digital Economy" and the Global Summer School "Innovation for SDG".</li>
<li>Received Tsinghua Innovation Recognition and a Blockchain &amp; Digital Economy certificate.</li></ul>
<div class="r" style="margin-top:4px"><b>Teaching Assistant, International Student Office, Changzhou University</b><span>2020 – 2023</span></div><ul>
<li>Bridged communication between international students and Chinese teaching staff; supported recruitment and events.</li></ul>
<h2>SELECTED PROJECTS</h2>{proj}
<h2>EDUCATION</h2>
<div class="r"><b>MSc Software Engineering, University of Science and Technology of China (USTC)</b><span>2023 – 2026</span></div><div>CSC Scholar · Thesis: multi-agent AI decision support for PV-BESS feasibility</div>
<div class="r" style="margin-top:3px"><b>BSc Computer Science, Changzhou University</b><span>2019 – 2023</span></div><div>GPA 4.7 / 5.0</div>
<h2>SKILLS</h2><div class="skills">{skills}</div>
<h2>HONORS &amp; LANGUAGES</h2>
<div>China Scholarship Council (CSC) Scholarship · 3rd Prize, World Vocational College Skills Competition · Outstanding Student Leader, Changzhou University · Featured on CGTN, CCTV-1 and China Daily · 13 technical certificates</div>
<div style="margin-top:2px"><b>Languages:</b> English (fluent) · Chinese (HSK 4) · French (B1) · Amharic, Afaan Oromoo (native)</div>
</body></html>"""
h = out.replace(".pdf", ".html"); open(h,"w").write(doc)
subprocess.run(["google-chrome","--headless","--no-sandbox","--disable-gpu","--no-pdf-header-footer",f"--print-to-pdf={out}",h],check=True,capture_output=True)
os.remove(h)

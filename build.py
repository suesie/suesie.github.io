"""Regenerates index.html and publications.html.  Run:  python build.py
Edit the profile links, bio text, or PUBS below, then re-run."""

ICON = {
 "mail": '<svg viewBox="0 0 24 24"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm9 8.2L4.5 7.5v1.9L12 15l7.5-5.6V7.5L12 13.2z"/></svg>',
 "scholar": '<svg viewBox="0 0 24 24"><path d="M12 3 1 9l11 6 9-4.9V17h2V9L12 3zm-7 9.6V17c0 1.7 3.1 3 7 3s7-1.3 7-3v-4.4l-7 3.8-7-3.8z"/></svg>',
 "linkedin": '<svg viewBox="0 0 24 24"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4V21H3V9.75zm6.5 0h3.8v1.6h.1c.5-1 1.9-1.9 3.8-1.9 4 0 4.8 2.5 4.8 6V21h-4v-4.9c0-1.3 0-2.9-1.8-2.9s-2.1 1.4-2.1 2.8V21h-4V9.75z"/></svg>',
 "github": '<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-3.2 19.5c.5.1.7-.2.7-.5v-1.7c-2.8.6-3.4-1.3-3.4-1.3-.5-1.2-1.1-1.5-1.1-1.5-.9-.6.1-.6.1-.6 1 .1 1.5 1 1.5 1 .9 1.5 2.3 1.1 2.9.8.1-.6.3-1.1.6-1.3-2.2-.3-4.6-1.1-4.6-5a3.900 3.900 0 0 1 1-2.700c-.1-.300-.400-1.300.100-2.700 0 0 .800-.300 2.800 1a9.500 9.500 0 0 1 5 0c1.900-1.300 2.700-1 2.700-1 .600 1.400.200 2.400.100 2.700a3.900 3.900 0 0 1 1 2.700c0 3.900-2.300 4.700-4.600 5 .400.300.700.900.700 1.900V21c0 .300.200.600.700.500A10 10 0 0 0 12 2z"/></svg>',
}

# ---------------- profile ----------------
EMAIL    = "diyihu.hu@gmail.com"      # the address printed on the ProbePO paper
SCHOLAR  = "https://scholar.google.com/citations?user=XnXNygkAAAAJ&hl=en"
LINKEDIN = "https://www.linkedin.com/in/diyi-hu-2921b6139/"
GITHUB   = "https://github.com/suesie"
TAGLINE  = "Reinforcement learning for LLMs · post-training · agents"

def ext(url, text):
    return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'

def shell(title, current, body):
    nav = [("index.html", "Diyi Hu", "site-title"), ("publications.html", "Publications", "")]
    links = "".join(
        f'<a href="{h}" class="{c}{" current" if (h == current and not c) else ""}">{t}</a>' for h, t, c in nav)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="Diyi Hu — machine learning researcher working on reinforcement learning and post-training for large language models. Ph.D. from USC; formerly an Applied Scientist at AWS AI Labs.">
<meta name="author" content="Diyi Hu">
<meta property="og:title" content="{title}">
<meta property="og:type" content="website">
<meta property="og:image" content="images/diyi_hu.jpg">
<link rel="icon" type="image/png" href="images/favicon.png">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<header class="masthead"><nav>{links}</nav></header>
<div class="page">
<aside class="sidebar">
  <img class="avatar" src="images/diyi_hu.jpg" alt="Portrait of Diyi Hu" width="190" height="190">
  <h3>Diyi Hu</h3>
  <p class="tagline">{TAGLINE}</p>
  <ul>
    <li>{ICON["mail"]}<a href="mailto:{EMAIL}">Email</a></li>
    <li>{ICON["scholar"]}{ext(SCHOLAR, "Google Scholar")}</li>
    <li>{ICON["linkedin"]}{ext(LINKEDIN, "LinkedIn")}</li>
    <li>{ICON["github"]}{ext(GITHUB, "GitHub")}</li>
  </ul>
</aside>
<main>
{body}
</main>
</div>
<footer><div class="inner">
  <p>&copy; 2026 Diyi Hu. Hosted on GitHub Pages.</p>
</div></footer>
</body>
</html>
'''

# ---------------- publications ----------------
ME = "<b>Diyi Hu</b>"
PUBS = {
 "prime": dict(t="Scaling Robotic Problem Solving Agents through RL in Programmable Physical Worlds",
   a=f"Xiaowen Qiu*, Qinhong Zhou*, {ME}, Keyue Jiang, Zeyuan Yang, Yuncong Yang, Jiaben Chen, Hongxin Zhang, Chunru Lin, Aneesh Sathe, Yian Wang, Sunli Chen, David Held, Jiajun Wu, Thomas L. Griffiths, Yejin Choi, Wojciech Matusik, Joshua B. Tenenbaum, Hanqing Zeng, Chuang Gan",
   v="<b>arXiv preprint</b>, 2026",
   l=[("Paper", "https://arxiv.org/abs/2612.33800"), ("Project", "https://umass-embodied-agi.github.io/PRIME/")],
   d="PRIME lets a coding agent control a robot by writing Python over raw RGB-D input, trained with RL alone in 512 auto-generated environments, with no demonstrations or perception models. It lifts zero-shot success 1.8–5.6× on four held-out benchmarks and reaches 92% on a real xArm7, versus 28% for the base model."),
 "probepo": dict(t="ProbePO: Sparse Probes, Redistributed Credit for Critic-Free LLM Reinforcement Learning",
   a=f"{ME}, Ruizhong Qiu, Lin Qiu, Hanghang Tong, Hanqing Zeng",
   v="<b>Pre2Post @ NeurIPS 2026</b> — Workshop on Transitioning from Pre-Training to Post-Training",
   l=[("Paper", "https://arxiv.org/abs/2610.24515")],
   d="ProbePO casts credit assignment as budgeted measurement: it probes a few uncertain reasoning steps and redistributes GRPO's advantage across tokens, with no critic or process reward model. It beats GRPO on all 18 model–benchmark pairs and tops dense-probing VinePPO on every benchmark with 76% less training time."),
 "rvco": dict(t="Residual Visual Credit Optimization: Conserved Evidence Routing for Multimodal Reinforcement Learning",
   a=f"Lin Qiu, Yao Liu, {ME}, Hanqing Zeng, Onur Gungor, Chujie Chen, Jiayi Liu, Jianyu Wang, XueLin Zheng",
   v="<b>arXiv preprint</b>, 2026",
   l=[("Paper", "https://arxiv.org/abs/2610.04918")],
   d="RVCO measures how much each generated token depends on the image and routes a conserved credit budget accordingly, leaving rewards and rollouts untouched. It outperforms GRPO and VPPO across four model families and seven reasoning benchmarks."),
 "maple": dict(t="Dependency-Structured Generation with Masked Diffusion Language Models",
   a=f"Hanqing Zeng*, {ME}*, Donghong Cai*, Jiarui Feng, Yizhe Zhang, Yinglong Xia, Yangtian Zhang, Spilios Evmorfos, Jiayi Liu, Lizhu Zhang, Hongwei Wang, Hongyu Xiong, Yang Song, Xiangjun Fan, Yixin Chen, Fei Sha",
   v="<b>ICLR 2027</b> — International Conference on Learning Representations",
   l=[("Paper", "https://ilikevegetable.github.io/paper/Dependency-Structured-Generation.pdf")],
   d="MAPLE formalizes the regime between left-to-right autoregression and masked diffusion: a teacher-extracted dependency graph shapes the reveal order in training, under an exact ELBO whose minimizers recover the data distribution. It improves math-reasoning and code accuracy on LLaDA 2 and DreamReasoner while keeping fully parallel decoding."),
 "harp": dict(t="HARP-Bench: Benchmarking Robot Manipulation Around Active Humans",
   a=f"Qinhong Zhou*, Riley Zong*, Chunru Lin, {ME}, Shivraj Singh Bhatti, Hongxin Zhang, Lin Qiu, Hanqing Zeng, Chuang Gan",
   v="<b>CoRL 2026</b> — Conference on Robot Learning",
   l=[("Paper", "https://arxiv.org/abs/2611.11123"), ("Code", "https://github.com/UMass-Embodied-AGI/harp")],
   d="HARP-Bench makes active humans part of the manipulation task, with 37 tasks and 11,100 demonstrations across four human–robot conditions. The best current policy succeeds on only 19% of them, exposing a large gap for robots that share a workspace with people."),
 "mowst": dict(t="Mixture of Weak &amp; Strong Experts on Graphs",
   a=f"Hanqing Zeng*, Hanjia Lyu*, {ME}, Yinglong Xia, Jiebo Luo",
   v="<b>ICLR 2024</b> — International Conference on Learning Representations",
   l=[("Paper", "https://arxiv.org/abs/2311.05185"), ("Code", "https://github.com/facebookresearch/mowst-gnn")],
   d="Mowst pairs a lightweight MLP with a GNN and activates the GNN only where the MLP is unsure, at a cost similar to the GNN alone. Provably more expressive than a GCN alone, it improves four GNN backbones on six benchmarks with up to 2.4M nodes."),
 "tpheft": dict(t="Design and Experimental Evaluation of Algorithms for Optimizing the Throughput of Dispersed Computing",
   a=f"Xiangchen Zhao, {ME}, Bhaskar Krishnamachari",
   v="<b>JPDC 2024</b> — Journal of Parallel and Distributed Computing",
   l=[("Paper", "https://arxiv.org/abs/2112.13875")], d=""),
 "laurel": dict(t="Learning Practical Communication Strategies in Cooperative Multi-Agent Reinforcement Learning",
   a=f"{ME}, Chi Zhang, Viktor Prasanna, Bhaskar Krishnamachari",
   v="<b>ACML 2022 (Long Oral)</b> — Asian Conference on Machine Learning, PMLR 189:467–482",
   l=[("Paper", "https://proceedings.mlr.press/v189/hu23a.html"), ("arXiv", "https://arxiv.org/abs/2209.01288")],
   d="LAUREL teaches agents when to talk, what to send, and how to encode what they hear over lossy wireless channels, with a message encoder proven permutation-invariant and injective. It outperforms TarMAC and IC3Net in game performance, convergence speed, and communication efficiency."),
 "intcom": dict(t="Intelligent Communication over Realistic Wireless Networks in Multi-Agent Cooperative Games",
   a=f"{ME}, Chi Zhang, Viktor Prasanna, Bhaskar Krishnamachari",
   v="<b>AAMAS 2022</b> — International Conference on Autonomous Agents and Multiagent Systems",
   l=[("Paper", "https://anrg.usc.edu/www/papers/IntCom.pdf")], d=""),
 "cnn": dict(t="Fast and Accurate Streaming CNN Inference via Communication Compression on the Edge",
   a=f"{ME}, Bhaskar Krishnamachari",
   v="<b>IoTDI 2020</b> — ACM/IEEE International Conference on Internet-of-Things Design and Implementation",
   l=[("Paper", "https://anrg.usc.edu/www/papers/CNN_inferene_edge_compression.pdf")],
   d="Compresses the features exchanged between edge devices so distributed CNN inference stays fast without losing accuracy."),
 "sched": dict(t="Throughput Optimized Scheduler for Dispersed Computing Systems",
   a=f"{ME}, Bhaskar Krishnamachari",
   v="<b>MobileCloud 2019</b> — IEEE International Conference on Mobile Cloud Computing, Services, and Engineering",
   l=[("Paper", "https://anrg.usc.edu/www/papers/ThroughputSchedulerDipersed.pdf")], d=""),
}

def pub(k, desc=True):
    p = PUBS[k]
    links = " ".join(ext(u, f"[{n}]") for n, u in p["l"])
    d = f'<span class="pub-desc">{p["d"]}</span>' if (desc and p["d"]) else ""
    return (f'<li id="{k}"><span class="pub-title">{p["t"]}</span>'
            f'<span class="pub-authors">{p["a"]}</span>'
            f'<span class="pub-venue">{p["v"]}</span>'
            f'<span class="pub-links">{links}</span>{d}</li>')

def pubs(keys, desc=True):
    return "\n".join(pub(k, desc) for k in keys)

# ---------------- pages ----------------
index = f'''<h1>Diyi Hu <span class="zh" lang="zh-Hans">(胡迪一)</span></h1>

<p>I am a machine learning researcher working on reinforcement learning and post-training for large language models. I hold a Ph.D. in Electrical and Computer Engineering from {ext("https://www.usc.edu/", "University of Southern California")}, where I was advised by {ext("https://ceng.usc.edu/~bkrishna/", "Bhaskar Krishnamachari")}, and I spent nearly three years as an Applied Scientist at AWS AI Labs, working on LLM post-training and multimodal retrieval-augmented generation.</p>

<p>Over the past year, my work with collaborators at Meta, UMass Amherst, and UIUC has been accepted at <b>ICLR 2027</b>, <b>CoRL 2026</b>, and <b>Pre2Post @ NeurIPS 2026</b>.</p>

<p>My research focuses on how models learn from sparse, outcome-level feedback. I develop (1) <a href="#probepo">credit assignment methods for LLM reinforcement learning</a> that identify which reasoning steps earned the reward, in both text and <a href="#rvco">multimodal</a> settings; (2) <a href="#maple">non-autoregressive generation methods</a> based on masked diffusion language models; and (3) <a href="#prime">RL-trained agents that solve physical tasks by writing code</a>.</p>

<p>During my Ph.D., I worked on multi-agent reinforcement learning, designing <a href="#laurel">communication strategies for agents cooperating over unreliable wireless networks</a> (ACML 2022 Long Oral). I have also worked on <a href="#mowst">graph learning</a> (ICLR 2024) and efficient deep learning on edge devices.</p>

<p>I am broadly interested in machine learning and large language models, including reinforcement learning, post-training, agents, and continual pre-training. I always enjoy discussing research, so feel free to reach me by <a href="mailto:{EMAIL}">email</a>.</p>

<h2>News</h2>
<ul class="news">
  <li><span class="date">Dec 2026</span><span><a href="#maple">MAPLE</a>, our work on dependency-structured generation with masked diffusion language models, was accepted to <b>ICLR 2027</b>.</span></li>
  <li><span class="date">Dec 2026</span><span>New preprint: <a href="#prime">PRIME</a>, which scales robotic problem-solving agents with multi-turn RL across 512 procedurally generated environments, with collaborators at <b>UMass Amherst, MIT, Stanford, Princeton, CMU, UCL, and Meta</b>.</span></li>
  <li><span class="date">Nov 2026</span><span><a href="#harp">HARP-Bench</a> was presented at <b>CoRL 2026</b>.</span></li>
  <li><span class="date">Oct 2026</span><span><a href="#probepo">ProbePO</a>, on credit assignment for LLM reinforcement learning, was accepted to <b>Pre2Post @ NeurIPS 2026</b>.</span></li>
  <li><span class="date">Oct 2026</span><span>New preprint: <a href="#rvco">Residual Visual Credit Optimization</a>, which treats token-level credit in multimodal RL as a conserved routing problem, with collaborators at Meta Superintelligence Labs.</span></li>
</ul>

<h2>Selected Publications</h2>
<p class="note">* indicates equal contribution.</p>
<ol class="pubs">
{pubs(["maple", "probepo", "prime", "rvco", "harp", "mowst", "laurel"])}
</ol>
<p class="more"><a href="publications.html">Full publication list &rarr;</a></p>

<h2>Experience</h2>
<ul class="items">
  <li><b>Independent AI Researcher</b> <span class="when">Jan 2026 – present</span>
    <span class="sub">LLM post-training, reinforcement learning, and agentic systems, with collaborators at Meta, UMass Amherst, and UIUC.</span></li>
  <li><b>AWS AI Labs</b> — Applied Scientist <span class="when">Jan 2023 – Nov 2025</span>
    <span class="sub">LLM post-training and multimodal retrieval-augmented generation.</span></li>
  <li><b>Amazon Web Services</b> — Applied Scientist Intern <span class="when">Summers 2020 and 2021</span>
    <span class="sub">Proposed and implemented new reinforcement learning algorithms for AWS DeepRacer, {ext("https://aws.amazon.com/blogs/machine-learning/using-the-aws-deepracer-new-soft-actor-critic-algorithm-with-continuous-action-spaces/", "later launched in the product")}. Diagnosed and fixed training-pipeline issues in multi-car racing, cutting crashes by about 10%.</span></li>
  <li><b>University of Southern California</b> — Graduate Research Assistant <span class="when">2016 – 2023</span>
    <span class="sub">Multi-agent reinforcement learning over wireless networks, edge inference, and dispersed computing.</span></li>
</ul>

<h2>Education</h2>
<ul class="items">
  <li><b>Ph.D., Electrical and Computer Engineering</b> — University of Southern California <span class="when">2023</span>
    <span class="sub">Dissertation: <em>Enhancing Collaboration on the Edge: Communication, Scheduling and Learning</em></span></li>
  <li><b>B.Eng., Telecommunications Engineering</b> — Beijing University of Posts and Telecommunications <span class="when">2016</span>
    <span class="sub">Major GPA 90.22/100; rank 2/345.</span></li>
</ul>

<h2>Service</h2>
<p>Reviewer for NeurIPS, ICLR, TMLR, IJCAI, and IEEE BigData.</p>
'''

pubs_page = f'''<h1>Publications</h1>
<p class="note">* indicates equal contribution. Also available on {ext(SCHOLAR, "Google Scholar")}.</p>

<h2>2026 – 2027</h2>
<ol class="pubs">
{pubs(["maple", "probepo", "prime", "harp", "rvco"], False)}
</ol>

<h2>2019 – 2024</h2>
<ol class="pubs">
{pubs(["tpheft", "mowst", "laurel", "intcom", "cnn", "sched"], False)}
</ol>

<h2>Dissertation</h2>
<ol class="pubs">
<li><span class="pub-title">Enhancing Collaboration on the Edge: Communication, Scheduling and Learning</span>
<span class="pub-authors">{ME}</span>
<span class="pub-venue"><b>Ph.D. dissertation</b>, University of Southern California, 2023</span></li>
</ol>
'''

open("index.html", "w", encoding="utf-8").write(shell("Diyi Hu", "index.html", index))
open("publications.html", "w", encoding="utf-8").write(shell("Publications — Diyi Hu", "publications.html", pubs_page))
print("built")

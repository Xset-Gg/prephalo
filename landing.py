"""Premium dark landing page for the existing Streamlit interview application."""

import streamlit as st
import streamlit.components.v1 as components


LANDING_HTML = r"""
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>InterviewPilot</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Geist:wght@300;400;500;600;700;800&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg:#05050a; --bg2:#09090f; --card:rgba(255,255,255,.03); --card2:rgba(255,255,255,.055);
      --line:rgba(255,255,255,.08); --line2:rgba(255,255,255,.14);
      --text:#f4f4f6; --muted:#9b9bab; --dim:#62627a;
      --violet:#8b5cf6; --indigo:#6366f1; --cyan:#22d3ee;
      --grad:linear-gradient(120deg,#c4b5fd 0%,#818cf8 40%,#22d3ee 100%);
      --btn:linear-gradient(135deg,#8b5cf6 0%,#6366f1 55%,#4f46e5 100%);
    }
    * { box-sizing:border-box; }
    html { scroll-behavior:smooth; }
    body { margin:0; font-family:"Geist",Inter,system-ui,sans-serif; color:var(--text); background:var(--bg); -webkit-font-smoothing:antialiased; overflow-x:hidden; }
    a { color:inherit; text-decoration:none; }
    button { font:inherit; }
    .serif { font-family:"Instrument Serif",Georgia,serif; font-style:italic; font-weight:400; letter-spacing:-.01em; }
    .grad { background:var(--grad); -webkit-background-clip:text; background-clip:text; color:transparent; }
    .container { width:min(1180px, calc(100% - 48px)); margin-inline:auto; position:relative; }

    /* NAV */
    .nav { height:74px; position:sticky; top:0; z-index:50; background:rgba(5,5,10,.6); backdrop-filter:blur(18px) saturate(140%); border-bottom:1px solid var(--line); }
    .nav-inner { height:100%; display:grid; grid-template-columns:1fr auto 1fr; align-items:center; }
    .brand { display:inline-flex; align-items:center; gap:11px; font-size:16px; font-weight:600; letter-spacing:-.3px; }
    .brand-mark { width:34px; height:34px; border-radius:10px; background:var(--btn); display:grid; place-items:center;
      box-shadow:0 0 0 1px rgba(255,255,255,.15) inset, 0 8px 26px rgba(139,92,246,.45); }
    .brand-mark svg { width:19px; height:19px; }
    .nav-links { display:flex; align-items:center; gap:4px; padding:5px; border:1px solid var(--line); border-radius:999px; background:rgba(255,255,255,.025); font-size:13.5px; color:var(--muted); }
    .nav-links a { padding:8px 15px; border-radius:999px; transition:.2s ease; }
    .nav-links a:hover { color:var(--text); background:rgba(255,255,255,.06); }
    .nav-action { justify-self:end; display:flex; align-items:center; gap:8px; }
    .btn { position:relative; min-height:46px; border-radius:12px; display:inline-flex; align-items:center; justify-content:center; gap:9px; padding:0 20px;
      border:1px solid transparent; font-weight:600; font-size:14px; cursor:pointer; color:var(--text);
      transition:transform .2s ease, box-shadow .25s ease, background .2s ease, border-color .2s ease; }
    .btn:hover { transform:translateY(-2px); }
    .btn-primary { background:var(--btn); box-shadow:0 0 0 1px rgba(255,255,255,.18) inset, 0 10px 30px -6px rgba(139,92,246,.6); }
    .btn-primary:hover { box-shadow:0 0 0 1px rgba(255,255,255,.25) inset, 0 16px 44px -6px rgba(139,92,246,.85); }
    .btn-secondary { background:rgba(255,255,255,.04); border-color:var(--line2); }
    .btn-secondary:hover { background:rgba(255,255,255,.08); border-color:rgba(255,255,255,.22); }
    .btn .arrow { transition:transform .2s ease; }
    .btn:hover .arrow { transform:translateX(3px); }
    .menu-button { display:none; width:44px; height:44px; border:1px solid var(--line2); border-radius:12px; background:rgba(255,255,255,.04); align-items:center; justify-content:center; cursor:pointer; }

    /* HERO */
    .hero { position:relative; overflow:hidden; }
    .orb { position:absolute; border-radius:50%; pointer-events:none; will-change:transform; }
    .orb.a { width:620px; height:620px; left:-180px; top:-220px; background:radial-gradient(circle,rgba(139,92,246,.55),transparent 65%); animation:drift 18s ease-in-out infinite; }
    .orb.b { width:560px; height:560px; right:-160px; top:40px; background:radial-gradient(circle,rgba(34,211,238,.32),transparent 65%); animation:drift 22s ease-in-out infinite reverse; }
    .orb.c { width:500px; height:500px; left:35%; top:420px; background:radial-gradient(circle,rgba(99,102,241,.35),transparent 65%); animation:drift 26s ease-in-out infinite; }
    @keyframes drift { 0%,100% { transform:translate(0,0) scale(1); } 50% { transform:translate(40px,30px) scale(1.08); } }
    .grid-bg { position:absolute; inset:0; pointer-events:none;
      background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);
      background-size:64px 64px; mask-image:radial-gradient(ellipse 70% 60% at 50% 30%,#000 30%,transparent 75%); -webkit-mask-image:radial-gradient(ellipse 70% 60% at 50% 30%,#000 30%,transparent 75%); }
    .hero-inner { min-height:760px; display:flex; flex-direction:column; align-items:center; text-align:center; padding-top:96px; padding-bottom:60px; }
    .badge { display:inline-flex; align-items:center; gap:10px; height:34px; padding:0 14px 0 6px; border:1px solid var(--line2); border-radius:999px;
      background:rgba(255,255,255,.04); color:#d4d4dd; font-size:12.5px; font-weight:500; }
    .badge b { display:inline-flex; align-items:center; height:22px; padding:0 9px; border-radius:999px; background:var(--btn); color:#fff; font-size:11px; font-weight:600; }
    h1 { margin:28px 0 24px; max-width:960px; font-size:84px; line-height:.98; letter-spacing:-4px; font-weight:600; }
    h1 .serif { font-size:1.08em; letter-spacing:-2px; }
    .hero-copy { max-width:640px; margin:0; color:var(--muted); font-size:18.5px; line-height:1.7; font-weight:400; }
    .hero-actions { display:flex; gap:12px; margin-top:36px; }
    .hero-actions .btn { min-height:52px; padding:0 26px; font-size:15px; }
    .support { display:flex; gap:22px; margin:22px 0 0; color:var(--dim); font-size:13px; }
    .support span { display:inline-flex; align-items:center; gap:7px; }
    .support i { width:5px; height:5px; border-radius:50%; background:var(--cyan); box-shadow:0 0 10px var(--cyan); }

    /* PRODUCT PREVIEW */
    .mock-shell { position:relative; width:min(1020px,100%); margin-top:72px; perspective:1600px; }
    .mock-glow { position:absolute; inset:-2px; border-radius:22px; background:linear-gradient(135deg,rgba(167,139,250,.7),rgba(34,211,238,.35) 50%,rgba(99,102,241,.6)); filter:blur(28px); opacity:.45; }
    .browser { position:relative; border-radius:20px; padding:1px; background:linear-gradient(160deg,rgba(255,255,255,.22),rgba(255,255,255,.04) 40%,rgba(255,255,255,.1)); transform:rotateX(8deg); transform-origin:top center; transition:transform .8s cubic-bezier(.2,.8,.2,1); }
    .mock-shell.visible .browser { transform:rotateX(0); }
    .browser-in { border-radius:19px; background:#0b0b13; overflow:hidden; }
    .browser-bar { height:50px; border-bottom:1px solid var(--line); display:flex; align-items:center; justify-content:space-between; padding:0 18px; background:rgba(255,255,255,.02); }
    .browser-title { display:flex; align-items:center; gap:14px; font-size:12.5px; font-weight:500; color:var(--muted); }
    .window-dots { display:flex; gap:6px; }
    .window-dots i { width:10px; height:10px; border-radius:50%; background:rgba(255,255,255,.12); }
    .timer { display:flex; align-items:center; gap:8px; color:#fca5a5; font-size:11.5px; font-weight:600; background:rgba(239,68,68,.1); border:1px solid rgba(239,68,68,.25); border-radius:999px; padding:5px 11px; }
    .timer i { width:7px; height:7px; border-radius:50%; background:#ef4444; animation:blink 1.4s infinite; }
    @keyframes blink { 50% { opacity:.3; } }
    .session { display:grid; grid-template-columns:1.35fr 1fr; gap:14px; padding:16px; }
    .video-panel { height:330px; border-radius:14px; border:1px solid var(--line); position:relative; overflow:hidden; }
    .video-panel.ai { background:radial-gradient(circle at 50% 40%,rgba(139,92,246,.35),transparent 60%),linear-gradient(160deg,#141428,#0a0a14); }
    .ring { position:absolute; left:50%; top:46%; width:150px; height:150px; transform:translate(-50%,-50%); border-radius:50%;
      background:conic-gradient(from 0deg,#a78bfa,#22d3ee,#6366f1,#a78bfa); animation:spin 6s linear infinite; padding:3px; }
    .ring::before { content:""; position:absolute; inset:-14px; border-radius:50%; border:1px solid rgba(167,139,250,.25); animation:pulse-ring 2.4s ease-out infinite; }
    .ring::after { content:""; position:absolute; inset:-30px; border-radius:50%; border:1px solid rgba(34,211,238,.15); animation:pulse-ring 2.4s ease-out .8s infinite; }
    @keyframes spin { to { transform:translate(-50%,-50%) rotate(360deg); } }
    @keyframes pulse-ring { 0% { transform:scale(.9); opacity:1; } 100% { transform:scale(1.25); opacity:0; } }
    .ring-in { width:100%; height:100%; border-radius:50%; background:radial-gradient(circle at 50% 35%,#2a2350,#100f1f 70%); display:grid; place-items:center; animation:spin 6s linear infinite reverse; }
    .ring-in span { font-family:"Instrument Serif",serif; font-style:italic; font-size:58px; background:var(--grad); -webkit-background-clip:text; background-clip:text; color:transparent; }
    .wave { position:absolute; left:50%; bottom:58px; transform:translateX(-50%); display:flex; gap:4px; align-items:center; height:30px; }
    .wave i { width:3px; border-radius:3px; background:linear-gradient(#c4b5fd,#22d3ee); animation:wave 1.1s ease-in-out infinite; }
    .wave i:nth-child(1){height:8px;animation-delay:0s}.wave i:nth-child(2){height:18px;animation-delay:.1s}.wave i:nth-child(3){height:26px;animation-delay:.2s}
    .wave i:nth-child(4){height:14px;animation-delay:.3s}.wave i:nth-child(5){height:22px;animation-delay:.4s}.wave i:nth-child(6){height:10px;animation-delay:.5s}
    .wave i:nth-child(7){height:20px;animation-delay:.6s}.wave i:nth-child(8){height:12px;animation-delay:.7s}
    @keyframes wave { 0%,100% { transform:scaleY(.4); } 50% { transform:scaleY(1); } }
    .video-label { position:absolute; left:12px; bottom:12px; z-index:3; display:flex; align-items:center; gap:7px; color:#e4e4ea; font-size:11px; font-weight:500;
      background:rgba(0,0,0,.45); border:1px solid var(--line); border-radius:8px; padding:6px 10px; }
    .video-label i { width:6px; height:6px; border-radius:50%; background:#22c55e; box-shadow:0 0 8px #22c55e; }
    .side { display:flex; flex-direction:column; gap:14px; }
    .candidate-view { height:158px; background:linear-gradient(160deg,#1a1a26,#0e0e16); }
    .candidate-view::before { content:""; position:absolute; width:52px; height:52px; border-radius:50%; background:#2a2a3a; left:50%; top:34px; transform:translateX(-50%); }
    .candidate-view::after { content:""; position:absolute; width:130px; height:90px; border-radius:50% 50% 0 0; background:#22222f; left:50%; bottom:-40px; transform:translateX(-50%); }
    .question-card { flex:1; border:1px solid var(--line); border-radius:14px; padding:16px; background:rgba(255,255,255,.025); text-align:left; }
    .question-card small { font-size:10.5px; font-weight:600; letter-spacing:.12em; color:#a5b4fc; }
    .question-card p { margin:10px 0 0; font-size:15px; line-height:1.5; color:#ececf1; }
    .question-card .bar { margin-top:16px; height:4px; border-radius:4px; background:rgba(255,255,255,.07); overflow:hidden; }
    .question-card .bar i { display:block; width:66%; height:100%; background:var(--grad); }
    .score-float { position:absolute; right:-34px; bottom:-34px; width:200px; border-radius:16px; padding:16px; text-align:left;
      background:rgba(16,16,28,.96); border:1px solid var(--line2); box-shadow:0 24px 60px rgba(0,0,0,.6), 0 0 40px -10px rgba(139,92,246,.6); animation:float 6s ease-in-out infinite; }
    .score-float small { color:var(--muted); font-size:11px; font-weight:500; }
    .score-float strong { display:block; margin-top:6px; font-size:30px; font-weight:600; letter-spacing:-1px; }
    .score-float strong em { font-style:normal; font-size:14px; color:var(--dim); }
    .score-float .up { display:inline-block; margin-top:6px; font-size:11px; color:#4ade80; }
    .fit-float { position:absolute; left:-30px; top:120px; border-radius:14px; padding:12px 14px; display:flex; align-items:center; gap:10px; text-align:left;
      background:rgba(16,16,28,.96); border:1px solid var(--line2); box-shadow:0 20px 50px rgba(0,0,0,.5); animation:float 7s ease-in-out 1s infinite; }
    .fit-float .dot { width:34px; height:34px; border-radius:10px; display:grid; place-items:center; background:rgba(34,211,238,.12); color:var(--cyan); }
    .fit-float b { display:block; font-size:13px; font-weight:600; } .fit-float span { font-size:11px; color:var(--muted); }
    @keyframes float { 0%,100% { transform:translateY(0); } 50% { transform:translateY(-10px); } }

    /* VALUE STRIP */
    .value-strip { border-top:1px solid var(--line); border-bottom:1px solid var(--line); background:rgba(255,255,255,.015); }
    .values { min-height:92px; display:grid; grid-template-columns:repeat(4,1fr); align-items:center; }
    .value { display:flex; align-items:center; justify-content:center; gap:11px; min-height:38px; border-right:1px solid var(--line); font-size:14px; font-weight:500; color:#d4d4dd; }
    .value:last-child { border-right:0; }
    .value svg { width:18px; height:18px; color:#a5b4fc; }

    /* SECTIONS */
    section { scroll-margin-top:76px; }
    .section { position:relative; padding:130px 0; }
    .eyebrow { display:inline-flex; align-items:center; gap:8px; margin-bottom:18px; color:#a5b4fc; font-size:12px; font-weight:600; letter-spacing:.16em; text-transform:uppercase; }
    .eyebrow::before { content:""; width:18px; height:1px; background:linear-gradient(90deg,transparent,#a5b4fc); }
    .section-head { max-width:760px; margin:0 auto 64px; text-align:center; }
    .section-head h2 { margin:0 0 18px; font-size:54px; line-height:1.04; letter-spacing:-2.4px; font-weight:600; }
    .section-head p { margin:0; color:var(--muted); font-size:17px; line-height:1.7; }
    .problem-grid, .feature-grid { display:grid; grid-template-columns:repeat(3,1fr); gap:16px; }
    .card { position:relative; border-radius:20px; padding:1px; background:linear-gradient(160deg,rgba(255,255,255,.12),rgba(255,255,255,.03) 50%); transition:transform .3s ease; }
    .card-in { height:100%; border-radius:19px; padding:30px; background:linear-gradient(180deg,#0e0e18,#0a0a12); overflow:hidden; position:relative; }
    .card-in::before { content:""; position:absolute; width:260px; height:260px; right:-120px; top:-120px; border-radius:50%; background:radial-gradient(circle,rgba(139,92,246,.22),transparent 70%); opacity:0; transition:opacity .4s ease; }
    .card:hover { transform:translateY(-6px); background:linear-gradient(160deg,rgba(167,139,250,.55),rgba(34,211,238,.2) 50%,rgba(255,255,255,.04)); }
    .card:hover .card-in::before { opacity:1; }
    .icon-box { position:relative; width:46px; height:46px; border-radius:13px; display:grid; place-items:center; margin-bottom:26px; color:#c4b5fd;
      background:linear-gradient(160deg,rgba(139,92,246,.22),rgba(99,102,241,.06)); border:1px solid rgba(167,139,250,.25); box-shadow:0 0 24px -6px rgba(139,92,246,.6); }
    .icon-box svg { width:21px; height:21px; }
    .card h3 { position:relative; margin:0 0 10px; font-size:19px; font-weight:600; letter-spacing:-.4px; }
    .card p { position:relative; margin:0; color:var(--muted); line-height:1.7; font-size:14.5px; }

    /* PROCESS */
    .process { position:relative; display:grid; grid-template-columns:repeat(3,1fr); gap:22px; }
    .process::before { content:""; position:absolute; height:1px; left:16.66%; right:16.66%; top:40px; background:linear-gradient(90deg,transparent,rgba(167,139,250,.5),rgba(34,211,238,.5),transparent); }
    .step { position:relative; z-index:2; }
    .step-num { width:80px; height:80px; margin:0 auto 26px; border-radius:50%; display:grid; place-items:center; background:#0b0b13; border:1px solid var(--line2); box-shadow:0 0 0 10px var(--bg), 0 0 40px -8px rgba(139,92,246,.7); }
    .step-num strong { font-family:"Instrument Serif",serif; font-style:italic; font-weight:400; font-size:30px; background:var(--grad); -webkit-background-clip:text; background-clip:text; color:transparent; }
    .step-copy { text-align:center; min-height:150px; }
    .step-copy small { color:#a5b4fc; font-size:11px; font-weight:600; letter-spacing:.14em; }
    .step-copy h3 { margin:10px 0 10px; font-size:21px; font-weight:600; letter-spacing:-.4px; }
    .step-copy p { margin:0; color:var(--muted); font-size:14.5px; line-height:1.68; }
    .step-visual { height:240px; border:1px solid var(--line); border-radius:18px; background:linear-gradient(180deg,#0e0e18,#09090f); padding:18px; box-shadow:0 30px 60px -30px rgba(0,0,0,.8); }
    .upload-ui { height:100%; border:1.5px dashed rgba(167,139,250,.35); border-radius:12px; background:rgba(139,92,246,.04); display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; }
    .pdf-icon { width:52px; height:60px; border-radius:10px; display:grid; place-items:center; color:#c4b5fd; background:rgba(139,92,246,.12); border:1px solid rgba(167,139,250,.3); box-shadow:0 0 30px -6px rgba(139,92,246,.6); }
    .upload-ui strong { margin-top:14px; font-size:13px; font-weight:600; }
    .upload-ui span { margin-top:5px; color:var(--dim); font-size:11px; }
    .upload-success { margin-top:12px; color:#4ade80; background:rgba(34,197,94,.1); border:1px solid rgba(34,197,94,.25); border-radius:999px; padding:5px 11px; font-size:10.5px; font-weight:600; }
    .compact-interview { height:100%; display:flex; flex-direction:column; }
    .compact-head { height:32px; display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid var(--line); color:var(--muted); font-size:11px; }
    .compact-body { flex:1; display:grid; grid-template-columns:96px 1fr; gap:12px; padding-top:12px; }
    .compact-avatar { border-radius:10px; position:relative; background:radial-gradient(circle at 50% 40%,rgba(139,92,246,.45),transparent 65%),#11111d; border:1px solid var(--line); }
    .compact-avatar::after { content:""; position:absolute; width:40px; height:40px; border-radius:50%; left:50%; top:50%; transform:translate(-50%,-60%); background:conic-gradient(#a78bfa,#22d3ee,#6366f1,#a78bfa); box-shadow:0 0 24px rgba(139,92,246,.7); }
    .compact-question { border:1px solid var(--line); border-radius:10px; padding:12px; font-size:11.5px; line-height:1.55; color:#d4d4dd; background:rgba(255,255,255,.02); }
    .compact-question b { display:block; color:#a5b4fc; margin-bottom:6px; font-size:10px; letter-spacing:.1em; font-weight:600; }
    .mini-score-head { display:flex; align-items:center; justify-content:space-between; border-bottom:1px solid var(--line); padding-bottom:12px; }
    .mini-score-head strong { font-size:12px; font-weight:600; }
    .ring-sm { --p:85; width:56px; height:56px; border-radius:50%; display:grid; place-items:center; background:conic-gradient(#a78bfa 0%,#22d3ee calc(var(--p)*1%),rgba(255,255,255,.07) 0); box-shadow:0 0 24px -4px rgba(139,92,246,.6); }
    .ring-sm span { width:44px; height:44px; border-radius:50%; background:#0d0d17; display:grid; place-items:center; font-size:13px; font-weight:600; }
    .mini-row { display:grid; grid-template-columns:1fr 1fr; gap:8px; margin-top:12px; }
    .mini-box { border:1px solid var(--line); border-radius:10px; padding:10px; font-size:10.5px; line-height:1.55; color:var(--muted); background:rgba(255,255,255,.02); }
    .mini-box b { display:block; color:var(--text); font-size:11px; font-weight:600; margin-bottom:5px; }

    /* SCORECARD SECTION */
    .score-layout { display:grid; grid-template-columns:.85fr 1.15fr; gap:80px; align-items:center; }
    .score-copy h2 { margin:0 0 20px; font-size:52px; line-height:1.04; letter-spacing:-2.3px; font-weight:600; }
    .score-copy > p { color:var(--muted); line-height:1.75; font-size:16.5px; }
    .check-list { list-style:none; padding:0; margin:28px 0 34px; }
    .check-list li { display:flex; align-items:center; gap:12px; margin:14px 0; font-size:15px; color:#e4e4ea; }
    .check { width:22px; height:22px; border-radius:50%; display:grid; place-items:center; font-size:11px; color:#fff; background:var(--btn); box-shadow:0 0 16px -2px rgba(139,92,246,.7); }
    .dashboard-wrap { position:relative; }
    .dashboard-wrap::before { content:""; position:absolute; inset:10% 5%; background:radial-gradient(circle,rgba(139,92,246,.4),transparent 70%); filter:blur(50px); }
    .dashboard-card { position:relative; border-radius:22px; padding:22px; background:rgba(12,12,20,.96); border:1px solid var(--line2); box-shadow:0 40px 80px -30px rgba(0,0,0,.9); }
    .demo-label { display:inline-flex; margin-bottom:14px; padding:5px 10px; border-radius:999px; background:rgba(139,92,246,.12); border:1px solid rgba(167,139,250,.25); color:#c4b5fd; font-size:10px; font-weight:600; letter-spacing:.1em; }
    .dashboard-head { display:flex; align-items:center; justify-content:space-between; border-bottom:1px solid var(--line); padding:2px 0 18px; }
    .dashboard-head h3 { margin:0; font-size:19px; font-weight:600; }
    .dashboard-head p { margin:4px 0 0; font-size:12px; color:var(--dim); }
    .ring-lg { --p:85; width:76px; height:76px; border-radius:50%; display:grid; place-items:center; background:conic-gradient(#a78bfa 0%,#22d3ee calc(var(--p)*1%),rgba(255,255,255,.07) 0); box-shadow:0 0 34px -4px rgba(139,92,246,.7); }
    .ring-lg span { width:62px; height:62px; border-radius:50%; background:#0d0d17; display:grid; place-items:center; font-size:20px; font-weight:600; }
    .metrics { display:grid; grid-template-columns:repeat(3,1fr); gap:10px; margin:16px 0; }
    .metric { border:1px solid var(--line); border-radius:12px; padding:13px; background:rgba(255,255,255,.02); }
    .metric span { display:block; color:var(--muted); font-size:11px; }
    .metric strong { display:block; margin-top:6px; font-size:17px; font-weight:600; }
    .metric .track { margin-top:9px; height:4px; border-radius:4px; background:rgba(255,255,255,.07); overflow:hidden; }
    .metric .track i { display:block; height:100%; background:var(--grad); border-radius:4px; }
    .answer-feedback { border:1px solid var(--line); border-radius:12px; padding:15px; background:rgba(255,255,255,.02); }
    .answer-feedback h4, .recommendation h4, .skills h4 { margin:0 0 8px; font-size:12px; font-weight:600; color:var(--text); }
    .answer-feedback b { display:block; font-size:12px; margin-bottom:6px; color:#c4b5fd; font-weight:500; }
    .answer-feedback p { margin:0; color:var(--muted); font-size:12px; line-height:1.6; }
    .lower-grid { display:grid; grid-template-columns:.8fr 1.2fr; gap:10px; margin-top:10px; }
    .skills { border:1px solid var(--line); border-radius:12px; padding:15px; background:rgba(255,255,255,.02); }
    .tags { display:flex; flex-wrap:wrap; gap:6px; }
    .tags span { border-radius:999px; padding:5px 10px; font-size:10.5px; font-weight:500; color:#c4b5fd; background:rgba(139,92,246,.1); border:1px solid rgba(167,139,250,.22); }
    .recommendation { border-radius:12px; padding:15px; background:linear-gradient(140deg,rgba(139,92,246,.16),rgba(34,211,238,.06)); border:1px solid rgba(167,139,250,.3); }
    .recommendation strong { display:block; font-size:12.5px; font-weight:600; }
    .recommendation p { margin:6px 0 0; color:var(--muted); font-size:11px; line-height:1.55; }

    /* COMPARISON */
    .comparison-grid { display:grid; grid-template-columns:1fr 1fr; gap:16px; max-width:940px; margin:0 auto; }
    .comparison { border-radius:20px; padding:32px; border:1px solid var(--line); background:rgba(255,255,255,.02); }
    .comparison.ai { position:relative; border-color:rgba(167,139,250,.4); background:linear-gradient(160deg,rgba(139,92,246,.12),rgba(10,10,18,.9) 60%); box-shadow:0 0 60px -20px rgba(139,92,246,.6); }
    .comparison h3 { margin:0 0 20px; font-size:18px; font-weight:600; }
    .comparison.traditional h3 { color:var(--muted); }
    .comparison ul { list-style:none; margin:0; padding:0; }
    .comparison li { display:flex; align-items:center; gap:12px; padding:12px 0; border-bottom:1px solid var(--line); color:var(--dim); font-size:14.5px; }
    .comparison li:last-child { border-bottom:0; }
    .comparison.ai li { color:#e4e4ea; }
    .comparison li::before { content:"\2715"; width:20px; height:20px; border-radius:50%; flex:none; display:grid; place-items:center; font-size:9px; color:var(--dim); border:1px solid var(--line2); }
    .comparison.ai li::before { content:"\2713"; color:#fff; border:0; background:var(--btn); box-shadow:0 0 14px -2px rgba(139,92,246,.8); }

    /* CTA */
    .final-cta { padding:60px 0 120px; }
    .cta-box { position:relative; overflow:hidden; border-radius:28px; min-height:400px; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; padding:64px 24px;
      background:radial-gradient(ellipse 80% 90% at 50% 120%,rgba(139,92,246,.55),transparent 60%),radial-gradient(ellipse 50% 60% at 90% -10%,rgba(34,211,238,.25),transparent 60%),#0b0b14; border:1px solid var(--line2); }
    .cta-box .grid-bg { mask-image:radial-gradient(ellipse 60% 70% at 50% 100%,#000 20%,transparent 75%); -webkit-mask-image:radial-gradient(ellipse 60% 70% at 50% 100%,#000 20%,transparent 75%); }
    .cta-box h2 { position:relative; margin:0 0 18px; max-width:820px; font-size:60px; line-height:1.02; letter-spacing:-2.6px; font-weight:600; }
    .cta-box p { position:relative; margin:0 0 30px; max-width:600px; color:#c4c4d0; font-size:17px; line-height:1.7; }
    .cta-box .btn { position:relative; min-height:54px; padding:0 30px; font-size:15px; background:#fff; color:#0b0b14; box-shadow:0 0 0 1px rgba(255,255,255,.4), 0 20px 50px -10px rgba(139,92,246,.9); }
    .cta-support { position:relative; margin:18px 0 0; color:var(--dim); font-size:12.5px; }

    /* FOOTER */
    footer { border-top:1px solid var(--line); }
    .footer-main { min-height:140px; display:flex; align-items:center; justify-content:space-between; }
    .footer-brand p { margin:10px 0 0; color:var(--dim); font-size:13px; }
    .footer-links { display:flex; gap:28px; color:var(--muted); font-size:13.5px; }
    .footer-links a:hover, .footer-links button:hover { color:var(--text); }
    .footer-bottom { height:60px; border-top:1px solid var(--line); display:flex; align-items:center; color:var(--dim); font-size:12px; }

    /* ===== EXTRA ANIMATIONS ===== */
    .grad { background-size:200% auto; animation:shimmer 4s linear infinite; }
    @keyframes shimmer { to { background-position:200% center; } }
    .brand-mark { animation:glowPulse 3s ease-in-out infinite; }
    @keyframes glowPulse { 50% { box-shadow:0 0 0 1px rgba(255,255,255,.25) inset, 0 8px 40px rgba(139,92,246,.9), 0 0 60px rgba(34,211,238,.35); } }
    .btn-primary { overflow:hidden; }
    .btn-primary::after { content:""; position:absolute; top:0; left:0; width:40%; height:100%; pointer-events:none; will-change:transform;
      background:linear-gradient(100deg,transparent,rgba(255,255,255,.4),transparent); animation:sweep 3.2s ease-in-out infinite; }
    @keyframes sweep { 0% { transform:translateX(-150%) skewX(-20deg); } 60%,100% { transform:translateX(350%) skewX(-20deg); } }
    .btn:active { transform:scale(.97); }
        @keyframes gridMove { to { background-position:64px 64px, 64px 64px; } }
    .badge b { animation:glowPulse 2.5s ease-in-out infinite; }
    .hero-inner > .reveal:nth-child(1) { transition-delay:.05s; } .hero-inner > .reveal:nth-child(2) { transition-delay:.18s; }
    .hero-inner > .reveal:nth-child(3) { transition-delay:.3s; } .hero-inner > .reveal:nth-child(4) { transition-delay:.42s; }
    .hero-inner > .reveal:nth-child(5) { transition-delay:.54s; } .hero-inner > .reveal:nth-child(6) { transition-delay:.7s; }
    .problem-grid .card:nth-child(2), .feature-grid .card:nth-child(2), .process .step:nth-child(2) { transition-delay:.12s; }
    .problem-grid .card:nth-child(3), .feature-grid .card:nth-child(3), .process .step:nth-child(3) { transition-delay:.24s; }
    .feature-grid .card:nth-child(5) { transition-delay:.12s; } .feature-grid .card:nth-child(6) { transition-delay:.24s; }
    .icon-box { transition:transform .4s cubic-bezier(.2,.9,.3,1.4); }
    .card:hover .icon-box { transform:rotate(-8deg) scale(1.12); }
        .question-card .bar i { animation:barFill 4s ease-in-out infinite; }
    @keyframes barFill { 0% { width:10%; } 70%,100% { width:85%; } }
    @property --p { syntax:'<number>'; inherits:true; initial-value:0; }
    .ring-sm, .ring-lg { animation:ringFill 2s cubic-bezier(.2,.8,.2,1) both; }
    @keyframes ringFill { from { --p:0; } }
    .metric .track i { animation:grow 1.6s cubic-bezier(.2,.8,.2,1) both; transform-origin:left; }
    @keyframes grow { from { transform:scaleX(0); } }
    .tags span { animation:tagPop .5s cubic-bezier(.2,.9,.3,1.3) both; }
    .tags span:nth-child(2) { animation-delay:.15s; } .tags span:nth-child(3) { animation-delay:.3s; }
    @keyframes tagPop { from { opacity:0; transform:scale(.6); } }
    .upload-success { animation:tagPop .6s 1s both; }
    .pdf-icon { animation:float 4s ease-in-out infinite; }
    .compact-avatar::after { animation:spinC 4s linear infinite; }
    @keyframes spinC { to { transform:translate(-50%,-60%) rotate(360deg); } }
        @keyframes aiGlow { 50% { box-shadow:0 0 90px -10px rgba(139,92,246,.85); } }
    .cta-box::before { content:""; position:absolute; inset:-50%; will-change:transform; background:conic-gradient(from 0deg,transparent,rgba(139,92,246,.25),transparent 30%); animation:spinCta 10s linear infinite; }
    @keyframes spinCta { to { transform:rotate(360deg); } }
    .value svg { animation:float 3s ease-in-out infinite; }
    .value:nth-child(2) svg { animation-delay:.4s; } .value:nth-child(3) svg { animation-delay:.8s; } .value:nth-child(4) svg { animation-delay:1.2s; }
    .reveal { opacity:0; transform:translateY(26px); transition:opacity .8s ease, transform .8s cubic-bezier(.2,.8,.2,1); }
    .reveal.visible { opacity:1; transform:none; }
    @media (max-width:980px) {
      .container { width:min(100% - 36px, 900px); }
      .nav-inner { grid-template-columns:1fr auto; }
      .nav-links { display:none; position:absolute; left:18px; right:18px; top:66px; background:#0b0b13; border:1px solid var(--line2); border-radius:16px; padding:10px; flex-direction:column; align-items:stretch; }
      .nav-links.open { display:flex; }
      .nav-links a { padding:13px 12px; }
      .nav-action { display:none; }
      .menu-button { display:flex; }
      h1 { font-size:64px; letter-spacing:-3px; }
      .session { grid-template-columns:1fr; } .side { display:none; }
      .fit-float { display:none; }
      .values { grid-template-columns:repeat(2,1fr); padding:12px 0; }
      .value:nth-child(2) { border-right:0; }
      .problem-grid,.feature-grid { grid-template-columns:repeat(2,1fr); }
      .score-layout { grid-template-columns:1fr; gap:48px; }
    }
    @media (max-width:700px) {
      .container { width:calc(100% - 32px); }
      .nav { height:66px; }
      .hero-inner { min-height:auto; padding-top:64px; }
      h1 { font-size:46px; line-height:1.02; letter-spacing:-2px; }
      .hero-copy { font-size:16px; }
      .hero-actions { flex-direction:column; width:100%; }
      .hero-actions .btn { width:100%; }
      .support { flex-direction:column; gap:8px; align-items:center; }
      .video-panel { height:240px; }
      .score-float { right:-6px; bottom:-40px; width:170px; }
      .value { justify-content:flex-start; padding-left:20px; border-right:0; }
      .section { padding:84px 0; }
      .section-head h2,.score-copy h2 { font-size:38px; letter-spacing:-1.6px; }
      .problem-grid,.feature-grid,.process,.comparison-grid { grid-template-columns:1fr; }
      .process::before { display:none; }
      .step-copy { min-height:auto; margin-bottom:18px; }
      .metrics { grid-template-columns:1fr; }
      .lower-grid { grid-template-columns:1fr; }
      .cta-box h2 { font-size:38px; letter-spacing:-1.5px; }
      .footer-main { min-height:190px; flex-direction:column; align-items:flex-start; justify-content:center; gap:24px; }
      .footer-links { flex-wrap:wrap; gap:18px; }
    }
  </style>
</head>
<body>
  <header class="nav">
    <div class="container nav-inner">
      <a class="brand" href="#home" aria-label="InterviewPilot home">
        <span class="brand-mark">
          <svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M7.5 7.5h9v9h-9z" stroke="white" stroke-width="1.7"/><path d="M12 3v4.5M12 16.5V21M3 12h4.5M16.5 12H21" stroke="white" stroke-width="1.7" stroke-linecap="round"/><circle cx="12" cy="12" r="2" fill="white"/></svg>
        </span>
        InterviewPilot
      </a>
      <nav class="nav-links" id="navLinks" aria-label="Main navigation">
        <a href="#home">Home</a>
        <a href="#how">How it works</a>
        <a href="#features">Features</a>
        <a href="#why">Why us</a>
      </nav>
      <div class="nav-action">
        <button class="btn btn-secondary login-link">Log in</button>
        <button class="btn btn-primary demo-link">Try Demo <span class="arrow">→</span></button>
      </div>
      <button class="menu-button" id="menuButton" aria-label="Open navigation" aria-expanded="false">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M4 7h16M4 12h16M4 17h16" stroke="#f4f4f6" stroke-width="2" stroke-linecap="round"/></svg>
      </button>
    </div>
  </header>

  <main>
    <section class="hero" id="home">
      <div class="orb a"></div><div class="orb b"></div><div class="orb c"></div>
      <div class="grid-bg"></div>
      <div class="container hero-inner">
        <div class="reveal">
          <div class="badge"><b>New</b> AI video interviews, tailored to your resume</div>
        </div>
        <h1 class="reveal">Your next opportunity starts with <span class="serif grad">one interview.</span></h1>
        <p class="hero-copy reveal">Practise with a lifelike AI interviewer that reads your resume, asks the questions real recruiters ask, and shows you exactly what to fix before the one that counts.</p>
        <div class="hero-actions reveal">
          <button class="btn btn-primary interview-link">Create your account <span class="arrow">→</span></button>
          <button class="btn btn-secondary demo-link">Try the demo</button>
        </div>
        <div class="support reveal"><span><i></i>5-minute sessions</span><span><i></i>Video or text</span><span><i></i>Instant scorecard</span></div>

        <div class="mock-shell reveal" aria-label="InterviewPilot product preview">
          <div class="mock-glow"></div>
          <div class="browser"><div class="browser-in">
            <div class="browser-bar">
              <div class="browser-title"><span class="window-dots"><i></i><i></i><i></i></span> AI Interview Session · Software Engineer</div>
              <div class="timer"><i></i>REC 04:32</div>
            </div>
            <div class="session">
              <div class="video-panel ai">
                <div class="ring"><div class="ring-in"><span>R</span></div></div>
                <div class="wave"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
                <span class="video-label"><i></i>InterviewPilot · speaking</span>
              </div>
              <div class="side">
                <div class="video-panel candidate-view"><span class="video-label">You</span></div>
                <div class="question-card"><small>QUESTION 2 OF 3</small><p>Walk me through a challenging project and the trade-offs you made.</p><div class="bar"><i></i></div></div>
              </div>
            </div>
          </div></div>
          <div class="fit-float"><div class="dot"><svg width="16" height="16" viewBox="0 0 24 24" fill="none"><path d="M5 12l4 4 10-10" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div><b>Resume fit 92%</b><span>Strong match for role</span></div></div>
          <div class="score-float"><small>Overall score</small><strong>85<em> / 100</em></strong><span class="up">▲ 12 since last session</span></div>
        </div>
      </div>
    </section>

    <div class="value-strip">
      <div class="container values">
        <div class="value"><svg viewBox="0 0 24 24" fill="none"><path d="M6 3h9l3 3v15H6V3Z" stroke="currentColor" stroke-width="1.7"/><path d="M15 3v4h4M9 12h6M9 16h5" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>Resume-based questions</div>
        <div class="value"><svg viewBox="0 0 24 24" fill="none"><rect x="3" y="6" width="13" height="12" rx="2" stroke="currentColor" stroke-width="1.7"/><path d="m16 10 5-3v10l-5-3" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>Video &amp; text interviews</div>
        <div class="value"><svg viewBox="0 0 24 24" fill="none"><path d="M4 13h4l2-6 4 10 2-4h4" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>Instant AI feedback</div>
        <div class="value"><svg viewBox="0 0 24 24" fill="none"><path d="M5 20V8l7-4 7 4v12M9 20v-7h6v7" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>Personal learning roadmap</div>
      </div>
    </div>

    <section class="section" id="why">
      <div class="container">
        <div class="section-head reveal">
          <div class="eyebrow">The problem</div>
          <h2>Interview prep shouldn't feel like <span class="serif grad">guesswork.</span></h2>
          <p>Knowing your skills isn't the same as communicating them. Most candidates never find out where they're weak until the real interview tells them.</p>
        </div>
        <div class="problem-grid">
          <article class="card reveal"><div class="card-in"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><rect x="9" y="3" width="6" height="11" rx="3" stroke="currentColor" stroke-width="1.8"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3M9 21h6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>No real practice</h3><p>Reading question lists isn't enough. You need to answer out loud, under pressure, in a realistic setting.</p></div></article>
          <article class="card reveal"><div class="card-in"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><circle cx="11" cy="11" r="6" stroke="currentColor" stroke-width="1.8"/><path d="m16 16 5 5M11 8v6M8 11h6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Hidden skill gaps</h3><p>Without personal analysis it's hard to see which skills your resume is missing for the role you want.</p></div></article>
          <article class="card reveal"><div class="card-in"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="1.8"/><path d="m16 8-2.5 5.5L8 16l2.5-5.5L16 8Z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg></div><h3>No clear next step</h3><p>Generic advice doesn't tell you what to do tomorrow. You need specific feedback and a project to build.</p></div></article>
        </div>
      </div>
    </section>

    <section class="section" id="how">
      <div class="container">
        <div class="section-head reveal"><div class="eyebrow">How it works</div><h2>From resume to <span class="serif grad">interview-ready</span> in five minutes.</h2><p>Three simple steps to understand your strengths, sharpen your answers and walk in prepared.</p></div>
        <div class="process">
          <article class="step reveal">
            <div class="step-num"><strong>01</strong></div>
            <div class="step-copy"><small>UPLOAD</small><h3>Start with your resume</h3><p>Tell us your name and target role, then drop in your resume. Every question is built from your real experience.</p></div>
            <div class="step-visual"><div class="upload-ui"><div class="pdf-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none"><path d="M6 3h8l4 4v14H6V3Z" stroke="currentColor" stroke-width="1.7"/><path d="M14 3v5h4M9 14h6M9 17h4" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg></div><strong>Resume.pdf</strong><span>PDF · 842 KB</span><div class="upload-success">✓ Analysed</div></div></div>
          </article>
          <article class="step reveal">
            <div class="step-num"><strong>02</strong></div>
            <div class="step-copy"><small>INTERVIEW</small><h3>Meet your AI interviewer</h3><p>A focused session by video or text. Role-relevant questions, asked one at a time, just like the real thing.</p></div>
            <div class="step-visual"><div class="compact-interview"><div class="compact-head"><span>AI Interview Session</span><span>03:18</span></div><div class="compact-body"><div class="compact-avatar"></div><div class="compact-question"><b>QUESTION 2 OF 3</b>Describe a challenging project and your individual contribution.</div></div></div></div>
          </article>
          <article class="step reveal">
            <div class="step-num"><strong>03</strong></div>
            <div class="step-copy"><small>IMPROVE</small><h3>Get your scorecard</h3><p>Feedback on every answer, the skills your resume is missing, and one project to close the gap.</p></div>
            <div class="step-visual"><div class="mini-score-head"><strong>Interview performance</strong><div class="ring-sm"><span>85</span></div></div><div class="mini-row"><div class="mini-box"><b>Answer feedback</b>Good structure. Add measurable results.</div><div class="mini-box"><b>Skills to improve</b>System design<br>API development</div></div></div>
          </article>
        </div>
      </div>
    </section>

    <section class="section" id="features">
      <div class="container">
        <div class="section-head reveal"><div class="eyebrow">Features</div><h2>Everything you need to prepare with <span class="serif grad">confidence.</span></h2><p>More than a list of questions. A personal preparation experience that shows you exactly where you stand.</p></div>
        <div class="feature-grid">
          <article class="card reveal"><div class="card-in"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><path d="M6 3h9l3 3v15H6V3Z" stroke="currentColor" stroke-width="1.8"/><path d="M15 3v4h4M9 12h6M9 16h6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Resume personalisation</h3><p>Questions tailored to your experience, your projects and the exact role you're going for.</p></div></article>
          <article class="card reveal"><div class="card-in"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><rect x="4" y="5" width="16" height="14" rx="3" stroke="currentColor" stroke-width="1.8"/><path d="M9 10h6M9 14h4M8 19v2M16 19v2" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Lifelike AI interviewer</h3><p>A real-time video avatar that listens, responds and keeps the interview on track.</p></div></article>
          <article class="card reveal"><div class="card-in"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><rect x="3" y="6" width="13" height="12" rx="2" stroke="currentColor" stroke-width="1.8"/><path d="m16 10 5-3v10l-5-3" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg></div><h3>Video &amp; text modes</h3><p>Speak your answers face to face, or type them when you'd rather practise quietly.</p></div></article>
          <article class="card reveal"><div class="card-in"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><path d="M5 4h14v12H9l-4 4V4Z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M9 8h6M9 12h4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Answer-by-answer feedback</h3><p>See what worked, what was missing and how to say it better next time.</p></div></article>
          <article class="card reveal"><div class="card-in"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><circle cx="11" cy="11" r="6" stroke="currentColor" stroke-width="1.8"/><path d="m16 16 5 5M11 8v6M8 11h6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Skill-gap detection</h3><p>Find the skills your resume is missing compared with what the role demands.</p></div></article>
          <article class="card reveal"><div class="card-in"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><path d="M9 18h6M10 21h4M8 14c-1.2-1-2-2.5-2-4a6 6 0 1 1 12 0c0 1.5-.8 3-2 4-.7.6-1 1.3-1 2H9c0-.7-.3-1.4-1-2Z" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Project recommendation</h3><p>One practical project, sized for a few weeks, that strengthens your portfolio where it matters.</p></div></article>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container score-layout">
        <div class="score-copy reveal">
          <div class="eyebrow">Scorecard</div>
          <h2>Don't just finish an interview. <span class="serif grad">Understand it.</span></h2>
          <p>Every session ends with a personal AI scorecard that turns your answers into clear, actionable insight.</p>
          <ul class="check-list">
            <li><span class="check">✓</span> Your overall interview performance</li>
            <li><span class="check">✓</span> Feedback on every single answer</li>
            <li><span class="check">✓</span> Skills missing from your resume</li>
            <li><span class="check">✓</span> Exactly what to improve next</li>
          </ul>
          <button class="btn btn-primary interview-link">Create your account <span class="arrow">→</span></button>
        </div>
        <div class="dashboard-wrap reveal">
          <div class="dashboard-card">
            <span class="demo-label">SAMPLE SCORECARD</span>
            <div class="dashboard-head"><div><h3>Interview performance</h3><p>Software Engineer · 3 questions</p></div><div class="ring-lg"><span>85</span></div></div>
            <div class="metrics">
              <div class="metric"><span>Communication</span><strong>88</strong><div class="track"><i style="width:88%"></i></div></div>
              <div class="metric"><span>Technical depth</span><strong>82</strong><div class="track"><i style="width:82%"></i></div></div>
              <div class="metric"><span>Problem solving</span><strong>86</strong><div class="track"><i style="width:86%"></i></div></div>
            </div>
            <div class="answer-feedback"><h4>Answer feedback</h4><b>"Tell me about a challenging project."</b><p>Clear explanation of the problem and your approach. Make it stronger by adding measurable results and your individual contribution.</p></div>
            <div class="lower-grid"><div class="skills"><h4>Skills to improve</h4><div class="tags"><span>System design</span><span>APIs</span><span>Testing</span></div></div><div class="recommendation"><h4>Recommended next project</h4><strong>Role-based task management API</strong><p>Strengthens backend development, authentication and API design.</p></div></div>
          </div>
        </div>
      </div>
    </section>

    <section class="section" id="comparison">
      <div class="container">
        <div class="section-head reveal"><div class="eyebrow">Why InterviewPilot</div><h2>A smarter way to <span class="serif grad">prepare.</span></h2></div>
        <div class="comparison-grid">
          <article class="comparison traditional reveal"><h3>Traditional prep</h3><ul><li>Generic question lists</li><li>Little personal practice</li><li>Skill gaps stay hidden</li><li>Feedback rarely available</li><li>No clear next project</li></ul></article>
          <article class="comparison ai reveal"><h3>InterviewPilot</h3><ul><li>Questions built from your resume</li><li>Focused 5-minute sessions</li><li>AI feedback on every answer</li><li>Resume skill-gap analysis</li><li>One practical project to build</li></ul></article>
        </div>
      </div>
    </section>

    <section class="final-cta">
      <div class="container">
        <div class="cta-box reveal">
          <div class="grid-bg"></div>
          <h2>Your next interview could be your <span class="serif grad">best one yet.</span></h2>
          <p>Stop guessing what interviewers expect. Practise, discover your gaps and walk in ready.</p>
          <button class="btn interview-link">Get started free <span class="arrow">→</span></button>
          <div class="cta-support">Upload your resume · Choose your role · Start in under a minute</div>
        </div>
      </div>
    </section>
  </main>

  <footer>
    <div class="container footer-main">
      <div class="footer-brand"><a class="brand" href="#home"><span class="brand-mark"><svg viewBox="0 0 24 24" fill="none"><path d="M7.5 7.5h9v9h-9z" stroke="white" stroke-width="1.7"/><path d="M12 3v4.5M12 16.5V21M3 12h4.5M16.5 12H21" stroke="white" stroke-width="1.7" stroke-linecap="round"/><circle cx="12" cy="12" r="2" fill="white"/></svg></span>InterviewPilot</a><p>Practise smarter. Interview better. Grow faster.</p></div>
      <nav class="footer-links" aria-label="Footer navigation"><a href="#home">Home</a><a href="#how">How it works</a><a href="#features">Features</a><button class="login-link" style="border:0;background:none;padding:0;color:inherit;font:inherit;cursor:pointer">Log in</button></nav>
    </div>
    <div class="container footer-bottom">© 2026 InterviewPilot. All rights reserved.</div>
  </footer>

  <script>
    const menuButton = document.getElementById('menuButton');
    const navLinks = document.getElementById('navLinks');
    menuButton.addEventListener('click', () => {
      const open = navLinks.classList.toggle('open');
      menuButton.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    navLinks.querySelectorAll('a').forEach(link => link.addEventListener('click', () => navLinks.classList.remove('open')));
    function navigateTo(view, demo) {
        const url = new URL(window.top.location.href);
        url.searchParams.set('view', view);
        if (demo) {
          url.searchParams.set('demo', '1');
        } else {
          url.searchParams.delete('demo');
        }
        // The sandboxed iframe can't navigate the page itself, so ask the (same-origin) parent page to do it.
        try {
          const doc = window.parent.document;
          const script = doc.createElement('script');
          script.textContent = 'window.location.href = ' + JSON.stringify(url.toString()) + ';';
          doc.body.appendChild(script);
          return;
        } catch (e) {}
        window.open(url.toString(), '_blank', 'noopener,noreferrer');
    }
    document.querySelectorAll('.interview-link').forEach(button => {
      button.addEventListener('click', () => navigateTo('signup', false));
    });
    document.querySelectorAll('.login-link').forEach(button => {
      button.addEventListener('click', () => navigateTo('login', false));
    });
    document.querySelectorAll('.demo-link').forEach(button => {
      button.addEventListener('click', () => navigateTo('interview', true));
    });
    // The page lives in a tall iframe, so reveal elements based on the PARENT window's scroll.
    const items = Array.from(document.querySelectorAll('.reveal'));
    function revealCheck() {
      let top = 0, viewH = window.innerHeight;
      try {
        const frame = window.frameElement;
        if (frame) { top = frame.getBoundingClientRect().top; viewH = window.parent.innerHeight; }
      } catch (e) {}
      items.forEach(el => {
        if (el.classList.contains('visible')) return;
        const r = el.getBoundingClientRect();
        if (r.top + top < viewH * 0.9) el.classList.add('visible');
      });
    }
    let ticking = false;
    const onScroll = () => { if (!ticking) { ticking = true; requestAnimationFrame(() => { ticking = false; revealCheck(); }); } };
    try {
      window.parent.addEventListener('scroll', onScroll, { passive:true, capture:true });
      window.parent.document.addEventListener('scroll', onScroll, { passive:true, capture:true });
      window.parent.addEventListener('resize', revealCheck);
    } catch (e) {}
    window.addEventListener('scroll', onScroll, { passive:true });
    setTimeout(revealCheck, 120);
  </script>
</body>
</html>
"""


def render_landing():
    """Render the marketing landing page in an isolated HTML component."""
    st.markdown(
        """
        <style>
        html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] { background: #05050a !important; }
        [data-testid="stAppViewContainer"] > .main { padding: 0; }
        [data-testid="stMainBlockContainer"] { max-width: none; padding: 0; }
        [data-testid="stHeader"], [data-testid="stToolbar"], footer { display: none; }
        .block-container { padding: 0 !important; max-width: none !important; }
        iframe { width: 100% !important; display: block; }
        </style>
        """,
        unsafe_allow_html=True,
    )
    components.html(LANDING_HTML, height=6200, scrolling=True)

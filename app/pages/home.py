import streamlit as st
# import matplotlib.pyplot as plt
import plotly.express as px
import pandas as pd
# import time
import base64
from streamlit_theme import st_theme
from typing import cast

st.set_page_config(layout="wide")

theme: dict = cast(dict, st_theme())

st.markdown("""
<style>
    /* Kill the top bar */
    #stApp header { display: none; }
    [data-testid="stHeader"] { display: none; }

    /* Zero out all padding */
    .block-container {
        padding: 0 !important;
        max-width: 100% !important;
    }
    [data-testid="stMain"] {
        padding: 0 !important;
        margin: 0 !important;
    }

    /* Hide the collapsed-sidebar toggle */
    [data-testid="collapsedControl"] {
        visibility: hidden;
    }
</style>
""", unsafe_allow_html=True)
st.html("""
<style>
    section.stMain .block-container {
        margin-top: -3rem !important;  /* pull up by header height */
    }
</style>
""")

st.html("""
    <style>
    .block-container {
        padding-top: 0rem;
        padding-bottom: 0rem;
    }
    </style>
""")

hero = st.components.v2.component(
    "hero",
    html = """<header class="hero">
  <canvas class="hero-canvas" aria-hidden="true"></canvas>
  <div class="scrim"></div>

  <p class="badge glass"><b>Marco Bianchi</b> <span>&middot; Applied data scientist</span></p>

  <div class="thesis">
    <h1 class="headline">Flow, from <b>nuclei</b> to city streets.</h1>
    <p class="subhead">Studying how large systems move together, from particle flow at CERN to traffic flow across Turin's streets.</p>
    <a href="#featured-work" class="cta glass">See the work <span aria-hidden="true">&darr;</span></a>
  </div>
</header>

<main>
  <section id="featured-work" class="featured">
    <h2>Featured work</h2>
    <div class="grid">

      <a class="card" href="#alice">
        <div class="visual-slot">
          <!-- TODO: replace with a static PNG export of your v3 / v4 flow plot -->
          <p>Project visual: swap in a static export of the v3 / v4 flow plot</p>
        </div>
        <div class="card-body">
          <p class="kicker">Nuclear physics &middot; CERN</p>
          <h3>Anisotropic flow of &sup3;He nuclei</h3>
          <p class="desc">Untangling collective-flow signals from petabyte-scale Pb-Pb collision data to test how nuclear matter behaves under extreme density and temperature.</p>
          <div class="stats">
            <span class="stat">1.1 PB raw data</span>
            <span class="stat">10<sup>6</sup> events analyzed</span>
          </div>
          <span class="viewlink">View project <span aria-hidden="true">&rarr;</span></span>
        </div>
      </a>

      <a class="card" href="#traffic">
        <div class="visual-slot">
          <!-- TODO: replace with a screenshot of the Turin junction map -->
          <p>Project visual: swap in a screenshot of the Turin intersection map</p>
        </div>
        <div class="card-body">
          <p class="kicker">Complex systems &middot; Turin</p>
          <h3>Agent-based traffic network</h3>
          <p class="desc">Simulating 15k+ autonomous agents across 3,700+ signalled intersections to cut congestion, stops, and emissions city-wide.</p>
          <div class="stats">
            <span class="stat">+30% avg. speed</span>
            <span class="stat">-43% stopped vehicles</span>
          </div>
          <span class="viewlink">View project <span aria-hidden="true">&rarr;</span></span>
        </div>
      </a>

    </div>
  </section>
</main>""",
    css = """:root{
    --bg:#0b0d0e;
    /* --bg-soft:#111415; */
    --bg-soft:#151411;
    --text:#f4f6f6;
    --text-muted:rgba(244,246,246,.64);
    /* --accent:#45c7be; */
    --accent:#ffd166;
    --accent-ink:#06211f;
    --border:rgba(244,246,246,.16);
    --radius:1.2em;
  }
  *{box-sizing:border-box;}
  html{scroll-behavior:smooth;}
  body{
    margin:0;
    background:var(--bg);
    color:var(--text);
    font-family:'Geomini','Segoe UI',-apple-system,BlinkMacSystemFont,sans-serif;
    line-height:1.5;
  }
  a{color:inherit;}

  /* ---------- Hero ---------- */
  .hero{
    position:relative;
    min-height:100dvh;
    display:flex;
    flex-direction:column;
    justify-content:space-between;
    padding:clamp(1.75rem,5vw,3.5rem) clamp(1.25rem,5vw,4rem) clamp(2.5rem,7vw,5rem);
    overflow:hidden;
    background:var(--bg);
  }
  .hero-canvas{position:absolute; inset:0; width:100%; height:100%; display:block;}
  .scrim{
    position:absolute; inset:0;
    background:linear-gradient(180deg, rgba(11,13,14,.05) 0%, rgba(11,13,14,.4) 58%, var(--bg) 100%);
    pointer-events:none;
  }

  .glass{
    background:
      linear-gradient(135deg, rgba(255,255,255,.09), rgba(255,255,255,.02)),
      rgba(6,10,10,.4);
    backdrop-filter:blur(20px) saturate(140%);
    -webkit-backdrop-filter:blur(20px) saturate(140%);
    border:1px solid var(--border);
    border-radius:var(--radius);
    transition:transform .25s ease, border-color .25s ease;
  }
  @media (prefers-reduced-transparency: reduce){
    .glass{background:#0e1516; backdrop-filter:none; -webkit-backdrop-filter:none;}
  }

  .badge{
    align-self:flex-start;
    padding:.6em 1.1em;
    font-size:clamp(.8rem,1.3vw,.92rem);
    font-weight:500;
  }
  .badge b{font-weight:700;}
  .badge span{color:var(--text-muted);}

  .thesis{position:relative; max-width:760px; z-index:1;}
  .headline{
    font-weight:600;
    font-size:clamp(2.3rem,6.4vw,4.1rem);
    line-height:1.08;
    letter-spacing:-.01em;
    margin:0 0 .9rem;
    text-shadow:0 0.15em 1.1em rgba(0,0,0,.55);
  }
  .headline b{color:var(--accent); font-weight:700;}
  .subhead{
    font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;
    font-size:clamp(1rem,1.6vw,1.15rem);
    color:var(--text-muted);
    max-width:48ch;
    margin:0 0 1.9rem;
  }
  .cta{
    display:inline-flex;
    align-items:center;
    gap:.5rem;
    padding:.85rem 1.5rem;
    font-weight:600;
    font-size:.95rem;
    color:var(--accent);
    text-decoration:none;
  }
  .cta:hover, .cta:focus-visible{transform:translateY(-3px); border-color:var(--accent);}
  .cta:focus-visible{outline:2px solid var(--accent); outline-offset:3px;}
  .cta span{transition:transform .2s ease;}
  .cta:hover span{transform:translateY(2px);}

  /* ---------- Featured work ---------- */
  .featured{padding:clamp(3rem,8vw,6rem) clamp(1.25rem,5vw,4rem); background:var(--bg);}
  .featured h2{
    font-weight:600;
    font-size:clamp(1.3rem,3vw,1.7rem);
    margin:0 0 1.75rem;
  }
  .grid{display:grid; grid-template-columns:repeat(2,1fr); gap:1.5rem;}
  @media (max-width:760px){.grid{grid-template-columns:1fr;}}

  .card{
    display:block;
    background:var(--bg-soft);
    border:1px solid var(--border);
    border-radius:var(--radius);
    overflow:hidden;
    text-decoration:none;
    color:inherit;
    transition:transform .25s ease, border-color .25s ease;
  }
  .card:hover, .card:focus-visible{transform:translateY(-4px); border-color:var(--accent);}
  .card:focus-visible{outline:2px solid var(--accent); outline-offset:3px;}

  .visual-slot{
    aspect-ratio:16/9;
    margin:0;
    border-bottom:1px dashed var(--border);
    display:flex;
    align-items:center;
    justify-content:center;
    padding:1rem;
    text-align:center;
  }
  .visual-slot p{
    margin:0;
    font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;
    font-size:.8rem;
    color:var(--text-muted);
    max-width:28ch;
  }

  .card-body{padding:1.6rem 1.75rem 1.85rem;}
  .kicker{
    font-family:ui-monospace,SFMono-Regular,'SF Mono',Consolas,monospace;
    font-size:.72rem;
    letter-spacing:.08em;
    text-transform:uppercase;
    color:var(--accent);
    margin:0 0 .55rem;
  }
  .card h3{font-size:clamp(1.15rem,2.2vw,1.35rem); font-weight:600; margin:0 0 .55rem; line-height:1.3;}
  .card .desc{
    font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;
    color:var(--text-muted);
    font-size:.92rem;
    line-height:1.6;
    margin:0 0 1.2rem;
  }
  .stats{display:flex; gap:.55rem; flex-wrap:wrap; margin:0 0 1.4rem;}
  .stat{
    font-family:ui-monospace,SFMono-Regular,'SF Mono',Consolas,monospace;
    font-size:.76rem;
    color:var(--text);
    background:rgb(from var(--accent) r g b / 10%);
    border:1px solid var(--border);
    padding:.32rem .6rem;
    border-radius:999px;
  }
  .viewlink{display:inline-flex; align-items:center; gap:.4rem; font-size:.88rem; font-weight:600; color:var(--accent);}
  .card:hover .viewlink span{transform:translateX(3px);}
  .viewlink span{display:inline-block; transition:transform .2s ease;}

  @media (prefers-reduced-motion: reduce){
    .flowlines path{animation:none;}
    .card, .cta, .cta span, .viewlink span{transition:none;}
  }""",
  js = """export default function(){
  var canvas = document.querySelector('.hero-canvas');
  var heroEl = document.querySelector('.hero');
  if(!canvas || !heroEl || !canvas.getContext) return;
  var ctx = canvas.getContext('2d');

  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  // var ACCENT = '69,199,190';   /* teal, matches --accent */
  var ACCENT = '255,209,66';
  var BG     = '11,13,14';     /* matches --bg */

  var W, H, dpr;
  function resize(){
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = heroEl.clientWidth;
    H = heroEl.clientHeight;
    canvas.width = Math.round(W * dpr);
    canvas.height = Math.round(H * dpr);
    canvas.style.width = W + 'px';
    canvas.style.height = H + 'px';
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.fillStyle = 'rgb(' + BG + ')';
    ctx.fillRect(0, 0, W, H);
  }

  var small = window.innerWidth < 640;

  /* ---- cloud-chamber tracks: individual particles crossing the whole screen,
     each with its own speed and curvature, like charged particles bending
     through a magnetic field at different momenta ---- */
  var tracks = [];
  var MAX_TRACKS = small ? 12 : 22;
  function spawnParticle(fromEdge){
    var x, y, angle;
    var margin = 24;
    if(fromEdge){
      var edge = Math.floor(Math.random() * 4);
      if(edge === 0){ x = Math.random() * W; y = -margin; angle = Math.PI / 2; }
      else if(edge === 1){ x = W + margin; y = Math.random() * H; angle = Math.PI; }
      else if(edge === 2){ x = Math.random() * W; y = H + margin; angle = -Math.PI / 2; }
      else { x = -margin; y = Math.random() * H; angle = 0; }
      angle += (Math.random() - 0.5) * (Math.PI * 0.7);
    } else {
      x = Math.random() * W;
      y = Math.random() * H;
      angle = Math.random() * Math.PI * 2;
    }
    var speed = 80 + Math.random() * 2.6;
    var curveMag = 0.005 + Math.random() * 0.005;
    tracks.push({
      x: x, y: y,
      vx: Math.cos(angle) * speed,
      vy: Math.sin(angle) * speed,
      curve: (Math.random() < 0.5 ? -1 : 1) * curveMag,
      age: 0,
      maxAge: 700 + Math.random() * 400,
      alphaTarget: 0.28 + (speed / 3.3) * 0.4
    });
  }

  resize();
  window.addEventListener('resize', resize);

  for(var p = 0; p < (small ? 4 : 7); p++) spawnParticle(false);

  /* ---- city dots: axis-aligned motion, wrap at edges, drawn as a light trail ---- */
  var dots = [];
  var DOT_COUNT = small ? 2 : 3;
  function makeDot(){
    return {
      x: Math.random() * W,
      y: Math.random() * H,
      axis: Math.random() < 0.5 ? 'x' : 'y',
      dir: Math.random() < 0.5 ? 1 : -1,
      speed: 0.5 + Math.random() * 0.9,
      turnIn: 100 + Math.random() * 220
    };
  }
  for(var i = 0; i < DOT_COUNT; i++) dots.push(makeDot());

  if(reduceMotion){
    /* static single frame: no continuous motion for reduced-motion users */
    tracks.forEach(function(t){
      ctx.strokeStyle = 'rgba(' + ACCENT + ',0.3)';
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(t.x, t.y);
      ctx.lineTo(t.x + t.vx * 26, t.y + t.vy * 26);
      ctx.stroke();
    });
    dots.forEach(function(d){
      ctx.fillStyle = 'rgba(' + ACCENT + ',0.6)';
      ctx.beginPath();
      ctx.arc(d.x, d.y, 1.8, 0, Math.PI * 2);
      ctx.fill();
    });
    return;
  }

  var spawnTimer = 0;
  function frame(){
    spawnTimer -= 1;
    if(spawnTimer <= 0){
      if(tracks.length < MAX_TRACKS) spawnParticle(true);
      spawnTimer = 35 + Math.random() * 45;
    }

    /* fade previous frame instead of clearing, so motion leaves a trail */
    ctx.fillStyle = 'rgba(' + BG + ',0.1)';
    ctx.fillRect(0, 0, W, H);

    ctx.lineCap = 'round';
    for(var i = tracks.length - 1; i >= 0; i--){
      var t = tracks[i];
      var nx = t.x + t.vx;
      var ny = t.y + t.vy;
      var ang = Math.atan2(t.vy, t.vx) + t.curve;
      var spd = Math.hypot(t.vx, t.vy);
      t.vx = Math.cos(ang) * spd;
      t.vy = Math.sin(ang) * spd;
      var fadeIn = Math.min(1, t.age / 16);
      ctx.strokeStyle = 'rgba(' + ACCENT + ',' + (t.alphaTarget * fadeIn) + ')';
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(t.x, t.y);
      ctx.lineTo(nx, ny);
      ctx.stroke();
      t.x = nx; t.y = ny; t.age++;
      if(t.age > t.maxAge || t.x < -30 || t.x > W + 30 || t.y < -30 || t.y > H + 30) tracks.splice(i, 1);
    }

    for(var j = 0; j < dots.length; j++){
      var d = dots[j];
      var px = d.x, py = d.y;
      if(d.axis === 'x') d.x += d.dir * d.speed; else d.y += d.dir * d.speed;
      d.turnIn -= 1;
      if(d.turnIn <= 0){
        if(Math.random() < 0.6) {
          d.axis = (d.axis === 'x') ? 'y' : 'x';
          d.dir = Math.random() < 0.5 ? 1 : -1;
        }
        d.turnIn = 100 + Math.random() * 220;
      }
      if(d.x < -10) { d.x = W + 10; px = d.x; } if(d.x > W + 10) { d.x = -10; px = d.x; }
      if(d.y < -10) { d.y = H + 10; py = d.y; } if(d.y > H + 10) { d.y = -10; py = d.y; }

      /* light-trail stroke behind the dot, plus a brighter head */
      ctx.strokeStyle = 'rgba(' + ACCENT + ',0.6)';
      ctx.lineWidth = 1.6;
      ctx.beginPath();
      ctx.moveTo(px, py);
      ctx.lineTo(d.x, d.y);
      ctx.stroke();

      ctx.fillStyle = 'rgba(' + ACCENT + ',0.95)';
      ctx.beginPath();
      ctx.arc(d.x, d.y, 1, 0, Math.PI * 2);
      ctx.fill();
      // ctx.fillStyle = 'red';
      // ctx.beginPath();
      // ctx.arc(d.x, d.y, 6, 0, Math.PI * 2);
      // ctx.fill();
    }

    requestAnimationFrame(frame);
  }

  document.addEventListener('visibilitychange', function(){
    if(!document.hidden) requestAnimationFrame(frame);
  });

  requestAnimationFrame(frame);
}""",
    isolate_styles=False,
    )
hero()

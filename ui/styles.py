"""Global visual language: night glass, Instagram accents and the animated winter AI galaxy."""

from __future__ import annotations

import streamlit as st

CSS = r"""
:root {
  --night: #0B111E;
  --card: rgba(23, 33, 43, 0.82);
  --card-solid: #17212B;
  --accent: #2AABEE;
  --accent-soft: rgba(42, 171, 238, 0.14);
  --text: #F5F5F5;
  --muted: #A7B0C0;
  --line: rgba(255, 255, 255, 0.08);
}

html, body, #root, .withScreencast, .stApp {
  height: 100% !important;
}

html, body, #root, .stApp {
  color: var(--text) !important;
}

html, body, #root {
  background: var(--night) !important;
}

.stApp {
  background: transparent !important;
  color: var(--text) !important;
}

body {
  overflow-x: hidden;
}

/* Let the animated canvas show through the whole application. */
[data-testid="stAppViewContainer"],
[data-testid="stHeader"],
main,
[data-testid="stAppViewContainer"] > .main {
  background: transparent !important;
}

.stApp {
  position: relative;
  z-index: 1;
}

/* Fixed interactive backdrop: galaxy + snow. */
#ai-cosmic-bg {
  position: fixed;
  inset: 0;
  z-index: 0;
  pointer-events: none;
  overflow: hidden;
  background:
    radial-gradient(circle at 18% 18%, rgba(131, 58, 180, 0.20), transparent 34%),
    radial-gradient(circle at 82% 24%, rgba(42, 171, 238, 0.18), transparent 38%),
    radial-gradient(circle at 62% 88%, rgba(245, 96, 64, 0.12), transparent 34%),
    linear-gradient(145deg, #0B111E 0%, #101A2C 48%, #0B111E 100%);
}

#ai-cosmic-bg canvas {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
}

/* Friendly snowman in the bottom-right corner. */
#ai-snowman {
  position: fixed;
  right: 12px;
  bottom: 12px;
  z-index: 1;
  pointer-events: none;
  width: 84px;
  filter: drop-shadow(0 14px 28px rgba(0, 0, 0, 0.38));
  opacity: 0.98;
}

body:has([data-testid="stChatInput"]) #ai-snowman {
  bottom: 100px;
  width: 78px;
}

#ai-snowman svg {
  display: block;
  width: 100%;
  height: auto;
  overflow: visible;
}

#ai-snowman .snowman-arm {
  transform-origin: 78px 76px;
  animation: snowman-wave 3.4s ease-in-out infinite;
}

@keyframes snowman-wave {
  0%, 100% { transform: rotate(0deg); }
  50% { transform: rotate(-16deg); }
}

/* Sidebar: Telegram night glass. */
[data-testid="stSidebar"],
section[data-testid="stSidebar"] {
  background: rgba(23, 33, 43, 0.82) !important;
  border-right: 1px solid var(--line) !important;
  backdrop-filter: blur(18px) saturate(115%);
  -webkit-backdrop-filter: blur(18px) saturate(115%);
}

[data-testid="stSidebarContent"],
[data-testid="stSidebarContent"] > div {
  background: transparent !important;
}

/* Main cards and forms: frosted glass. */
main [data-testid="stContainer"],
main [data-testid="stForm"],
main [data-testid="stChatMessage"],
main [data-testid="stAlert"],
main [data-testid="stMetric"] {
  background: var(--card) !important;
  backdrop-filter: blur(12px) saturate(112%);
  -webkit-backdrop-filter: blur(12px) saturate(112%);
  border: 1px solid var(--line) !important;
  border-radius: 18px !important;
  box-shadow: 0 18px 50px rgba(0, 0, 0, 0.18) !important;
}

main [data-testid="stAlert"] {
  border-left: 3px solid var(--accent) !important;
}

main [data-testid="stChatMessage"] {
  padding: 14px 16px !important;
  margin-bottom: 10px !important;
}

/* Typography. */
h1, h2, h3, h4 {
  color: #FFFFFF !important;
  letter-spacing: -0.02em;
}

[data-testid="stMarkdownContainer"],
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stWidgetLabel"] p,
label, .stRadio label, .stCheckbox label {
  color: var(--text) !important;
}

[data-testid="stCaptionContainer"],
.stCaption,
[data-testid="stMarkdownContainer"] em {
  color: var(--muted) !important;
}

a {
  color: #7DD3FC !important;
}

::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(255, 255, 255, 0.12); border-radius: 999px; }
::-webkit-scrollbar-thumb:hover { background: rgba(42, 171, 238, 0.35); }

/* Inputs. */
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea,
[data-testid="stNumberInput"] input,
[data-testid="stSelectbox"] [data-baseweb="select"] > div,
[data-testid="stMultiSelect"] [data-baseweb="select"] > div {
  background: rgba(11, 17, 30, 0.72) !important;
  color: var(--text) !important;
  border-color: var(--line) !important;
  border-radius: 12px !important;
  box-shadow: none !important;
}

[data-testid="stTextInput"] input:focus,
[data-testid="stTextArea"] textarea:focus,
[data-testid="stNumberInput"] input:focus {
  border-color: rgba(42, 171, 238, 0.65) !important;
  box-shadow: 0 0 0 3px rgba(42, 171, 238, 0.12) !important;
}

[data-testid="stSelectbox"] svg,
[data-testid="stMultiSelect"] svg {
  color: var(--muted) !important;
}

/* Buttons: Instagram gradient for primary, Telegram inline for secondary. */
[data-testid="stBaseButton-primary"],
[data-testid="stBaseButton-primaryFormSubmit"],
button[kind="primary"],
button[kind="primaryFormSubmit"] {
  background: linear-gradient(135deg, #833AB4 0%, #FD1D1D 52%, #F56040 100%) !important;
  color: #FFFFFF !important;
  border: none !important;
  border-radius: 12px !important;
  box-shadow: 0 10px 26px rgba(245, 96, 64, 0.24) !important;
  transition: transform 180ms ease, filter 180ms ease, box-shadow 180ms ease !important;
}

[data-testid="stBaseButton-primary"]:hover,
[data-testid="stBaseButton-primaryFormSubmit"]:hover,
button[kind="primary"]:hover,
button[kind="primaryFormSubmit"]:hover {
  filter: brightness(1.08) saturate(1.04);
  transform: translateY(-1px);
  box-shadow: 0 14px 32px rgba(245, 96, 64, 0.30) !important;
}

[data-testid="stBaseButton-secondary"],
[data-testid="stBaseButton-secondaryFormSubmit"],
button[kind="secondary"],
button[kind="secondaryFormSubmit"] {
  background: #242F3D !important;
  color: var(--text) !important;
  border: 1px solid rgba(255, 255, 255, 0.08) !important;
  border-radius: 12px !important;
  transition: background 180ms ease, border-color 180ms ease, transform 180ms ease !important;
}

[data-testid="stBaseButton-secondary"]:hover,
[data-testid="stBaseButton-secondaryFormSubmit"]:hover,
button[kind="secondary"]:hover,
button[kind="secondaryFormSubmit"]:hover {
  background: #2C3A4D !important;
  border-color: rgba(42, 171, 238, 0.45) !important;
  transform: translateY(-1px);
}

/* Tabs, expanders, code and metrics. */
[data-testid="stTabs"] [data-baseweb="tab-list"] {
  background: rgba(11, 17, 30, 0.58) !important;
  border: 1px solid var(--line) !important;
  border-radius: 14px !important;
  padding: 4px !important;
  gap: 4px !important;
}

[data-baseweb="tab"] {
  color: var(--muted) !important;
  border-radius: 10px !important;
  font-weight: 600 !important;
}

[data-baseweb="tab"][aria-selected="true"] {
  background: var(--accent-soft) !important;
  color: #FFFFFF !important;
}

[data-testid="stExpander"] {
  background: rgba(23, 33, 43, 0.70) !important;
  border: 1px solid var(--line) !important;
  border-radius: 14px !important;
  overflow: hidden !important;
}

[data-testid="stCode"] {
  background: rgba(11, 17, 30, 0.74) !important;
  border: 1px solid var(--line) !important;
  border-radius: 14px !important;
}

[data-testid="stCode"] pre,
[data-testid="stCode"] code {
  color: #F5F5F5 !important;
  white-space: pre-wrap !important;
  overflow-wrap: anywhere !important;
}

[data-testid="stCode"] button {
  color: var(--muted) !important;
}

[data-testid="stCode"] button:hover {
  color: #FFFFFF !important;
  background: rgba(42, 171, 238, 0.16) !important;
}

[data-testid="stMetric"] {
  padding: 12px 14px !important;
}

[data-testid="stChatInput"] {
  background: rgba(23, 33, 43, 0.82) !important;
  border: 1px solid var(--line) !important;
  border-radius: 16px !important;
  padding: 8px !important;
  backdrop-filter: blur(12px) saturate(112%);
  -webkit-backdrop-filter: blur(12px) saturate(112%);
}

[data-testid="stChatInputTextArea"] textarea {
  background: transparent !important;
  color: var(--text) !important;
}

[data-testid="stChatInputSubmitButton"] {
  background: var(--accent) !important;
  color: #FFFFFF !important;
  border: none !important;
  border-radius: 10px !important;
}

[data-testid="stChatInputSubmitButton"]:hover {
  filter: brightness(1.08);
}

/* Studio brand in the sidebar. */
.studio-brand {
  display: flex;
  align-items: center;
  gap: 10px;
}

.studio-brand__mark {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 34px;
  height: 34px;
  border-radius: 11px;
  background: linear-gradient(135deg, #833AB4, #FD1D1D 55%, #F56040);
  color: #FFFFFF;
  font-size: 12px;
  font-weight: 800;
  letter-spacing: 0.04em;
  box-shadow: 0 8px 22px rgba(245, 96, 64, 0.28);
}

.studio-brand__name {
  color: #FFFFFF;
  font-size: 15px;
  font-weight: 800;
  letter-spacing: -0.01em;
}

/* Studio hero. */
.studio-hero {
  position: relative;
  overflow: hidden;
  padding: 28px 30px;
  border-radius: 24px;
  background:
    linear-gradient(135deg, rgba(23, 33, 43, 0.90), rgba(11, 17, 30, 0.62)),
    radial-gradient(circle at 88% 12%, rgba(42, 171, 238, 0.20), transparent 36%);
  border: 1px solid var(--line);
  box-shadow: 0 26px 80px rgba(0, 0, 0, 0.30);
  backdrop-filter: blur(18px) saturate(115%);
  -webkit-backdrop-filter: blur(18px) saturate(115%);
}

.studio-hero::after {
  content: "";
  position: absolute;
  width: 280px;
  height: 280px;
  right: -80px;
  top: -110px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(42, 171, 238, 0.22), transparent 68%);
  pointer-events: none;
}

.studio-eyebrow {
  color: #7DD3FC;
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 0.18em;
  text-transform: uppercase;
}

.studio-hero h1 {
  max-width: 900px;
  margin: 6px 0 10px;
  font-size: clamp(30px, 4.2vw, 54px);
  line-height: 1.04;
  color: #FFFFFF;
}

.studio-hero p {
  max-width: 780px;
  margin: 0;
  color: #C7D2E0;
  font-size: 16px;
  line-height: 1.55;
}

.studio-meta {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 16px;
}

.studio-status {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 5px 10px;
  border-radius: 999px;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.02em;
  border: 1px solid rgba(42, 171, 238, 0.35);
  background: rgba(42, 171, 238, 0.12);
  color: #7DD3FC;
}

.studio-status::before {
  content: "";
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: #2AABEE;
  box-shadow: 0 0 12px rgba(42, 171, 238, 0.8);
}

.studio-status.is-live {
  border-color: rgba(80, 250, 160, 0.38);
  background: rgba(80, 250, 160, 0.11);
  color: #8CF5C0;
}

.studio-status.is-live::before {
  background: #50FAA0;
  box-shadow: 0 0 12px rgba(80, 250, 160, 0.8);
}

.studio-chips-title {
  margin-top: 20px;
  color: #A7B0C0;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.studio-chips {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12px;
  margin-top: 18px;
}

.studio-chip {
  display: flex;
  flex-direction: column;
  gap: 4px;
  padding: 13px 15px;
  border-radius: 16px;
  background: rgba(36, 47, 61, 0.72);
  border: 1px solid rgba(255, 255, 255, 0.08);
  text-decoration: none !important;
  color: #F5F5F5 !important;
  transition: transform 180ms ease, background 180ms ease, border-color 180ms ease, box-shadow 180ms ease;
}

.studio-chip:hover {
  transform: translateY(-2px);
  background: rgba(42, 171, 238, 0.12);
  border-color: rgba(42, 171, 238, 0.42);
  box-shadow: 0 12px 28px rgba(0, 0, 0, 0.18);
}

.studio-chip strong {
  font-size: 14px;
  font-weight: 700;
}

.studio-chip span {
  color: #A7B0C0;
  font-size: 12px;
  line-height: 1.35;
}

/* Telegram / Instagram post headers above copyable blocks. */
.social-post-header {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  margin: 4px 0 7px;
  padding: 5px 10px;
  border-radius: 10px;
  background: rgba(42, 171, 238, 0.10);
  border: 1px solid rgba(42, 171, 238, 0.18);
  color: #E8F6FF;
  font-size: 13px;
  font-weight: 700;
}

.social-post-header .social-post-icon {
  font-size: 15px;
}

@media (max-width: 760px) {
  #ai-snowman { display: none; }
  .studio-hero { padding: 22px 20px; border-radius: 20px; }
  .studio-chips { grid-template-columns: 1fr; }
}
"""

SNOWMAN_SVG = """
<svg viewBox="0 0 120 150" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <defs>
    <linearGradient id="snow-body" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#FFFFFF"/>
      <stop offset="1" stop-color="#D9E7F5"/>
    </linearGradient>
    <linearGradient id="snow-scarf" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#2AABEE"/>
      <stop offset="1" stop-color="#833AB4"/>
    </linearGradient>
  </defs>
  <ellipse cx="61" cy="142" rx="35" ry="7" fill="rgba(0,0,0,0.28)"/>
  <circle cx="61" cy="108" r="33" fill="url(#snow-body)"/>
  <circle cx="61" cy="72" r="25" fill="url(#snow-body)"/>
  <circle cx="61" cy="43" r="19" fill="url(#snow-body)"/>
  <path d="M50 34 Q61 24 72 34 L69 39 Q61 32 53 39 Z" fill="#1B2735"/>
  <rect x="45" y="27" width="32" height="8" rx="4" fill="#1B2735"/>
  <rect x="43" y="34" width="36" height="5" rx="2.5" fill="#2AABEE"/>
  <circle cx="54" cy="42" r="2.2" fill="#17212B"/>
  <circle cx="68" cy="42" r="2.2" fill="#17212B"/>
  <path d="M61 46 L72 49 L61 52 Z" fill="#F5A623"/>
  <path d="M54 55 Q61 60 68 55" fill="none" stroke="#17212B" stroke-width="1.8" stroke-linecap="round"/>
  <path d="M40 62 Q61 72 82 62 L80 71 Q61 79 42 71 Z" fill="url(#snow-scarf)"/>
  <path d="M78 69 L91 80 L84 83 L75 74 Z" fill="url(#snow-scarf)"/>
  <circle cx="61" cy="87" r="3" fill="#2AABEE"/>
  <circle cx="61" cy="101" r="3" fill="#2AABEE"/>
  <circle cx="61" cy="115" r="3" fill="#2AABEE"/>
  <g class="snowman-arm">
    <path d="M80 76 L104 56" fill="none" stroke="#8B5E3C" stroke-width="4" stroke-linecap="round"/>
    <path d="M96 63 L103 60" fill="none" stroke="#8B5E3C" stroke-width="2.4" stroke-linecap="round"/>
    <path d="M99 68 L108 68" fill="none" stroke="#8B5E3C" stroke-width="2.4" stroke-linecap="round"/>
    <circle cx="105" cy="55" r="3.2" fill="#7DD3FC"/>
  </g>
  <path d="M42 76 L22 58" fill="none" stroke="#8B5E3C" stroke-width="4" stroke-linecap="round"/>
  <path d="M29 64 L22 61" fill="none" stroke="#8B5E3C" stroke-width="2.4" stroke-linecap="round"/>
  <path d="M27 69 L19 69" fill="none" stroke="#8B5E3C" stroke-width="2.4" stroke-linecap="round"/>
  <circle cx="21" cy="57" r="3.2" fill="#F5A623"/>
</svg>
"""

BACKGROUND_COMPONENT = """
<script>
(function () {
  const win = window.parent;
  const doc = win.document;
  if (!doc || doc.getElementById('ai-cosmic-bg')) return;

  const layer = doc.createElement('div');
  layer.id = 'ai-cosmic-bg';
  layer.setAttribute('aria-hidden', 'true');
  layer.innerHTML = '<canvas id="ai-galaxy-canvas"></canvas><canvas id="ai-snow-canvas"></canvas>';
  doc.body.appendChild(layer);

  const snowman = doc.createElement('div');
  snowman.id = 'ai-snowman';
  snowman.setAttribute('aria-hidden', 'true');
  snowman.innerHTML = `__SNOWMAN_SVG__`;
  doc.body.appendChild(snowman);

  const galaxy = doc.getElementById('ai-galaxy-canvas');
  const snow = doc.getElementById('ai-snow-canvas');
  const gtx = galaxy.getContext('2d');
  const stx = snow.getContext('2d');

  let W = 0;
  let H = 0;
  let dpr = 1;
  let mouseX = 0.5;
  let mouseY = 0.5;
  let targetX = 0.5;
  let targetY = 0.5;
  let last = 0;

  const stars = Array.from({ length: 120 }, () => ({
    x: Math.random(),
    y: Math.random(),
    r: 0.35 + Math.random() * 1.35,
    depth: 0.25 + Math.random() * 0.75,
    phase: Math.random() * Math.PI * 2,
    alpha: 0.25 + Math.random() * 0.55
  }));

  const orbits = [
    { rx: 0.38, ry: 0.24, tilt: -0.34, speed: 0.00013, color: 'rgba(42, 171, 238, 0.20)' },
    { rx: 0.29, ry: 0.18, tilt: 0.42, speed: -0.00019, color: 'rgba(131, 58, 180, 0.22)' },
    { rx: 0.21, ry: 0.14, tilt: -0.72, speed: 0.00024, color: 'rgba(245, 96, 64, 0.16)' },
    { rx: 0.15, ry: 0.10, tilt: 0.88, speed: -0.00030, color: 'rgba(245, 245, 245, 0.12)' }
  ];

  const icons = [
    { orbit: 0, phase: 0.15, type: 'telegram', size: 17, color: '#2AABEE' },
    { orbit: 1, phase: 0.55, type: 'instagram', size: 18, color: '#E1306C' },
    { orbit: 2, phase: 0.25, type: 'youtube', size: 17, color: '#FF4D4D' },
    { orbit: 0, phase: 0.62, type: 'tiktok', size: 16, color: '#7DD3FC' },
    { orbit: 1, phase: 0.05, type: 'ai', size: 20, color: '#C084FC' },
    { orbit: 2, phase: 0.78, type: 'ai', size: 15, color: '#7DD3FC' }
  ];

  const flakes = Array.from({ length: 90 }, () => ({
    x: Math.random(),
    y: Math.random(),
    r: 0.8 + Math.random() * 3.1,
    speed: 0.18 + Math.random() * 0.75,
    phase: Math.random() * Math.PI * 2,
    alpha: 0.22 + Math.random() * 0.55
  }));

  function resize() {
    W = win.innerWidth;
    H = win.innerHeight;
    dpr = Math.min(win.devicePixelRatio || 1, 2);
    for (const canvas of [galaxy, snow]) {
      canvas.width = Math.max(1, Math.floor(W * dpr));
      canvas.height = Math.max(1, Math.floor(H * dpr));
      canvas.style.width = W + 'px';
      canvas.style.height = H + 'px';
    }
    gtx.setTransform(dpr, 0, 0, dpr, 0, 0);
    stx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }

  function drawTelegram(ctx, x, y, s, color) {
    ctx.save();
    ctx.translate(x, y);
    ctx.fillStyle = color;
    ctx.beginPath();
    ctx.moveTo(-s * 0.55, s * 0.08);
    ctx.lineTo(s * 0.58, -s * 0.45);
    ctx.lineTo(s * 0.18, s * 0.52);
    ctx.lineTo(s * 0.02, s * 0.12);
    ctx.closePath();
    ctx.fill();
    ctx.restore();
  }

  function drawInstagram(ctx, x, y, s, color) {
    ctx.save();
    ctx.translate(x, y);
    ctx.strokeStyle = color;
    ctx.fillStyle = color;
    ctx.lineWidth = Math.max(1.4, s * 0.10);
    const r = s * 0.58;
    ctx.beginPath();
    ctx.roundRect(-r, -r, r * 2, r * 2, r * 0.28);
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(0, 0, r * 0.43, 0, Math.PI * 2);
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(r * 0.48, -r * 0.48, r * 0.09, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }

  function drawYouTube(ctx, x, y, s, color) {
    ctx.save();
    ctx.translate(x, y);
    ctx.fillStyle = color;
    const r = s * 0.62;
    ctx.beginPath();
    ctx.roundRect(-r, -r * 0.70, r * 2, r * 1.4, r * 0.28);
    ctx.fill();
    ctx.fillStyle = '#0B111E';
    ctx.beginPath();
    ctx.moveTo(-r * 0.16, -r * 0.34);
    ctx.lineTo(r * 0.36, 0);
    ctx.lineTo(-r * 0.16, r * 0.34);
    ctx.closePath();
    ctx.fill();
    ctx.restore();
  }

  function drawTikTok(ctx, x, y, s, color) {
    ctx.save();
    ctx.translate(x, y);
    ctx.strokeStyle = color;
    ctx.fillStyle = color;
    ctx.lineWidth = Math.max(1.8, s * 0.12);
    ctx.lineCap = 'round';
    ctx.beginPath();
    ctx.moveTo(s * 0.12, -s * 0.55);
    ctx.lineTo(s * 0.12, s * 0.28);
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(-s * 0.08, s * 0.34, s * 0.25, 0, Math.PI * 2);
    ctx.fill();
    ctx.beginPath();
    ctx.moveTo(s * 0.12, -s * 0.40);
    ctx.quadraticCurveTo(s * 0.52, -s * 0.30, s * 0.48, s * 0.02);
    ctx.stroke();
    ctx.restore();
  }

  function drawAI(ctx, x, y, s, color) {
    ctx.save();
    ctx.translate(x, y);
    ctx.fillStyle = color;
    ctx.beginPath();
    ctx.moveTo(0, -s * 0.62);
    ctx.quadraticCurveTo(s * 0.12, -s * 0.12, s * 0.62, 0);
    ctx.quadraticCurveTo(s * 0.12, s * 0.12, 0, s * 0.62);
    ctx.quadraticCurveTo(-s * 0.12, s * 0.12, -s * 0.62, 0);
    ctx.quadraticCurveTo(-s * 0.12, -s * 0.12, 0, -s * 0.62);
    ctx.fill();
    ctx.restore();
  }

  const drawIcon = {
    telegram: drawTelegram,
    instagram: drawInstagram,
    youtube: drawYouTube,
    tiktok: drawTikTok,
    ai: drawAI
  };

  function drawStar(ctx, x, y, r, alpha) {
    ctx.beginPath();
    ctx.arc(x, y, r, 0, Math.PI * 2);
    ctx.fillStyle = 'rgba(255, 255, 255, ' + alpha + ')';
    ctx.fill();
  }

  function drawSnowflake(ctx, x, y, r, alpha) {
    if (r < 2.1) {
      ctx.beginPath();
      ctx.arc(x, y, r, 0, Math.PI * 2);
      ctx.fillStyle = 'rgba(255, 255, 255, ' + alpha + ')';
      ctx.fill();
      return;
    }
    ctx.save();
    ctx.translate(x, y);
    ctx.strokeStyle = 'rgba(255, 255, 255, ' + alpha + ')';
    ctx.lineWidth = 0.9;
    ctx.lineCap = 'round';
    for (let i = 0; i < 6; i += 1) {
      const a = (Math.PI / 3) * i;
      ctx.beginPath();
      ctx.moveTo(0, 0);
      ctx.lineTo(Math.cos(a) * r, Math.sin(a) * r);
      ctx.stroke();
    }
    ctx.restore();
  }

  function drawGalaxy(now) {
    gtx.clearRect(0, 0, W, H);
    const cx = W * 0.5 + (mouseX - 0.5) * 36;
    const cy = H * 0.42 + (mouseY - 0.5) * 26;
    const base = Math.min(W, H);

    const glow = gtx.createRadialGradient(cx, cy, 0, cx, cy, base * 0.55);
    glow.addColorStop(0, 'rgba(42, 171, 238, 0.16)');
    glow.addColorStop(0.45, 'rgba(131, 58, 180, 0.08)');
    glow.addColorStop(1, 'rgba(11, 17, 30, 0)');
    gtx.fillStyle = glow;
    gtx.fillRect(0, 0, W, H);

    for (const star of stars) {
      const px = star.x * W + (mouseX - 0.5) * 34 * star.depth;
      const py = star.y * H + (mouseY - 0.5) * 22 * star.depth;
      const twinkle = 0.65 + 0.35 * Math.sin(now * 0.0012 + star.phase);
      drawStar(gtx, px, py, star.r, star.alpha * twinkle);
    }

    const angle = now * 0.00012 + (mouseX - 0.5) * 0.55;
    orbits.forEach((orbit, index) => {
      gtx.save();
      gtx.translate(cx, cy);
      gtx.rotate(orbit.tilt + (mouseY - 0.5) * 0.18);
      gtx.scale(1, orbit.ry / orbit.rx);
      gtx.beginPath();
      gtx.arc(0, 0, orbit.rx * base, 0, Math.PI * 2);
      gtx.strokeStyle = orbit.color;
      gtx.lineWidth = 1;
      gtx.stroke();
      gtx.restore();

      for (const icon of icons) {
        if (icon.orbit !== index) continue;
        const a = icon.phase + now * orbit.speed + angle;
        const rx = orbit.rx * base;
        const ry = orbit.ry * base;
        const ox = Math.cos(a) * rx;
        const oy = Math.sin(a) * ry;
        const tilt = orbit.tilt + (mouseY - 0.5) * 0.18;
        const x = cx + ox * Math.cos(tilt) - oy * Math.sin(tilt);
        const y = cy + ox * Math.sin(tilt) + oy * Math.cos(tilt);
        gtx.save();
        gtx.shadowColor = icon.color;
        gtx.shadowBlur = 14;
        drawIcon[icon.type](gtx, x, y, icon.size, icon.color);
        gtx.restore();
      }
    });
  }

  function drawSnow(now) {
    stx.clearRect(0, 0, W, H);
    const dt = Math.min(2.4, (now - last) / 16.67);
    const wind = (mouseX - 0.5) * 1.25;
    for (const flake of flakes) {
      flake.y += flake.speed * 0.0016 * dt;
      flake.x += (Math.sin(now * 0.00055 + flake.phase) * 0.0009 + wind * 0.0011) * dt;
      if (flake.y > 1.06) {
        flake.y = -0.06;
        flake.x = Math.random();
      }
      if (flake.x > 1.06) flake.x = -0.06;
      if (flake.x < -0.06) flake.x = 1.06;
      drawSnowflake(stx, flake.x * W, flake.y * H, flake.r, flake.alpha);
    }
  }

  function frame(now) {
    mouseX += (targetX - mouseX) * 0.035;
    mouseY += (targetY - mouseY) * 0.035;
    if (!doc.hidden) {
      drawGalaxy(now);
      drawSnow(now);
    }
    last = now;
    win.requestAnimationFrame(frame);
  }

  win.addEventListener('mousemove', (event) => {
    targetX = Math.max(0, Math.min(1, event.clientX / Math.max(1, W)));
    targetY = Math.max(0, Math.min(1, event.clientY / Math.max(1, H)));
  }, { passive: true });
  win.addEventListener('resize', resize);
  resize();
  win.requestAnimationFrame(frame);
})();
</script>
""".replace("__SNOWMAN_SVG__", SNOWMAN_SVG)


def inject_global_styles() -> None:
    """Inject CSS and the fixed winter-galaxy layer once per app shell."""
    st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)
    st.iframe(BACKGROUND_COMPONENT, height=1)

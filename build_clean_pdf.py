import os
import subprocess

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>LokShield Technical Proposal — Regional-Language Phishing Detection System</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap');

  @page {
    size: A4 portrait;
    margin: 14mm 14mm 16mm 14mm;
    @bottom-left {
      content: "LokShield Technical Proposal | Confidential & Proprietary";
      font-family: 'Inter', sans-serif;
      font-size: 7.5pt;
      font-weight: 500;
      color: #94a3b8;
    }
    @bottom-right {
      content: "Page " counter(page) " of " counter(pages);
      font-family: 'Inter', sans-serif;
      font-size: 7.5pt;
      font-weight: 600;
      color: #64748b;
    }
  }

  * {
    box-sizing: border-box;
  }

  body {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    color: #1e293b;
    background-color: #ffffff;
    line-height: 1.45;
    font-size: 9pt;
    margin: 0;
    padding: 0;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }

  /* Document Header / Cover Banner */
  .header-card {
    background: #0f172a;
    border: 1px solid #1e293b;
    border-radius: 8px;
    padding: 20px 24px;
    margin-bottom: 18px;
    color: #ffffff;
    position: relative;
    overflow: hidden;
  }

  .header-card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 3px;
    background: linear-gradient(90deg, #2563eb, #38bdf8, #6366f1);
  }

  .header-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 10px;
  }

  .brand-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(37, 99, 235, 0.15);
    border: 1px solid rgba(56, 189, 248, 0.35);
    color: #38bdf8;
    font-size: 7pt;
    font-weight: 700;
    letter-spacing: 0.8px;
    text-transform: uppercase;
    padding: 2px 8px;
    border-radius: 4px;
    font-family: 'JetBrains Mono', monospace;
  }

  .doc-ref {
    font-family: 'JetBrains Mono', monospace;
    font-size: 7.5pt;
    color: #94a3b8;
  }

  .title-area h1 {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 20pt;
    font-weight: 800;
    letter-spacing: -0.4px;
    margin: 0 0 4px 0;
    color: #f8fafc;
    line-height: 1.15;
  }

  .title-area p {
    font-size: 9.5pt;
    color: #cbd5e1;
    margin: 0 0 14px 0;
    font-weight: 400;
  }

  .meta-row {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
    padding-top: 12px;
    border-top: 1px solid rgba(255, 255, 255, 0.1);
  }

  .meta-col .label {
    display: block;
    font-size: 6.5pt;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.6px;
    color: #94a3b8;
    margin-bottom: 2px;
  }

  .meta-col .val {
    font-size: 8pt;
    font-weight: 600;
    color: #f1f5f9;
  }

  /* Section Titles */
  .section-header {
    display: flex;
    align-items: center;
    gap: 8px;
    margin-top: 18px;
    margin-bottom: 8px;
    padding-bottom: 4px;
    border-bottom: 1.5px solid #e2e8f0;
    break-after: avoid;
    page-break-after: avoid;
  }

  .section-badge {
    background: #0f172a;
    color: #ffffff;
    font-family: 'JetBrains Mono', monospace;
    font-size: 7.5pt;
    font-weight: 700;
    padding: 2px 6px;
    border-radius: 4px;
  }

  .section-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 11.5pt;
    font-weight: 700;
    color: #0f172a;
    letter-spacing: -0.2px;
    margin: 0;
  }

  h3 {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 9.5pt;
    font-weight: 700;
    color: #1e293b;
    margin: 10px 0 4px 0;
    break-after: avoid;
    page-break-after: avoid;
  }

  p {
    margin: 0 0 6px 0;
    color: #334155;
    text-align: justify;
  }

  /* Stat Grid */
  .stat-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    margin: 8px 0 10px 0;
    break-inside: avoid;
    page-break-inside: avoid;
  }

  .stat-box {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-left: 3px solid #2563eb;
    border-radius: 4px;
    padding: 8px 10px;
  }

  .stat-num {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 13pt;
    font-weight: 800;
    color: #0f172a;
    line-height: 1;
    margin-bottom: 2px;
  }

  .stat-desc {
    font-size: 7pt;
    color: #64748b;
    font-weight: 500;
    line-height: 1.25;
  }

  /* Executive Cards */
  .grid-2 {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
    margin: 8px 0;
    break-inside: avoid;
    page-break-inside: avoid;
  }

  .card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 8px 10px;
    break-inside: avoid;
    page-break-inside: avoid;
  }

  .card-header-bar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 4px;
    padding-bottom: 4px;
    border-bottom: 1px solid #f1f5f9;
  }

  .card-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 8.5pt;
    font-weight: 700;
    color: #0f172a;
  }

  .card-tag {
    font-family: 'JetBrains Mono', monospace;
    font-size: 6.5pt;
    font-weight: 600;
    padding: 1px 5px;
    border-radius: 3px;
    background: #f1f5f9;
    color: #475569;
  }

  .card-body {
    font-size: 8pt;
    color: #475569;
    line-height: 1.35;
    margin: 0;
  }

  /* Callout Boxes */
  .callout {
    border-radius: 6px;
    padding: 8px 12px;
    margin: 8px 0;
    break-inside: avoid;
    page-break-inside: avoid;
  }

  .callout-slate {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-left: 3px solid #0f172a;
  }

  .callout-blue {
    background: #f0f7ff;
    border: 1px solid #bfdbfe;
    border-left: 3px solid #2563eb;
  }

  .callout-amber {
    background: #fffbeb;
    border: 1px solid #fde68a;
    border-left: 3px solid #d97706;
  }

  .callout-red {
    background: #fef2f2;
    border: 1px solid #fecaca;
    border-left: 3px solid #dc2626;
  }

  .callout-green {
    background: #f0fdf4;
    border: 1px solid #bbf7d0;
    border-left: 3px solid #16a34a;
  }

  .callout-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 8.5pt;
    font-weight: 700;
    color: #0f172a;
    margin-bottom: 3px;
    display: flex;
    align-items: center;
    gap: 5px;
  }

  .callout-body {
    font-size: 8pt;
    color: #334155;
    line-height: 1.35;
    margin: 0;
  }

  /* High Quality Tables */
  table {
    width: 100%;
    border-collapse: collapse;
    margin: 8px 0;
    font-size: 8pt;
    break-inside: avoid;
    page-break-inside: avoid;
  }

  th {
    background-color: #0f172a;
    color: #f8fafc;
    text-align: left;
    padding: 6px 8px;
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-weight: 600;
    font-size: 7.5pt;
    letter-spacing: 0.3px;
  }

  td {
    padding: 6px 8px;
    border-bottom: 1px solid #e2e8f0;
    color: #334155;
    vertical-align: top;
    line-height: 1.3;
  }

  tr:nth-child(even) td {
    background-color: #f8fafc;
  }

  /* Architecture Diagram Container */
  .arch-box {
    background: #0f172a;
    border-radius: 6px;
    padding: 12px 14px;
    margin: 8px 0;
    color: #ffffff;
    break-inside: avoid;
    page-break-inside: avoid;
  }

  .arch-title {
    font-family: 'JetBrains Mono', monospace;
    font-size: 8pt;
    font-weight: 700;
    color: #38bdf8;
    letter-spacing: 0.5px;
    margin-bottom: 10px;
    text-align: center;
    text-transform: uppercase;
  }

  .arch-grid {
    display: grid;
    grid-template-columns: 1fr auto 1fr auto 1.2fr auto 1fr;
    align-items: center;
    gap: 4px;
  }

  .arch-node {
    background: #1e293b;
    border: 1px solid #334155;
    border-radius: 4px;
    padding: 6px 8px;
    text-align: center;
  }

  .arch-node-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 7.5pt;
    font-weight: 700;
    color: #f8fafc;
    margin-bottom: 2px;
  }

  .arch-node-sub {
    font-family: 'JetBrains Mono', monospace;
    font-size: 6.5pt;
    color: #94a3b8;
    line-height: 1.2;
  }

  .arch-arrow {
    color: #38bdf8;
    font-size: 9pt;
    font-weight: bold;
    text-align: center;
  }

  /* Math Formula Box (Clean HTML/CSS) */
  .formula-card {
    background: #f1f5f9;
    border: 1px solid #cbd5e1;
    border-radius: 4px;
    padding: 8px 12px;
    margin: 6px 0;
    break-inside: avoid;
    page-break-inside: avoid;
  }

  .formula-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 7.5pt;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    color: #475569;
    margin-bottom: 3px;
  }

  .formula-expr {
    font-family: 'JetBrains Mono', monospace;
    font-size: 8.5pt;
    font-weight: 600;
    color: #0f172a;
    margin: 2px 0;
  }

  .formula-legend {
    font-size: 7.5pt;
    color: #475569;
    margin-top: 4px;
    line-height: 1.3;
  }

  /* Tags & Labels */
  .badge {
    display: inline-block;
    padding: 1px 5px;
    border-radius: 3px;
    font-size: 6.5pt;
    font-weight: 600;
    font-family: 'JetBrains Mono', monospace;
    margin-right: 3px;
    margin-bottom: 2px;
  }
  .badge-slate { background: #f1f5f9; color: #334155; border: 1px solid #cbd5e1; }
  .badge-blue  { background: #eff6ff; color: #1d4ed8; border: 1px solid #bfdbfe; }
  .badge-green { background: #f0fdf4; color: #15803d; border: 1px solid #bbf7d0; }
  .badge-red   { background: #fef2f2; color: #b91c1c; border: 1px solid #fecaca; }

  ul, ol {
    margin: 4px 0 8px 0;
    padding-left: 16px;
    color: #334155;
  }

  li {
    margin-bottom: 3px;
    font-size: 8.5pt;
    line-height: 1.35;
  }

  .page-break {
    page-break-before: always;
    break-before: always;
  }
</style>
</head>
<body>

<!-- HEADER BANNER -->
<div class="header-card">
  <div class="header-top">
    <div class="brand-pill">CYBER DEFENSE & INDIC AI PROPOSAL</div>
    <div class="doc-ref">DOC-ID: LS-PROP-2026-V2</div>
  </div>
  <div class="title-area">
    <h1>LokShield (लोकशील्ड)</h1>
    <p>Real-Time Multi-Modal Phishing & Fraud Detection Engine for Regional Languages</p>
  </div>
  <div class="meta-row">
    <div class="meta-col">
      <span class="label">Project Title</span>
      <span class="val">LokShield Engine</span>
    </div>
    <div class="meta-col">
      <span class="label">Core Domain</span>
      <span class="val">Indic NLP & Threat Intel</span>
    </div>
    <div class="meta-col">
      <span class="label">Target Demographic</span>
      <span class="val">500M+ Regional Citizens</span>
    </div>
    <div class="meta-col">
      <span class="label">Architecture Model</span>
      <span class="val">Privacy-First Edge/Cloud</span>
    </div>
  </div>
</div>

<!-- SECTION 1: PROBLEM UNDERSTANDING -->
<div class="section-header">
  <span class="section-badge">01</span>
  <h2 class="section-title">Problem Understanding</h2>
</div>

<p>
  India's digital payment ecosystem processes upwards of 13 billion Unified Payments Interface (UPI) transactions monthly, propelled by deep mobile network penetration into Tier-2, Tier-3, and rural districts. However, this massive transition has exposed millions of first-time digital users to targeted, highly coordinated cyber fraud. Attackers intentionally exploit linguistic barriers, socio-cultural trust, and low technical awareness to execute high-conversion social engineering attacks.
</p>

<div class="stat-grid">
  <div class="stat-box">
    <div class="stat-num">400%+</div>
    <div class="stat-desc">Growth in Indic script and code-mixed smishing attacks over the past 3 years.</div>
  </div>
  <div class="stat-box">
    <div class="stat-num">84%</div>
    <div class="stat-desc">Regional smartphone users unable to identify spoofed domain structures.</div>
  </div>
  <div class="stat-box">
    <div class="stat-num">&lt; 5%</div>
    <div class="stat-desc">Legacy enterprise security engines with native code-mixed Indic NLP support.</div>
  </div>
</div>

<h3>1.1 Vulnerability Matrix of Regional Digital Citizens</h3>
<p>
  Existing security products (e.g., standard browser reputation feeds, email spam filters, and endpoint defenders) were engineered primarily for standard English vocabulary and Latin alphabet domains. When applied to regional users, they fail against four distinct threat dynamics:
</p>

<div class="grid-2">
  <div class="card">
    <div class="card-header-bar">
      <span class="card-title">1. Code-Mixed Script Manipulation</span>
      <span class="card-tag">NLP EVASION</span>
    </div>
    <p class="card-body">
      Scammers craft lures combining Latin and native scripts (Hinglish, Tanglish, Banglish—e.g., <em>"Aapka SBI KYC update pending hai, 24 ghante me link dabayein nahi to account suspend hoga"</em>). Legacy NLP filters categorize such transliterations as unstructured noise or low-threat text.
    </p>
  </div>
  <div class="card">
    <div class="card-header-bar">
      <span class="card-title">2. Socio-Cultural Urgency Exploitation</span>
      <span class="card-tag">PSYCHOLOGICAL</span>
    </div>
    <p class="card-body">
      Regional victims exhibit high deference to authority figures (e.g., State Electricity Boards, Income Tax Dept, PM-Kisan Yojana, Postal Services). Threat actors induce immediate panic regarding utility disconnection or legal arrest to bypass rational scrutiny.
    </p>
  </div>
  <div class="card">
    <div class="card-header-bar">
      <span class="card-title">3. Identifier & Visual Homograph Illiteracy</span>
      <span class="card-tag">TECHNICAL GAP</span>
    </div>
    <p class="card-body">
      Users cannot parse Top-Level Domains (TLDs) or detect Internationalized Domain Name (IDN) homoglyphs (such as Cyrillic/Indic characters visually indistinguishable from Latin characters in spoofed bank URLs).
    </p>
  </div>
  <div class="card">
    <div class="card-header-bar">
      <span class="card-title">4. Inaccessible Warning UX</span>
      <span class="card-tag">ACCESSIBILITY</span>
    </div>
    <p class="card-body">
      Technical error codes (e.g., <em>"SSL_ERROR_BAD_CERT_DOMAIN"</em> or <em>"Deceptive Site Ahead"</em>) are displayed exclusively in English text without audio guidance, leaving semi-literate and elderly users completely unprotected.
    </p>
  </div>
</div>

<div class="callout callout-red">
  <div class="callout-title">Primary Attack Vectors Targeting Regional Populations</div>
  <div class="callout-body">
    <strong>• Regional Smishing (SMS):</strong> Fake bank KYC reminders, electricity bill suspension threats, and lottery prize links.<br>
    <strong>• Voice Call Vishing:</strong> Impersonators speaking regional dialects directing victims to download remote desktop apps.<br>
    <strong>• Malicious WhatsApp APKs:</strong> Deceptive APK files (e.g., <em>"PM-Yojana-Update.apk"</em>) stealing SMS OTPs and banking credentials.<br>
    <strong>• Deceptive QR Codes:</strong> Dynamic QR codes crafted to initiate reverse-charge transfers on UPI payment apps.
  </div>
</div>

<!-- SECTION 2: PROPOSED SOLUTION -->
<div class="section-header">
  <span class="section-badge">02</span>
  <h2 class="section-title">Proposed Solution: LokShield</h2>
</div>

<p>
  <strong>LokShield</strong> is an intelligent, multi-modal, privacy-first cybersecurity system engineered to detect, intercept, and explain regional phishing attacks in real time. Operating as a hybrid on-device and cloud security layer, LokShield shields users across messaging apps, SMS, incoming voice calls, and web browsers.
</p>

<div class="grid-2">
  <div class="card">
    <div class="card-header-bar">
      <span class="card-title">Indic Multilingual AI Core</span>
      <span class="card-tag">AI / NLP</span>
    </div>
    <p class="card-body">
      Fine-tuned transformer models (IndicBERT & XLM-RoBERTa) capable of parsing 12+ Indian scripts, code-mixed transliterations, and dialect-specific urgency triggers with high classification precision.
    </p>
  </div>
  <div class="card">
    <div class="card-header-bar">
      <span class="card-title">Voice-Guided Native UX (LokVani)</span>
      <span class="card-tag">ACCESSIBILITY</span>
    </div>
    <p class="card-body">
      Converts complex threat telemetry into clear, localized audio warnings in the user's native language (Hindi, Tamil, Telugu, Marathi, etc.), coupled with visual traffic-light security indicators.
    </p>
  </div>
  <div class="card">
    <div class="card-header-bar">
      <span class="card-title">On-Device Edge Privacy Guard</span>
      <span class="card-tag">PRIVACY</span>
    </div>
    <p class="card-body">
      Executes quantized 4MB ONNX models locally on smartphones to evaluate incoming messages, guaranteeing that private SMS and personal conversations never leave the user's handset.
    </p>
  </div>
  <div class="card">
    <div class="card-header-bar">
      <span class="card-title">Community Defense Registry (LokNet)</span>
      <span class="card-tag">THREAT INTEL</span>
    </div>
    <p class="card-body">
      Decentralized threat intelligence feed that aggregates localized scam templates, malicious APK hashes, and fraudulent UPI IDs, synchronizing bidirectional updates with CERT-In and state cyber cells.
    </p>
  </div>
</div>

<!-- SECTION 3: SYSTEM ARCHITECTURE -->
<div class="page-break"></div>
<div class="section-header">
  <span class="section-badge">03</span>
  <h2 class="section-title">System Architecture</h2>
</div>

<p>
  LokShield implements a low-latency 4-tier microservices pipeline designed for high concurrency (&gt;10,000 req/sec) and sub-120ms total analysis response time.
</p>

<div class="arch-box">
  <div class="arch-title">LokShield End-to-End Threat Processing Pipeline</div>
  <div class="arch-grid">
    <div class="arch-node">
      <div class="arch-node-title">1. Client Layer</div>
      <div class="arch-node-sub">Android Service<br>Browser Ext (MV3)<br>WhatsApp Gateway</div>
    </div>
    <div class="arch-arrow">➔</div>
    <div class="arch-node">
      <div class="arch-node-title">2. Ingestion & Sanitization</div>
      <div class="arch-node-sub">Script Standardizer<br>Indic OCR (EasyOCR)<br>Whisper-Indic STT</div>
    </div>
    <div class="arch-arrow">➔</div>
    <div class="arch-node">
      <div class="arch-node-title">3. Multi-Tier Threat Engine</div>
      <div class="arch-node-sub">Tier 1: Heuristics & DNS<br>Tier 2: IndicBERT NLP<br>Tier 3: Vision & Homograph<br>Tier 4: Composite Risk Matrix</div>
    </div>
    <div class="arch-arrow">➔</div>
    <div class="arch-node">
      <div class="arch-node-title">4. Native UX Layer</div>
      <div class="arch-node-sub">Spoken Dialect Audio<br>Traffic-Light Overlay<br>1-Tap Incident Report</div>
    </div>
  </div>
</div>

<h3>3.1 Subsystem Technical Specifications</h3>
<ul>
  <li><strong>Data Ingestion & Normalization:</strong> The Android client intercepts notifications via <code>NotificationListenerService</code> without modifying underlying applications. Transliterated text is normalized into standard phonetics using custom Indic mapping tables. Visual content (screenshots/posters) is parsed via GPU-accelerated Indic OCR.</li>
  <li><strong>Tier 1: Domain Heuristics & Blacklist Lookups (&lt;15ms):</strong> Resolves obfuscated shortlinks (bit.ly, t.co), performs DNS reputation checks, validates SSL issuer chains, and queries CERT-In/LokNet live blacklists.</li>
  <li><strong>Tier 2: Indic NLP & Semantic Intent Classification (&lt;50ms):</strong> Evaluates message intent vectors (Account Freeze, KYC Deadline, Prize Money, Authority Impersonation) using fine-tuned <code>IndicBERT</code>.</li>
  <li><strong>Tier 3: Computer Vision & IDN Homograph Analysis (&lt;70ms):</strong> Detects mixed-script Unicode spoofing and compares rendered page layout against authentic banking UI templates using MobileNetV3 visual embeddings.</li>
  <li><strong>Tier 4: Multi-Vector Risk Scoring:</strong> Generates a unified risk score to trigger proportionate user actions.</li>
</ul>

<div class="formula-card">
  <div class="formula-title">Mathematical Risk Index Formulation</div>
  <div class="formula-expr">Risk Index (R) = 0.35 &times; S_Domain + 0.30 &times; S_IndicNLP + 0.20 &times; S_Visual + 0.15 &times; S_Urgency</div>
  <div class="formula-legend">
    Where <strong>S_Domain</strong> represents DNS/reputation anomaly score, <strong>S_IndicNLP</strong> is the semantic scam probability, <strong>S_Visual</strong> is the visual layout similarity to known phishing kits, and <strong>S_Urgency</strong> measures coercive psychological keywords. If <strong>R &ge; 75</strong>, high-severity voice and visual blocking is enforced.
  </div>
</div>

<!-- SECTION 4: KEY FEATURES -->
<div class="section-header">
  <span class="section-badge">04</span>
  <h2 class="section-title">Key Features</h2>
</div>

<table>
  <thead>
    <tr>
      <th style="width: 26%;">Feature Module</th>
      <th style="width: 44%;">Technical Implementation</th>
      <th style="width: 30%;">Operational Benefit</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Indic Code-Mixed Smishing Guard</strong></td>
      <td>Real-time transformer NLP scanning for Hinglish, Tanglish, Devanagari, Tamil, and Telugu messages.</td>
      <td>Stops localized phishing lures that bypass standard keyword filters.</td>
    </tr>
    <tr>
      <td><strong>Voice Alert System (LokVani)</strong></td>
      <td>On-device Indic Text-to-Speech synthesis outputting spoken warnings in 10+ regional dialects.</td>
      <td>Enables immediate protection for illiterate and non-tech-savvy users.</td>
    </tr>
    <tr>
      <td><strong>IDN Homograph & Typosquat Blocker</strong></td>
      <td>Identifies Cyrillic/Indic homoglyphs and calculates Levenshtein distances against registered bank domains.</td>
      <td>Prevents credential harvesting on look-alike banking portals.</td>
    </tr>
    <tr>
      <td><strong>Android Floating Shield Overlay</strong></td>
      <td>Utilizes Android Accessibility API to render non-intrusive safety badges directly over SMS and messaging apps.</td>
      <td>Contextual security without requiring manual app switching.</td>
    </tr>
    <tr>
      <td><strong>Malicious APK & QR Code Scanner</strong></td>
      <td>Statically analyzes shared Android packages for risky permissions and verifies UPI QR recipient signatures.</td>
      <td>Neutralizes remote-access trojans (AnyDesk fraud) and payment fraud.</td>
    </tr>
    <tr>
      <td><strong>Offline Edge Scanner Mode</strong></td>
      <td>Quantized 4MB ONNX model running entirely on-device for instant offline heuristics and intent checks.</td>
      <td>Maintains zero-latency defense and privacy even in low-connectivity areas.</td>
    </tr>
  </tbody>
</table>

<!-- SECTION 5: TECHNOLOGY STACK -->
<div class="page-break"></div>
<div class="section-header">
  <span class="section-badge">05</span>
  <h2 class="section-title">Technology Stack</h2>
</div>

<div class="grid-2">
  <div class="card">
    <div class="card-header-bar">
      <span class="card-title">Client Layer & Accessibility</span>
      <span class="card-tag">FRONTEND</span>
    </div>
    <p class="card-body">
      <span class="badge badge-slate">Flutter</span> Cross-platform mobile framework (Android/iOS)<br>
      <span class="badge badge-slate">Manifest V3</span> High-performance browser extension (Chrome/Edge/Brave)<br>
      <span class="badge badge-slate">Android Native</span> AccessibilityService & NotificationListenerService
    </p>
  </div>
  <div class="card">
    <div class="card-header-bar">
      <span class="card-title">API Gateway & Microservices</span>
      <span class="card-tag">BACKEND</span>
    </div>
    <p class="card-body">
      <span class="badge badge-blue">Python FastAPI</span> Asynchronous ML inference execution<br>
      <span class="badge badge-blue">Golang Gateway</span> High-throughput routing & authentication (&gt;10k RPS)<br>
      <span class="badge badge-blue">Redis 7.x</span> In-memory threat caching with sub-2ms lookup latency
    </p>
  </div>
  <div class="card">
    <div class="card-header-bar">
      <span class="card-title">AI, Machine Learning & NLP</span>
      <span class="card-tag">INTELLIGENCE</span>
    </div>
    <p class="card-body">
      <span class="badge badge-green">IndicBERT / XLM-RoBERTa</span> Code-mixed Indic NLP models<br>
      <span class="badge badge-green">ONNX Runtime / TFLite</span> 4-bit quantized on-device inference<br>
      <span class="badge badge-green">Whisper-Indic</span> Low-latency speech-to-text for vishing detection<br>
      <span class="badge badge-green">Coqui TTS</span> Localized dialect voice alert generation
    </p>
  </div>
  <div class="card">
    <div class="card-header-bar">
      <span class="card-title">Data, Infrastructure & Security</span>
      <span class="card-tag">INFRASTRUCTURE</span>
    </div>
    <p class="card-body">
      <span class="badge badge-slate">PostgreSQL</span> ACID-compliant threat telemetry storage<br>
      <span class="badge badge-slate">Qdrant Vector DB</span> Vector similarity search for scam patterns<br>
      <span class="badge badge-slate">Docker & Kubernetes</span> Container orchestration on sovereign cloud<br>
      <span class="badge badge-slate">AES-256 / SHA-256</span> End-to-end zero-knowledge telemetry encryption
    </p>
  </div>
</div>

<!-- SECTION 6: IMPLEMENTATION PLAN -->
<div class="section-header">
  <span class="section-badge">06</span>
  <h2 class="section-title">Implementation Plan</h2>
</div>

<p>
  The LokShield engineering lifecycle is organized into four sequential, milestone-driven phases engineered to progress from foundational Indic NLP curation to full-scale national deployment.
</p>

<table>
  <thead>
    <tr>
      <th style="width: 28%;">Implementation Phase</th>
      <th style="width: 48%;">Core Engineering & Technical Deliverables</th>
      <th style="width: 24%;">Phase Milestone Target</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Phase 1: Data Curation & Indic NLP Pipeline</strong></td>
      <td>
        • Aggregate and annotate 250,000+ regional phishing SMS/WhatsApp samples.<br>
        • Build transliteration mapping dictionaries for Hinglish, Tanglish, and Banglish.<br>
        • Fine-tune IndicBERT and XLM-RoBERTa for urgency and fraud intent classification.<br>
        • Validate baseline classification accuracy on out-of-distribution regional dialect datasets.
      </td>
      <td>
        <span class="badge badge-green">IndicNLP Engine v1.0</span><br>
        Classification F1 &gt; 0.94
      </td>
    </tr>
    <tr>
      <td><strong>Phase 2: Core Backend Engine & Detection Services</strong></td>
      <td>
        • Architect high-throughput FastAPI microservices and automated URL unshortener.<br>
        • Implement IDN homograph parser and domain Levenshtein distance analyzer.<br>
        • Integrate OpenCV visual template matcher to detect cloned banking login portals.<br>
        • Deploy Qdrant vector database for real-time scam pattern similarity indexing.
      </td>
      <td>
        <span class="badge badge-blue">Detection Microservices</span><br>
        Pipeline Latency &lt; 100ms
      </td>
    </tr>
    <tr>
      <td><strong>Phase 3: Client Applications & Voice UX Integration</strong></td>
      <td>
        • Develop native Android background service with floating traffic-light overlay.<br>
        • Integrate Indic TTS for instant native-language spoken voice warnings (LokVani).<br>
        • Build Manifest V3 browser extension for desktop and mobile web protection.<br>
        • Quantize NLP models into 4MB ONNX format for on-device offline edge scanning.
      </td>
      <td>
        <span class="badge badge-blue">LokShield Client Beta</span><br>
        Android & Web Extension
      </td>
    </tr>
    <tr>
      <td><strong>Phase 4: Field Testing, LokNet & Scaled Deployment</strong></td>
      <td>
        • Conduct field pilot across 5,000 regional digital users in Uttar Pradesh and Tamil Nadu.<br>
        • Launch the decentralized "LokNet" crowdsourced threat registry.<br>
        • Establish bidirectional threat intelligence sharing APIs with CERT-In and state cyber cells.<br>
        • Complete independent security audit, penetration testing, and production rollout.
      </td>
      <td>
        <span class="badge badge-green">National Public Release</span><br>
        CERT-In Feed Integration
      </td>
    </tr>
  </tbody>
</table>

<!-- EXPANDED STRATEGIC IMPACT & CATCHY CONCLUSION -->
<div class="grid-2" style="margin-top: 10px;">
  <div class="card">
    <div class="card-header-bar">
      <span class="card-title">Key Performance Indicators (KPIs)</span>
      <span class="card-tag">METRICS</span>
    </div>
    <p class="card-body">
      <strong>• Detection Precision:</strong> &gt; 98.2% on regional Indic smishing campaigns.<br>
      <strong>• End-to-End Latency:</strong> &lt; 120ms total analysis time per incoming alert.<br>
      <strong>• False Positive Rate:</strong> &lt; 0.3% to prevent alert fatigue among users.<br>
      <strong>• On-Device Resource Footprint:</strong> &lt; 25MB RAM, &lt; 1.5% daily battery impact.
    </p>
  </div>
  <div class="card">
    <div class="card-header-bar">
      <span class="card-title">Ecosystem Defensibility</span>
      <span class="card-tag">INNOVATION</span>
    </div>
    <p class="card-body">
      <strong>• Proprietary Indic Corpus:</strong> Continuous crowdsourced training via LokNet.<br>
      <strong>• Voice-First UX Paradigm:</strong> Bridges the digital literacy gap permanently.<br>
      <strong>• Zero-Knowledge Edge Privacy:</strong> User messages remain strictly on-device.<br>
      <strong>• Sovereign Cyber Readiness:</strong> Built to align with Indian regulatory mandates.
    </p>
  </div>
</div>

<div class="callout callout-blue" style="margin-top: 8px;">
  <div class="callout-title">Strategic Vision: Digital Sovereignty & Financial Safety for the Next Half Billion</div>
  <div class="callout-body">
    LokShield bridges the critical security divide in emerging digital economies. By uniting cutting-edge Indic natural language processing with voice-guided native alerts and a privacy-preserving edge architecture, LokShield transforms cybersecurity from an exclusive, English-centric privilege into an accessible, universal shield for every citizen.
  </div>
</div>

</body>
</html>
"""

with open("LokShield_Proposal.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("LokShield_Proposal.html updated with clean, professional template!")

edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
pdf_path = os.path.abspath("LokShield_Proposal.pdf")
html_path = os.path.abspath("LokShield_Proposal.html")

cmd = [
    edge_path,
    "--headless",
    "--disable-gpu",
    "--print-to-pdf=" + pdf_path,
    "--no-pdf-header-footer",
    html_path
]

res = subprocess.run(cmd, capture_output=True, text=True)
print("Edge PDF Return code:", res.returncode)
print("PDF created at:", pdf_path)

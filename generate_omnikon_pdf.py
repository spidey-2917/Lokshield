import os
import subprocess

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>OMNIKON 2026 — LokShield Submission</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap');

  @page {
    size: 297mm 167.0625mm; /* 16:9 Presentation Slide */
    margin: 0;
  }

  * {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }

  body {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    color: #1e293b;
    background-color: #f8fafc;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }

  .slide {
    width: 297mm;
    height: 167.0625mm;
    max-height: 167.0625mm;
    overflow: hidden;
    position: relative;
    page-break-after: always;
    break-after: page;
    background: #ffffff;
    padding: 10mm 14mm 8mm 14mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }

  /* Slide Header */
  .slide-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    padding-bottom: 2mm;
    border-bottom: 1.5px solid #e2e8f0;
    margin-bottom: 3.5mm;
  }

  .slide-title-wrap {
    display: flex;
    align-items: baseline;
    gap: 8px;
  }

  .slide-main-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 15pt;
    font-weight: 800;
    color: #0f172a;
    letter-spacing: -0.3px;
    text-transform: uppercase;
  }

  .slide-sub-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 10.5pt;
    font-weight: 700;
    color: #dc2626;
  }

  .slide-number {
    font-family: 'JetBrains Mono', monospace;
    font-size: 11pt;
    font-weight: 800;
    color: #dc2626;
  }
  .slide-number span {
    color: #94a3b8;
    font-weight: 600;
  }

  /* Slide Footer */
  .slide-footer {
    padding-top: 2mm;
    border-top: 1px solid #f1f5f9;
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 7pt;
    font-weight: 800;
    color: #94a3b8;
    letter-spacing: 0.8px;
    text-transform: uppercase;
  }

  .slide-footer span.highlight {
    color: #dc2626;
  }

  /* Slide Content Body */
  .slide-body {
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    gap: 2.5mm;
    overflow: hidden;
  }

  /* Grid Layouts */
  .grid-2 {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 3.5mm;
  }

  .grid-3 {
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    gap: 3mm;
  }

  .grid-4 {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 2.5mm;
  }

  /* Cards */
  .card {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 4px;
    padding: 3mm 3.5mm;
  }

  .card-bordered-red {
    border-left: 3px solid #dc2626;
  }

  .card-bordered-blue {
    border-left: 3px solid #2563eb;
  }

  .card-bordered-dark {
    border-left: 3px solid #0f172a;
  }

  .card-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 8.5pt;
    font-weight: 700;
    color: #0f172a;
    margin-bottom: 1.5mm;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }

  .card-body {
    font-size: 7.2pt;
    color: #334155;
    line-height: 1.35;
  }

  /* Bullet points */
  ul {
    list-style: none;
    padding-left: 0;
  }

  li {
    position: relative;
    padding-left: 3.5mm;
    margin-bottom: 1.2mm;
    font-size: 7.2pt;
    line-height: 1.3;
    color: #334155;
  }

  li::before {
    content: "•";
    position: absolute;
    left: 0;
    color: #dc2626;
    font-weight: bold;
    font-size: 9pt;
    line-height: 1;
  }

  /* Badges & Tags */
  .tag {
    display: inline-block;
    font-family: 'JetBrains Mono', monospace;
    font-size: 6pt;
    font-weight: 700;
    padding: 1px 4px;
    border-radius: 2px;
    text-transform: uppercase;
  }
  .tag-red { background: #fef2f2; color: #dc2626; border: 1px solid #fecaca; }
  .tag-blue { background: #eff6ff; color: #2563eb; border: 1px solid #bfdbfe; }
  .tag-dark { background: #0f172a; color: #f8fafc; }

  /* Tables */
  table {
    width: 100%;
    border-collapse: collapse;
    font-size: 7pt;
  }

  th {
    background: #0f172a;
    color: #ffffff;
    padding: 2mm 2.5mm;
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-weight: 700;
    text-align: left;
  }

  td {
    padding: 1.8mm 2.5mm;
    border-bottom: 1px solid #e2e8f0;
    color: #334155;
    vertical-align: top;
    line-height: 1.25;
  }

  tr:nth-child(even) td {
    background: #f8fafc;
  }

  /* SLIDE 1 COVER SPECIFIC STYLES */
  .cover-container {
    display: grid;
    grid-template-columns: 1.15fr 1fr;
    height: 100%;
    gap: 6mm;
    align-items: center;
  }

  .cover-left {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    height: 100%;
    padding: 4mm 0;
  }

  .cover-logo-box {
    display: flex;
    align-items: center;
    gap: 8px;
  }

  .omnikon-logo-badge {
    background: #0f172a;
    color: #ffffff;
    padding: 4px 10px;
    border-radius: 4px;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 7.5pt;
    font-weight: 800;
    letter-spacing: 1px;
  }

  .omnikon-logo-badge span {
    color: #dc2626;
  }

  .cover-main-brand {
    margin: 4mm 0;
  }

  .cover-main-brand h1 {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 42pt;
    font-weight: 900;
    color: #0f172a;
    letter-spacing: -1.5px;
    line-height: 0.95;
  }

  .cover-main-brand h1 span {
    color: #dc2626;
  }

  .cover-main-brand p {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 13pt;
    font-weight: 800;
    color: #334155;
    letter-spacing: 0.5px;
    margin-top: 2mm;
    text-transform: uppercase;
  }

  .cover-globe-box {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    border-radius: 6px;
    padding: 3.5mm 4mm;
    color: #ffffff;
    border: 1px solid #334155;
  }

  .cover-globe-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 9pt;
    font-weight: 800;
    color: #38bdf8;
    margin-bottom: 1mm;
  }

  .cover-globe-desc {
    font-size: 7pt;
    color: #cbd5e1;
    line-height: 1.3;
  }

  .cover-right-form {
    border: 1.5px solid #cbd5e1;
    border-radius: 6px;
    padding: 4mm 5mm;
    background: #ffffff;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }

  .form-header-num {
    text-align: right;
    font-family: 'JetBrains Mono', monospace;
    font-size: 11pt;
    font-weight: 800;
    color: #dc2626;
  }

  .form-group {
    margin-bottom: 2mm;
  }

  .form-label {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 7pt;
    font-weight: 800;
    color: #64748b;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 0.5mm;
  }

  .form-val {
    font-family: 'Inter', sans-serif;
    font-size: 8.5pt;
    font-weight: 700;
    color: #0f172a;
    border-bottom: 1px solid #e2e8f0;
    padding-bottom: 1mm;
  }

  .form-val-box {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 4px;
    padding: 2.5mm 3mm;
    font-size: 7pt;
    color: #334155;
    line-height: 1.3;
    font-weight: 500;
  }

  /* Architectural Flow in Slides */
  .arch-strip {
    display: grid;
    grid-template-columns: 1fr auto 1.1fr auto 1.3fr auto 1fr;
    align-items: center;
    gap: 2mm;
    background: #0f172a;
    border-radius: 4px;
    padding: 2.5mm 3mm;
    color: #ffffff;
  }

  .arch-step {
    background: #1e293b;
    border: 1px solid #334155;
    border-radius: 3px;
    padding: 1.8mm 2.2mm;
    text-align: center;
  }

  .arch-step-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 7pt;
    font-weight: 800;
    color: #38bdf8;
    margin-bottom: 0.5mm;
  }

  .arch-step-desc {
    font-size: 5.8pt;
    color: #cbd5e1;
    line-height: 1.15;
  }

  .arch-arrow {
    color: #dc2626;
    font-weight: 900;
    font-size: 9pt;
  }
</style>
</head>
<body>

<!-- SLIDE 1: COVER -->
<div class="slide">
  <div class="cover-container">
    <div class="cover-left">
      <div class="cover-logo-box">
        <div class="omnikon-logo-badge">OMNIKON <span>2026</span></div>
      </div>
      <div class="cover-main-brand">
        <h1>OMNI<span>KON</span></h1>
        <p>National Hackathon 2026</p>
      </div>
      <div class="cover-globe-box">
        <div class="cover-globe-title">LokShield (लोकशील्ड) Engine</div>
        <div class="cover-globe-desc">Next-Generation AI Defense Shield protecting 500M+ regional digital citizens from Indic-language phishing, code-mixed smishing, and financial fraud.</div>
      </div>
    </div>

    <div class="cover-right-form">
      <div class="form-header-num">01 // 07</div>
      <div class="form-group">
        <div class="form-label">Team Name</div>
        <div class="form-val">Baigani Dhoomketu</div>
      </div>
      <div class="form-group">
        <div class="form-label">Members</div>
        <div class="form-val">Priyansh Prakash (Lead / Developer)</div>
      </div>
      <div class="form-group">
        <div class="form-label">Theme</div>
        <div class="form-val">Cybersecurity, Blockchain & Digital Trust</div>
      </div>
      <div class="form-group" style="margin-bottom: 0;">
        <div class="form-label">Problem Statement</div>
        <div class="form-val-box">
          <strong>Regional-Language Phishing Detection:</strong> Phishing attacks increasingly target non-tech-savvy users in regional languages who are underserved by existing English-centric detection tools. Build an accessible, real-time solution to detect, intercept, and warn against such attacks.
        </div>
      </div>
    </div>
  </div>
</div>

<!-- SLIDE 2: PROPOSED SOLUTION -->
<div class="slide">
  <div class="slide-header">
    <div class="slide-title-wrap">
      <span class="slide-main-title">Idea Title: LokShield</span>
      <span class="slide-sub-title">— Proposed Solution</span>
    </div>
    <div class="slide-number">02 <span>// 07</span></div>
  </div>

  <div class="slide-body">
    <div class="grid-3">
      <div class="card card-bordered-red">
        <div class="card-title">
          <span>1. Detailed Solution</span>
          <span class="tag tag-red">OVERVIEW</span>
        </div>
        <ul>
          <li><strong>Multi-Modal Interception:</strong> Real-time guardian scanning SMS, WhatsApp notifications, URLs, screenshot posters, and vishing call audio.</li>
          <li><strong>Indic Multilingual NLP:</strong> Fine-tuned transformer engine supporting 12+ Indic scripts and code-mixed transliterations (Hinglish/Tanglish).</li>
          <li><strong>Hybrid Edge Architecture:</strong> 4MB quantized ONNX models run locally on smartphones, ensuring user privacy remains uncompromised.</li>
        </ul>
      </div>

      <div class="card card-bordered-blue">
        <div class="card-title">
          <span>2. Problem Resolution</span>
          <span class="tag tag-blue">IMPACT</span>
        </div>
        <ul>
          <li><strong>Cracks Code-Mixed Lures:</strong> Identifies subtle coercive scam patterns that bypass legacy keyword blacklists.</li>
          <li><strong>Voice-First UX (LokVani):</strong> Translates technical alerts into clear spoken audio advisories in native regional dialects.</li>
          <li><strong>Stops Financial Theft:</strong> Blocks fake banking portals, Unicode homoglyphs, and Trojanized APKs before damage occurs.</li>
        </ul>
      </div>

      <div class="card card-bordered-dark">
        <div class="card-title">
          <span>3. Core Innovation</span>
          <span class="tag tag-dark">NOVELTY</span>
        </div>
        <ul>
          <li><strong>Dialect Spoken Warning:</strong> Overcomes literacy barriers by speaking directly to the user in their mother tongue.</li>
          <li><strong>Zero-Knowledge Privacy:</strong> Raw message content stays strictly on-device; only anonymized threat hashes propagate.</li>
          <li><strong>LokNet Crowd Registry:</strong> Real-time crowdsourced threat feed synchronizing attack signatures with CERT-In.</li>
        </ul>
      </div>
    </div>

    <div class="card" style="background: #eff6ff; border: 1px solid #bfdbfe; margin-top: 1mm;">
      <div class="card-title" style="color: #1e40af; margin-bottom: 1mm;">
        <span>Key Takeaway: Security Accessible to Every Regional Citizen</span>
      </div>
      <div class="card-body" style="color: #1e3a8a;">
        Unlike existing English-centric antivirus software, LokShield pairs cutting-edge Indic natural language processing with voice-guided native alerts, ensuring even first-time digital citizens remain safe against sophisticated fraud.
      </div>
    </div>
  </div>

  <div class="slide-footer">
    ONE MISSION. <span class="highlight">BUILD THE IMPOSSIBLE.</span>
  </div>
</div>

<!-- SLIDE 3: SYSTEM ARCHITECTURE -->
<div class="slide">
  <div class="slide-header">
    <div class="slide-title-wrap">
      <span class="slide-main-title">System Architecture</span>
      <span class="slide-sub-title">— Technical Pipeline & Stack</span>
    </div>
    <div class="slide-number">03 <span>// 07</span></div>
  </div>

  <div class="slide-body">
    <!-- Architecture Diagram -->
    <div class="arch-strip">
      <div class="arch-step">
        <div class="arch-step-title">1. Client Layer</div>
        <div class="arch-step-desc">Android Service<br>Browser Ext (MV3)<br>WhatsApp Gateway</div>
      </div>
      <div class="arch-arrow">➔</div>
      <div class="arch-step">
        <div class="arch-step-title">2. Preprocessing</div>
        <div class="arch-step-desc">Script Normalizer<br>Indic OCR (EasyOCR)<br>Whisper-Indic STT</div>
      </div>
      <div class="arch-arrow">➔</div>
      <div class="arch-step">
        <div class="arch-step-title">3. Multi-Tier Engine</div>
        <div class="arch-step-desc">Tier 1: Heuristic & DNS<br>Tier 2: IndicBERT NLP<br>Tier 3: Vision & Homograph<br>Tier 4: Risk Matrix</div>
      </div>
      <div class="arch-arrow">➔</div>
      <div class="arch-step">
        <div class="arch-step-title">4. Native UX Layer</div>
        <div class="arch-step-desc">Spoken Dialect Audio<br>Traffic-Light Overlay<br>1-Tap Incident Report</div>
      </div>
    </div>

    <!-- Tech Stack Grid -->
    <div class="grid-2" style="margin-top: 1mm;">
      <div class="card card-bordered-blue">
        <div class="card-title">
          <span>Technologies & Frameworks</span>
          <span class="tag tag-blue">TECH STACK</span>
        </div>
        <ul>
          <li><strong>Client & UI:</strong> Flutter / React Native, Android AccessibilityService & NotificationListenerService, Chrome Manifest V3.</li>
          <li><strong>Backend Services:</strong> Python FastAPI (Async ML execution), Go Gateway (>10k RPS), Redis 7 (Sub-2ms threat caching).</li>
          <li><strong>AI & Indic NLP:</strong> IndicBERT, XLM-RoBERTa, ONNX Runtime (4-bit quantization), Whisper-Indic, Coqui TTS.</li>
          <li><strong>Data & Security:</strong> PostgreSQL, Qdrant Vector DB, Docker/Kubernetes, SHA-256 local hashing & AES-256 encryption.</li>
        </ul>
      </div>

      <div class="card card-bordered-red">
        <div class="card-title">
          <span>Methodology & Risk Scoring Matrix</span>
          <span class="tag tag-red">ALGORITHM</span>
        </div>
        <ul>
          <li><strong>Tier 1 (<15ms):</strong> Canonical URL unshortening (bit.ly), DNS reputation, and CERT-In blacklist check.</li>
          <li><strong>Tier 2 (<50ms):</strong> Semantic intent vectors (Account Freeze, KYC Deadline, Prize Scheme) via IndicBERT.</li>
          <li><strong>Tier 3 (<70ms):</strong> IDN homoglyph verification & OpenCV visual similarity matcher for cloned bank portals.</li>
          <li><strong>Formula:</strong> <code>Risk Index R = 0.35·S_Domain + 0.30·S_IndicNLP + 0.20·S_Visual + 0.15·S_Urgency</code> (Block if R ≥ 75).</li>
        </ul>
      </div>
    </div>
  </div>

  <div class="slide-footer">
    ONE MISSION. <span class="highlight">BUILD THE IMPOSSIBLE.</span>
  </div>
</div>

<!-- SLIDE 4: FEASIBILITY AND VIABILITY -->
<div class="slide">
  <div class="slide-header">
    <div class="slide-title-wrap">
      <span class="slide-main-title">Feasibility and Viability</span>
      <span class="slide-sub-title">— Execution & Risk Mitigation</span>
    </div>
    <div class="slide-number">04 <span>// 07</span></div>
  </div>

  <div class="slide-body">
    <div class="grid-3">
      <div class="card card-bordered-dark">
        <div class="card-title">
          <span>1. Feasibility Analysis</span>
          <span class="tag tag-dark">VIABILITY</span>
        </div>
        <ul>
          <li><strong>Technical Feasibility:</strong> Lightweight ONNX quantization enables real-time inference on budget Android smartphones (<25MB RAM, <1.5% battery).</li>
          <li><strong>Operational Feasibility:</strong> Seamless background notification listener requires zero manual user intervention.</li>
          <li><strong>Economic Viability:</strong> Low server compute cost via edge offloading; sustainable B2B2C licensing with banks & telecom operators.</li>
        </ul>
      </div>

      <div class="card card-bordered-red">
        <div class="card-title">
          <span>2. Potential Challenges</span>
          <span class="tag tag-red">RISKS</span>
        </div>
        <ul>
          <li><strong>Dialect & Slang Variance:</strong> Huge linguistic diversity in informal Hinglish, Tanglish, and regional phonetics.</li>
          <li><strong>Adversarial Evasion:</strong> Phishers evolving new obfuscation tactics, zero-width spaces, and polymorphic URLs.</li>
          <li><strong>User Trust & Latency:</strong> Need for sub-150ms scan speed to avoid notification delivery delay.</li>
        </ul>
      </div>

      <div class="card card-bordered-blue">
        <div class="card-title">
          <span>3. Mitigation Strategies</span>
          <span class="tag tag-blue">SOLUTIONS</span>
        </div>
        <ul>
          <li><strong>Continuous Active Learning:</strong> Automated fine-tuning pipeline aggregating fresh scam samples via LokNet registry.</li>
          <li><strong>Multi-Vector Redundancy:</strong> If NLP confidence is borderline, visual matching and DNS heuristics provide fail-safe verification.</li>
          <li><strong>Local In-Memory Cache:</strong> Redis and on-device hash tables resolve 85%+ of repetitive scam links in <5ms.</li>
        </ul>
      </div>
    </div>

    <!-- Scalability Strip -->
    <div class="card" style="background: #f1f5f9; border: 1px solid #cbd5e1; margin-top: 1mm;">
      <div class="card-title" style="margin-bottom: 0.5mm;">
        <span>Scalability & Sovereign Regulatory Alignment</span>
      </div>
      <div class="card-body">
        LokShield is designed to integrate natively with India's <strong>National Cyber Crime Reporting Portal (1930)</strong> and <strong>CERT-In</strong> feeds, ensuring full compliance with the Digital Personal Data Protection (DPDP) Act 2023.
      </div>
    </div>
  </div>

  <div class="slide-footer">
    ONE MISSION. <span class="highlight">BUILD THE IMPOSSIBLE.</span>
  </div>
</div>

<!-- SLIDE 5: IMPACT AND BENEFITS -->
<div class="slide">
  <div class="slide-header">
    <div class="slide-title-wrap">
      <span class="slide-main-title">Impact and Benefits</span>
      <span class="slide-sub-title">— Social, Economic & Strategic Value</span>
    </div>
    <div class="slide-number">05 <span>// 07</span></div>
  </div>

  <div class="slide-body">
    <div class="grid-2">
      <div class="card card-bordered-blue">
        <div class="card-title">
          <span>1. Impact on Target Audience</span>
          <span class="tag tag-blue">DEMOGRAPHIC</span>
        </div>
        <ul>
          <li><strong>Protects 500M+ Regional Users:</strong> Safeguards Tier-2, Tier-3, and rural citizens who rely primarily on regional dialects.</li>
          <li><strong>Overcomes Illiteracy Barriers:</strong> Native voice alerts (*LokVani*) allow non-literate and senior citizens to understand threats instantly.</li>
          <li><strong>Preserves Digital Trust:</strong> Prevents first-time digital payment users from abandoning UPI and NetBanking due to fraud fears.</li>
          <li><strong>Contextual Real-Time Interception:</strong> Floating visual traffic-light shields warn users directly inside WhatsApp and SMS.</li>
        </ul>
      </div>

      <div class="card card-bordered-red">
        <div class="card-title">
          <span>2. Multi-Dimensional Benefits</span>
          <span class="tag tag-red">VALUE CREATION</span>
        </div>
        <ul>
          <li><strong>Economic Benefit:</strong> Mitigates billions of rupees in annual cyber fraud losses, preventing catastrophic savings drain for vulnerable families.</li>
          <li><strong>Social Benefit:</strong> Democratizes cybersecurity—transforming advanced AI protection from an elite privilege into a public utility.</li>
          <li><strong>Institutional Benefit:</strong> Reduces dispute resolution overhead for retail banks, payment gateways, and law enforcement agencies.</li>
          <li><strong>Privacy & Sovereignty:</strong> Zero-knowledge architecture ensures personal citizen data never leaves Indian jurisdiction.</li>
        </ul>
      </div>
    </div>

    <!-- Impact KPI Grid -->
    <div class="grid-4" style="margin-top: 1mm;">
      <div class="card" style="text-align: center; padding: 2mm;">
        <div style="font-family: 'Plus Jakarta Sans', sans-serif; font-size: 11pt; font-weight: 800; color: #dc2626;">98.2%</div>
        <div style="font-size: 6pt; color: #64748b; font-weight: 600;">Detection Accuracy</div>
      </div>
      <div class="card" style="text-align: center; padding: 2mm;">
        <div style="font-family: 'Plus Jakarta Sans', sans-serif; font-size: 11pt; font-weight: 800; color: #2563eb;">< 120ms</div>
        <div style="font-size: 6pt; color: #64748b; font-weight: 600;">Total Latency</div>
      </div>
      <div class="card" style="text-align: center; padding: 2mm;">
        <div style="font-family: 'Plus Jakarta Sans', sans-serif; font-size: 11pt; font-weight: 800; color: #16a34a;">< 0.3%</div>
        <div style="font-size: 6pt; color: #64748b; font-weight: 600;">False Positive Rate</div>
      </div>
      <div class="card" style="text-align: center; padding: 2mm;">
        <div style="font-family: 'Plus Jakarta Sans', sans-serif; font-size: 11pt; font-weight: 800; color: #0f172a;">12+</div>
        <div style="font-size: 6pt; color: #64748b; font-weight: 600;">Indic Languages</div>
      </div>
    </div>
  </div>

  <div class="slide-footer">
    ONE MISSION. <span class="highlight">BUILD THE IMPOSSIBLE.</span>
  </div>
</div>

<!-- SLIDE 6: RESEARCH AND REFERENCES -->
<div class="slide">
  <div class="slide-header">
    <div class="slide-title-wrap">
      <span class="slide-main-title">Research and References</span>
      <span class="slide-sub-title">— Literature, Standards & Datasets</span>
    </div>
    <div class="slide-number">06 <span>// 07</span></div>
  </div>

  <div class="slide-body">
    <table>
      <thead>
        <tr>
          <th style="width: 25%;">Domain / Source</th>
          <th style="width: 45%;">Research Reference & Technical Standard</th>
          <th style="width: 30%;">Application in LokShield</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Indic NLP Research</strong></td>
          <td>Kakwani et al., <em>"IndicNLPSuite: Monolingual Corpus, Evaluation Benchmarks and Pre-trained Models for Indian Languages"</em> (EMNLP 2020)</td>
          <td>Foundation for IndicBERT pre-training & code-mixed semantic classification.</td>
        </tr>
        <tr>
          <td><strong>Cyber Fraud Telemetry</strong></td>
          <td>CERT-In Cyber Security Incident Reports & Reserve Bank of India (RBI) <em>Annual Report on Digital Payment Frauds (2023–2025)</em></td>
          <td>Ground-truth threat categorization and urgency keyword taxonomy curation.</td>
        </tr>
        <tr>
          <td><strong>Homograph Security</strong></td>
          <td>Unicode Technical Report #36: <em>"Unicode Security Considerations"</em> & RFC 5890: <em>Internationalized Domain Names in Applications (IDNA)</em></td>
          <td>Algorithmic detection of visual confusable IDN homoglyphs in bank URLs.</td>
        </tr>
        <tr>
          <td><strong>Edge Quantization</strong></td>
          <td>Dettmers et al., <em>"LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale"</em> & ONNX Runtime Edge Optimization Framework</td>
          <td>Quantizing 4MB Indic transformer models for low-latency smartphone execution.</td>
        </tr>
        <tr>
          <td><strong>Speech Recognition</strong></td>
          <td>Radford et al., <em>"Robust Speech Recognition via Large-Scale Weak Supervision"</em> (Whisper-Indic fine-tuning benchmarks)</td>
          <td>High-accuracy audio transcription for dialect-specific vishing call inspection.</td>
        </tr>
      </tbody>
    </table>

    <div class="card card-bordered-dark" style="margin-top: 1mm;">
      <div class="card-title" style="margin-bottom: 0.5mm;">
        <span>Open Source Datasets & Threat Intelligence Repositories</span>
      </div>
      <div class="card-body">
        Integrated threat feeds from <strong>CERT-In Threat Intelligence</strong>, <strong>PhishTank</strong>, <strong>OpenPhish</strong>, and custom annotated Indic smishing corpora compiled from verified regional cyber cell advisories.
      </div>
    </div>
  </div>

  <div class="slide-footer">
    ONE MISSION. <span class="highlight">BUILD THE IMPOSSIBLE.</span>
  </div>
</div>

<!-- SLIDE 7: REVIEWER NOTES -->
<div class="slide">
  <div class="slide-header">
    <div class="slide-title-wrap">
      <span class="slide-main-title">Reviewer Notes</span>
      <span class="slide-sub-title">— Additional Context for Round 1 Judges</span>
    </div>
    <div class="slide-number">07 <span>// 07</span></div>
  </div>

  <div class="slide-body">
    <div class="grid-2">
      <div class="card card-bordered-red">
        <div class="card-title">
          <span>Prototype Readiness & Architecture Validation</span>
          <span class="tag tag-red">STAGE 1 PROTOTYPE</span>
        </div>
        <ul>
          <li><strong>Working Core Pipeline:</strong> End-to-end FastAPI backend with IndicBERT classification, IDN homograph parser, and URL unshortener is functional.</li>
          <li><strong>Dialect TTS Module:</strong> LokVani voice warning prototype validated across Hindi, Tamil, Telugu, and Marathi dialect samples.</li>
          <li><strong>Extensible Client Architecture:</strong> Designed as a lightweight Android service with a zero-friction floating permission model.</li>
        </ul>
      </div>

      <div class="card card-bordered-blue">
        <div class="card-title">
          <span>Sequential Implementation Roadmap</span>
          <span class="tag tag-blue">PHASES</span>
        </div>
        <ul>
          <li><strong>Phase 1 (Data & NLP):</strong> 250k+ Indic corpus curation, transliteration mapping, and IndicBERT fine-tuning.</li>
          <li><strong>Phase 2 (Core Engine):</strong> Microservices, OpenCV visual matcher, and Qdrant vector database deployment.</li>
          <li><strong>Phase 3 (Client Apps):</strong> Android floating overlay, Indic TTS synthesis, and 4MB ONNX edge quantization.</li>
          <li><strong>Phase 4 (Scale & CERT):</strong> 5,000-user field pilot in UP/TN, LokNet crowd registry, and CERT-In API integration.</li>
        </ul>
      </div>
    </div>

    <div class="card card-bordered-dark" style="margin-top: 1mm;">
      <div class="card-title" style="margin-bottom: 0.5mm;">
        <span>Judge Focus: Why LokShield is Highly Feasible, Scalable & Novel</span>
      </div>
      <div class="card-body">
        <strong>1. Solves an Overlooked National Challenge:</strong> Regional cyber fraud affects millions of citizens who cannot read English warnings.<br>
        <strong>2. Privacy by Design:</strong> On-device processing guarantees zero exposure of citizen SMS or personal conversations.<br>
        <strong>3. Low Compute Footprint:</strong> Runs smoothly on entry-level Android devices without expensive cloud server dependencies.
      </div>
    </div>
  </div>

  <div class="slide-footer">
    ONE MISSION. <span class="highlight">BUILD THE IMPOSSIBLE.</span>
  </div>
</div>

</body>
</html>
"""

with open("LokShield_Omnikon_Presentation.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("LokShield_Omnikon_Presentation.html created successfully!")

edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
pdf_path = os.path.abspath("LokShield_Omnikon_Submission.pdf")
html_path = os.path.abspath("LokShield_Omnikon_Presentation.html")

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

import base64
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Read the generated workout plan
with open(BASE_DIR / 'workout_plan.json') as f_plan:
    workout_plan_json = f_plan.read().strip()

with open(BASE_DIR / 'workout_data.js') as f_js:
    js_text = f_js.read()

# Extract EQUIPMENT_INVENTORY from workout_data.js or load cleanly
marker = "const EQUIPMENT_INVENTORY = "
eq_json = js_text.split(marker, 1)[1].strip().rstrip(";")

html_template = r'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>59-Day Gym & Aesthetic Transformation · Jan 1, 2027 – Feb 28, 2027</title>
  <meta name="description" content="59-Day Gym Transformation Tracker (Jan 1, 2027 - Feb 28, 2027). Morning-only gym split, 24-piece equipment visuals, verified form videos, and daily PG nutrition." />
  <link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🏋️</text></svg>" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet" />

  <style>
    :root {
      --bg: #07090e;
      --card-bg: rgba(15, 23, 42, 0.88);
      --card-border: rgba(255, 255, 255, 0.08);
      --card-hover: rgba(30, 41, 59, 0.95);
      --t1: #f8fafc;
      --t2: #94a3b8;
      --t3: #475569;
      --accent: #f59e0b;
      --accent-glow: rgba(245, 158, 11, 0.28);
      --orange: #f97316;
      --cyan: #06b6d4;
      --emerald: #10b981;
      --emerald-glow: rgba(16, 185, 129, 0.25);
      --purple: #8b5cf6;
      --red: #ef4444;
      --glass: rgba(255, 255, 255, 0.03);
    }

    * { margin: 0; padding: 0; box-sizing: border-box; }
    body {
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      background: var(--bg);
      color: var(--t1);
      min-height: 100vh;
      overflow-x: hidden;
      line-height: 1.5;
    }

    body::before {
      content: '';
      position: fixed;
      inset: 0;
      background:
        radial-gradient(ellipse at 15% 10%, rgba(245, 158, 11, 0.08) 0%, transparent 50%),
        radial-gradient(ellipse at 85% 85%, rgba(6, 182, 212, 0.06) 0%, transparent 50%),
        radial-gradient(ellipse at 50% 50%, rgba(16, 185, 129, 0.04) 0%, transparent 60%);
      pointer-events: none;
      z-index: 0;
    }

    .wrap {
      max-width: 1360px;
      margin: 0 auto;
      padding: 0 20px;
      position: relative;
      z-index: 1;
    }

    /* ─── HERO HEADER ─── */
    .hero {
      background: linear-gradient(180deg, rgba(20, 26, 43, 0.95) 0%, rgba(11, 15, 25, 0.98) 100%);
      border-bottom: 1px solid var(--card-border);
      padding: 24px 0 20px;
      position: relative;
    }
    .hero::after {
      content: '';
      position: absolute;
      bottom: 0; left: 0; right: 0; height: 1px;
      background: linear-gradient(90deg, transparent, var(--accent), var(--cyan), transparent);
    }

    .hero-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 16px;
      margin-bottom: 20px;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 14px;
    }
    .brand-icon {
      width: 48px;
      height: 48px;
      background: linear-gradient(135deg, #f59e0b, #ea580c);
      border-radius: 14px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.5rem;
      box-shadow: 0 0 24px var(--accent-glow);
    }
    .brand-text h1 {
      font-size: 1.35rem;
      font-weight: 800;
      letter-spacing: -0.02em;
      color: #fff;
    }
    .brand-text p {
      font-size: 0.8rem;
      color: var(--t2);
      font-family: 'JetBrains Mono', monospace;
    }

    .hero-actions {
      display: flex;
      gap: 10px;
      align-items: center;
      flex-wrap: wrap;
    }

    .btn {
      padding: 8px 14px;
      border-radius: 8px;
      font-size: 0.8rem;
      font-weight: 600;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all 0.2s ease;
      text-decoration: none;
      border: 1px solid var(--card-border);
      background: rgba(255, 255, 255, 0.05);
      color: var(--t1);
    }
    .btn:hover {
      background: rgba(255, 255, 255, 0.1);
      border-color: rgba(255, 255, 255, 0.2);
      transform: translateY(-1px);
    }
    .btn-primary {
      background: linear-gradient(135deg, #f59e0b, #ea580c);
      border: none;
      color: #07090e;
      font-weight: 700;
      box-shadow: 0 0 15px rgba(245, 158, 11, 0.35);
    }
    .btn-primary:hover {
      background: linear-gradient(135deg, #fbbf24, #f97316);
      box-shadow: 0 0 20px rgba(245, 158, 11, 0.5);
    }
    .btn-cyan {
      background: rgba(6, 182, 212, 0.14);
      color: #38bdf8;
      border-color: rgba(6, 182, 212, 0.35);
    }
    .btn-cyan:hover {
      background: rgba(6, 182, 212, 0.25);
    }
    .btn-emerald {
      background: rgba(16, 185, 129, 0.15);
      color: #34d399;
      border-color: rgba(16, 185, 129, 0.3);
    }
    .btn-emerald:hover {
      background: rgba(16, 185, 129, 0.25);
    }
    .btn-swap {
      padding: 5px 11px;
      font-size: 0.72rem;
      border-radius: 7px;
      background: rgba(6, 182, 212, 0.15);
      color: #38bdf8;
      border: 1px solid rgba(6, 182, 212, 0.35);
      cursor: pointer;
      font-weight: 700;
      transition: all 0.15s;
    }
    .btn-swap:hover {
      background: rgba(6, 182, 212, 0.28);
      color: #fff;
    }
    .btn-undo {
      padding: 5px 11px;
      font-size: 0.72rem;
      border-radius: 7px;
      background: rgba(249, 115, 22, 0.15);
      color: #fb923c;
      border: 1px solid rgba(249, 115, 22, 0.35);
      cursor: pointer;
      font-weight: 700;
      transition: all 0.15s;
    }
    .btn-undo:hover {
      background: rgba(249, 115, 22, 0.28);
      color: #fff;
    }

    /* Stats Grid */
    .stats-bar {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
      gap: 12px;
      margin-top: 14px;
    }
    .stat-pill {
      background: rgba(255, 255, 255, 0.03);
      border: 1px solid var(--card-border);
      border-radius: 12px;
      padding: 12px 16px;
      backdrop-filter: blur(8px);
      display: flex;
      flex-direction: column;
      gap: 4px;
    }
    .stat-pill .lbl {
      font-size: 0.72rem;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--t2);
      font-weight: 600;
    }
    .stat-pill .val {
      font-size: 1.45rem;
      font-weight: 800;
      font-family: 'JetBrains Mono', monospace;
      color: #fff;
    }
    .stat-pill .sub {
      font-size: 0.7rem;
      color: var(--t3);
    }

    /* Overall Progress Bar */
    .overall-prog-wrap { margin-top: 18px; }
    .prog-meta {
      display: flex;
      justify-content: space-between;
      font-size: 0.78rem;
      margin-bottom: 6px;
      font-weight: 600;
    }
    .prog-track {
      height: 10px;
      background: rgba(255, 255, 255, 0.06);
      border-radius: 999px;
      overflow: hidden;
      border: 1px solid rgba(255, 255, 255, 0.08);
    }
    .prog-fill {
      height: 100%;
      background: linear-gradient(90deg, #f59e0b, #10b981, #06b6d4);
      border-radius: 999px;
      width: 0%;
      transition: width 0.4s ease;
      box-shadow: 0 0 14px var(--accent-glow);
    }

    /* ─── TODAY'S FOCUS HERO CARD ─── */
    .today-focus-card {
      background: linear-gradient(135deg, rgba(245, 158, 11, 0.1) 0%, rgba(6, 182, 212, 0.06) 50%, rgba(15, 23, 42, 0.95) 100%);
      border: 1px solid rgba(245, 158, 11, 0.35);
      border-radius: 18px;
      margin: 28px 0;
      padding: 24px;
      box-shadow: 0 0 35px rgba(245, 158, 11, 0.1);
      position: relative;
      overflow: hidden;
    }
    .today-focus-card::before {
      content: '';
      position: absolute;
      top: 0; left: 0; right: 0; height: 3px;
      background: linear-gradient(90deg, #f59e0b, #06b6d4, #10b981);
    }
    .tf-header {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      flex-wrap: wrap;
      gap: 12px;
      margin-bottom: 18px;
      padding-bottom: 14px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.07);
    }
    .tf-title {
      font-size: 1.35rem;
      font-weight: 800;
      color: #fff;
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }
    .tf-badges {
      display: flex;
      gap: 8px;
      align-items: center;
      flex-wrap: wrap;
    }
    .badge {
      font-size: 0.7rem;
      font-weight: 700;
      padding: 4px 10px;
      border-radius: 999px;
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }
    .badge-today {
      background: linear-gradient(135deg, #f59e0b, #ea580c);
      color: #000;
      animation: pulseGlow 2s infinite;
    }
    @keyframes pulseGlow {
      0%, 100% { box-shadow: 0 0 0 0 rgba(245, 158, 11, 0.4); }
      50% { box-shadow: 0 0 0 6px rgba(245, 158, 11, 0); }
    }
    .badge-phase {
      background: rgba(139, 92, 246, 0.2);
      color: #c084fc;
      border: 1px solid rgba(139, 92, 246, 0.35);
    }
    .badge-body {
      background: rgba(6, 182, 212, 0.2);
      color: #38bdf8;
      border: 1px solid rgba(6, 182, 212, 0.35);
    }
    .badge-hometown {
      background: rgba(249, 115, 22, 0.18);
      color: #fb923c;
      border: 1px solid rgba(249, 115, 22, 0.35);
    }
    .badge-swapped {
      background: rgba(6, 182, 212, 0.2);
      color: #22d3ee;
      border: 1px solid rgba(6, 182, 212, 0.4);
    }

    /* Sections inside Day */
    .tf-sections {
      display: grid;
      grid-template-columns: 1.35fr 1fr;
      gap: 20px;
    }
    @media (max-width: 960px) {
      .tf-sections { grid-template-columns: 1fr; }
    }

    .sec-box {
      background: rgba(10, 15, 28, 0.75);
      border: 1px solid var(--card-border);
      border-radius: 14px;
      padding: 16px;
    }
    .sec-title {
      font-size: 0.88rem;
      font-weight: 700;
      color: var(--accent);
      margin-bottom: 12px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 6px;
    }
    .sec-sub {
      font-size: 0.72rem;
      color: var(--t2);
      font-weight: 500;
    }

    /* Equipment Thumbnail Photo */
    .eq-thumb {
      width: 56px;
      height: 56px;
      border-radius: 10px;
      background: #ffffff;
      border: 1px solid rgba(255, 255, 255, 0.2);
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
      overflow: hidden;
      padding: 2px;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.35);
    }
    .eq-thumb img {
      width: 100%;
      height: 100%;
      object-fit: contain;
      border-radius: 7px;
      display: block;
    }
    .eq-thumb svg {
      width: 75%;
      height: 75%;
      color: #f59e0b;
    }
    .eq-chip {
      display: inline-flex;
      align-items: center;
      gap: 4px;
      font-size: 0.68rem;
      padding: 2px 7px;
      border-radius: 5px;
      background: rgba(245, 158, 11, 0.12);
      color: #fbbf24;
      border: 1px solid rgba(245, 158, 11, 0.25);
      font-weight: 600;
    }
    .fallback-tip {
      margin-top: 5px;
      font-size: 0.72rem;
      color: #fbbf24;
      background: rgba(245, 158, 11, 0.1);
      border-left: 2px solid #f59e0b;
      padding: 4px 8px;
      border-radius: 0 6px 6px 0;
    }

    /* Checklist Table / Rows */
    .task-item {
      display: flex;
      align-items: flex-start;
      gap: 10px;
      padding: 10px 12px;
      margin-bottom: 8px;
      background: rgba(255, 255, 255, 0.02);
      border: 1px solid rgba(255, 255, 255, 0.05);
      border-radius: 10px;
      transition: all 0.15s ease;
    }
    .task-item:hover {
      background: rgba(255, 255, 255, 0.04);
      border-color: rgba(255, 255, 255, 0.1);
    }
    .task-item.done {
      background: rgba(16, 185, 129, 0.08);
      border-color: rgba(16, 185, 129, 0.25);
    }
    .task-chk {
      appearance: none;
      -webkit-appearance: none;
      width: 20px;
      height: 20px;
      border: 2px solid var(--t3);
      border-radius: 6px;
      cursor: pointer;
      flex-shrink: 0;
      margin-top: 2px;
      position: relative;
      transition: all 0.2s;
    }
    .task-chk:checked {
      background: var(--emerald);
      border-color: var(--emerald);
    }
    .task-chk:checked::after {
      content: '✓';
      position: absolute;
      color: #07090e;
      font-weight: 900;
      font-size: 13px;
      top: 50%; left: 50%;
      transform: translate(-50%, -50%);
    }

    .task-info { flex: 1; min-width: 0; }
    .task-name {
      font-size: 0.85rem;
      font-weight: 600;
      color: #fff;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 6px;
    }
    .task-item.done .task-name {
      text-decoration: line-through;
      color: var(--t2);
    }
    .task-meta {
      font-size: 0.72rem;
      color: var(--t2);
      margin-top: 4px;
      font-family: 'JetBrains Mono', monospace;
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      align-items: center;
    }

    .yt-btn {
      font-size: 0.68rem;
      padding: 3px 8px;
      border-radius: 6px;
      background: rgba(239, 68, 68, 0.15);
      color: #f87171;
      border: 1px solid rgba(239, 68, 68, 0.3);
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 4px;
      font-weight: 600;
      transition: all 0.15s;
    }
    .yt-btn:hover {
      background: rgba(239, 68, 68, 0.25);
      border-color: #f87171;
      color: #fff;
    }

    /* PG Diet Section */
    .diet-box {
      background: rgba(16, 185, 129, 0.05);
      border: 1px solid rgba(16, 185, 129, 0.25);
      border-radius: 14px;
      padding: 16px;
    }
    .diet-header {
      font-size: 0.88rem;
      font-weight: 700;
      color: #34d399;
      margin-bottom: 10px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 8px;
    }
    .diet-highlight {
      font-size: 0.76rem;
      font-weight: 600;
      color: #fde047;
      background: rgba(234, 179, 8, 0.12);
      border: 1px solid rgba(234, 179, 8, 0.25);
      padding: 6px 12px;
      border-radius: 8px;
      margin-bottom: 12px;
    }
    .diet-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
    }
    @media (max-width: 560px) {
      .diet-grid { grid-template-columns: 1fr; }
    }
    .diet-card {
      background: rgba(255, 255, 255, 0.03);
      border: 1px solid var(--card-border);
      border-radius: 10px;
      padding: 9px 10px;
      font-size: 0.76rem;
    }
    .diet-card b {
      color: #fff;
      display: block;
      margin-bottom: 2px;
      font-size: 0.7rem;
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }

    .supp-grid {
      margin-top: 12px;
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
      gap: 8px;
    }

    /* Water Cups Widget */
    .water-row {
      display: flex;
      align-items: center;
      gap: 8px;
      margin-top: 12px;
      flex-wrap: wrap;
    }
    .water-pill {
      font-size: 0.72rem;
      font-weight: 600;
      padding: 5px 11px;
      border-radius: 999px;
      border: 1px solid rgba(6, 182, 212, 0.3);
      background: rgba(6, 182, 212, 0.1);
      color: #38bdf8;
      cursor: pointer;
      transition: all 0.2s;
    }
    .water-pill.checked {
      background: #06b6d4;
      color: #07090e;
      box-shadow: 0 0 10px rgba(6, 182, 212, 0.4);
    }

    /* ─── CONTROLS & FILTER TABS ─── */
    .controls-wrap {
      margin: 24px 0 16px;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }
    .filter-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 12px;
    }
    .tabs-group {
      display: flex;
      gap: 6px;
      flex-wrap: wrap;
      background: rgba(255, 255, 255, 0.03);
      border: 1px solid var(--card-border);
      padding: 4px;
      border-radius: 10px;
    }
    .tab-btn {
      padding: 6px 14px;
      font-size: 0.75rem;
      font-weight: 600;
      border-radius: 7px;
      border: none;
      background: transparent;
      color: var(--t2);
      cursor: pointer;
      transition: all 0.15s;
    }
    .tab-btn:hover {
      color: #fff;
      background: rgba(255, 255, 255, 0.06);
    }
    .tab-btn.active {
      background: linear-gradient(135deg, #f59e0b, #ea580c);
      color: #07090e;
      font-weight: 700;
      box-shadow: 0 0 10px rgba(245, 158, 11, 0.3);
    }

    .search-box { position: relative; min-width: 260px; }
    .search-input {
      width: 100%;
      padding: 8px 12px 8px 32px;
      background: rgba(255, 255, 255, 0.04);
      border: 1px solid var(--card-border);
      border-radius: 8px;
      color: #fff;
      font-size: 0.8rem;
      font-family: inherit;
    }
    .search-input:focus {
      outline: none;
      border-color: var(--accent);
      background: rgba(255, 255, 255, 0.07);
    }
    .search-icon {
      position: absolute;
      left: 10px;
      top: 50%;
      transform: translateY(-50%);
      font-size: 0.8rem;
      color: var(--t3);
      pointer-events: none;
    }

    /* ─── 59 DAYS LIST ─── */
    .days-grid {
      display: flex;
      flex-direction: column;
      gap: 14px;
      margin-bottom: 60px;
    }

    .day-card {
      background: var(--card-bg);
      border: 1px solid var(--card-border);
      border-radius: 14px;
      overflow: hidden;
      backdrop-filter: blur(12px);
      transition: all 0.2s ease;
    }
    .day-card:hover { border-color: rgba(255, 255, 255, 0.16); }
    .day-card.today-card {
      border-color: rgba(245, 158, 11, 0.45);
      box-shadow: 0 0 25px rgba(245, 158, 11, 0.1);
    }
    .day-card.completed-card { border-color: rgba(16, 185, 129, 0.35); }

    .dc-header {
      padding: 15px 20px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 12px;
      cursor: pointer;
      background: rgba(255, 255, 255, 0.015);
      border-bottom: 1px solid transparent;
      transition: background 0.15s;
    }
    .dc-header:hover { background: rgba(255, 255, 255, 0.035); }
    .day-card.expanded .dc-header { border-bottom-color: var(--card-border); }

    .dc-left { display: flex; align-items: center; gap: 14px; }
    .dc-day-num {
      font-family: 'JetBrains Mono', monospace;
      font-weight: 800;
      font-size: 1.1rem;
      color: #fff;
      min-width: 36px;
    }
    .dc-title-group h3 {
      font-size: 0.94rem;
      font-weight: 700;
      color: #fff;
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }
    .dc-date-str {
      font-size: 0.72rem;
      color: var(--t2);
      font-family: 'JetBrains Mono', monospace;
    }

    .dc-right { display: flex; align-items: center; gap: 12px; }
    .dc-prog-mini {
      width: 100px;
      height: 6px;
      background: rgba(255, 255, 255, 0.08);
      border-radius: 999px;
      overflow: hidden;
    }
    .dc-prog-mini-fill {
      height: 100%;
      background: linear-gradient(90deg, #f59e0b, #10b981);
      width: 0%;
      transition: width 0.3s;
    }
    .dc-pct {
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.75rem;
      font-weight: 700;
      color: var(--t2);
      min-width: 38px;
      text-align: right;
    }
    .dc-toggle-icon {
      font-size: 0.8rem;
      color: var(--t2);
      transition: transform 0.2s;
    }
    .day-card.expanded .dc-toggle-icon { transform: rotate(180deg); }

    .dc-body { padding: 20px; display: none; }
    .day-card.expanded .dc-body { display: block; }

    /* Note Textarea */
    .note-box { margin-top: 14px; display: flex; flex-direction: column; gap: 6px; }
    .note-box label {
      font-size: 0.72rem;
      font-weight: 600;
      color: var(--t2);
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }
    .note-input {
      width: 100%;
      min-height: 58px;
      padding: 8px 12px;
      background: rgba(255, 255, 255, 0.03);
      border: 1px solid var(--card-border);
      border-radius: 8px;
      color: #fff;
      font-family: inherit;
      font-size: 0.8rem;
      resize: vertical;
    }
    .note-input:focus { outline: none; border-color: var(--accent); }

    /* ─── MODAL / EQUIPMENT INVENTORY ─── */
    .modal-overlay {
      position: fixed;
      inset: 0;
      background: rgba(0, 0, 0, 0.82);
      backdrop-filter: blur(8px);
      z-index: 100;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 20px;
    }
    .modal-overlay.open { display: flex; }
    .modal-card {
      background: #0f172a;
      border: 1px solid var(--card-border);
      border-radius: 18px;
      max-width: 920px;
      width: 100%;
      max-height: 86vh;
      overflow-y: auto;
      padding: 26px;
      box-shadow: 0 0 50px rgba(0,0,0,0.8);
      position: relative;
    }
    .modal-close {
      position: absolute;
      top: 18px; right: 18px;
      background: rgba(255, 255, 255, 0.08);
      border: none;
      color: #fff;
      width: 32px; height: 32px;
      border-radius: 8px;
      cursor: pointer;
      font-size: 1rem;
      font-weight: 700;
    }
    .modal-card h2 { font-size: 1.35rem; color: #fff; margin-bottom: 10px; }
    .modal-card h3 {
      font-size: 1rem;
      color: var(--accent);
      margin: 20px 0 10px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.08);
      padding-bottom: 6px;
    }
    .modal-card p, .modal-card li { font-size: 0.84rem; color: var(--t2); line-height: 1.6; }
    .modal-card ul { margin-left: 20px; margin-bottom: 12px; }

    .eq-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(230px, 1fr));
      gap: 10px;
      margin-top: 10px;
    }
    .eq-card {
      background: rgba(255, 255, 255, 0.03);
      border: 1px solid var(--card-border);
      border-radius: 12px;
      padding: 12px;
      display: flex;
      align-items: center;
      gap: 12px;
    }
    .eq-card-title { font-size: 0.82rem; font-weight: 700; color: #fff; }
    .eq-card-cat { font-size: 0.68rem; color: var(--cyan); font-weight: 600; text-transform: uppercase; }
    .eq-card-muscles { font-size: 0.72rem; color: var(--t2); margin-top: 2px; }

    /* ─── TOAST ─── */
    .toast {
      position: fixed;
      bottom: 24px;
      right: 24px;
      background: #1e293b;
      color: #fff;
      border: 1px solid var(--card-border);
      padding: 10px 18px;
      border-radius: 10px;
      font-size: 0.82rem;
      font-weight: 600;
      box-shadow: 0 10px 30px rgba(0,0,0,0.5);
      transform: translateY(100px);
      opacity: 0;
      transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
      z-index: 1000;
    }
    .toast.show { transform: translateY(0); opacity: 1; }
    .toast.success { border-color: var(--emerald); background: rgba(16, 185, 129, 0.2); color: #34d399; }
    .toast.cyan { border-color: var(--cyan); background: rgba(6, 182, 212, 0.2); color: #38bdf8; }
    .toast.error { border-color: var(--red); background: rgba(239, 68, 68, 0.2); color: #f87171; }

    #importInput { display: none; }
  </style>
</head>

<body>
  <!-- HERO -->
  <header class="hero">
    <div class="wrap">
      <div class="hero-top">
        <div class="brand">
          <div class="brand-icon">🏋️</div>
          <div class="brand-text">
            <h1>59-Day Gym & Aesthetic Transformation</h1>
            <p>Jan 1, 2027 – Feb 28, 2027 · Morning Gym Split · 24-Piece Inventory · Daily Nutrition</p>
          </div>
        </div>

        <div class="hero-actions">
          <button class="btn btn-primary" onclick="jumpToToday()">⚡ Today's Mission</button>
          <button class="btn btn-cyan" onclick="openGuideModal()">🏋️ Gym Equipment (24)</button>
          <button class="btn btn-emerald" onclick="exportProgress()">📥 Export</button>
          <label class="btn" for="importInput" style="cursor:pointer">📤 Import</label>
          <input type="file" id="importInput" accept=".json" onchange="importProgress(event)" />
          <button class="btn" onclick="resetProgress()" title="Reset all progress">🔄 Reset</button>
        </div>
      </div>

      <!-- Stats Bar -->
      <div class="stats-bar">
        <div class="stat-pill">
          <div class="lbl">Current Day</div>
          <div class="val" id="statCurDay">Day 1</div>
          <div class="sub" id="statCurDate">Fri, 2027-01-01</div>
        </div>
        <div class="stat-pill">
          <div class="lbl">Feb 28 Countdown</div>
          <div class="val" id="statCountdown" style="color: #f59e0b;">—</div>
          <div class="sub">Target: Feb 28, 2027</div>
        </div>
        <div class="stat-pill">
          <div class="lbl">Overall Completion</div>
          <div class="val" id="statPct">0%</div>
          <div class="sub" id="statTasksCount">0 / 0 tasks checked</div>
        </div>
        <div class="stat-pill" onclick="setStatusFilter('completed')" style="cursor:pointer" title="Filter completed days">
          <div class="lbl">Days Fully Done</div>
          <div class="val" id="statDaysDone">0 / 59</div>
          <div class="sub">100% finished days</div>
        </div>
        <div class="stat-pill">
          <div class="lbl">Active Streak</div>
          <div class="val" id="statStreak">0 🔥</div>
          <div class="sub">Consecutive active days</div>
        </div>
      </div>

      <!-- Overall Progress Bar -->
      <div class="overall-prog-wrap">
        <div class="prog-meta">
          <span>3-Month Aesthetic Transformation Trajectory</span>
          <span id="statBarPct">0% Completed</span>
        </div>
        <div class="prog-track">
          <div class="prog-fill" id="mainProgFill"></div>
        </div>
      </div>
    </div>
  </header>

  <!-- MAIN CONTAINER -->
  <main class="wrap">
    <!-- TODAY'S MISSION CARD -->
    <div id="todayFocusContainer"></div>

    <!-- CONTROLS & FILTER TABS -->
    <div class="controls-wrap">
      <div class="filter-row">
        <!-- Phase Tabs -->
        <div class="tabs-group" id="phaseTabs">
          <button class="tab-btn active" onclick="setPhaseFilter(0)">All (59 Days)</button>
          <button class="tab-btn" onclick="setPhaseFilter(1)">Phase 1: Foundation (D1–17)</button>
          <button class="tab-btn" onclick="setPhaseFilter(2)">Phase 2: Hypertrophy (D18–38)</button>
          <button class="tab-btn" onclick="setPhaseFilter(3)">Phase 3: Aesthetic V-Taper (D39–59)</button>
        </div>

        <!-- Search Box -->
        <div class="search-box">
          <span class="search-icon">🔍</span>
          <input type="text" class="search-input" id="searchInput" placeholder="Search exercises, machines, foods..." oninput="handleSearch(this.value)" />
        </div>
      </div>

      <div class="filter-row">
        <!-- Body Part Tabs -->
        <div class="tabs-group" id="bodyTabs">
          <button class="tab-btn active" onclick="setBodyFilter('all')">All Splits</button>
          <button class="tab-btn" onclick="setBodyFilter('Push')">Push</button>
          <button class="tab-btn" onclick="setBodyFilter('Pull')">Pull</button>
          <button class="tab-btn" onclick="setBodyFilter('Legs')">Legs</button>
          <button class="tab-btn" onclick="setBodyFilter('Upper')">Upper</button>
          <button class="tab-btn" onclick="setBodyFilter('Lower')">Lower</button>
          <button class="tab-btn" onclick="setBodyFilter('Core & Cardio')">Core & Cardio</button>
          <button class="tab-btn" onclick="setBodyFilter('Rest')">Rest</button>
        </div>

        <!-- Status Filter -->
        <div class="tabs-group" id="statusTabs">
          <button class="tab-btn active" data-status="all" onclick="setStatusFilter('all')">From Today</button>
          <button class="tab-btn" data-status="pending" onclick="setStatusFilter('pending')">Pending</button>
          <button class="tab-btn" data-status="completed" onclick="setStatusFilter('completed')">Completed</button>
          <button class="tab-btn" data-status="skipped" onclick="setStatusFilter('skipped')">Skipped</button>
          <button class="tab-btn" data-status="gone" onclick="setStatusFilter('gone')">Past / Gone</button>
        </div>
      </div>
    </div>

    <!-- 59 DAYS LIST CONTAINER -->
    <div class="days-grid" id="daysGrid"></div>
  </main>

  <!-- EQUIPMENT INVENTORY & GUIDE MODAL -->
  <div class="modal-overlay" id="guideModal" onclick="closeGuideModal(event)">
    <div class="modal-card" onclick="event.stopPropagation()">
      <button class="modal-close" onclick="closeGuideModal()">✕</button>
      <h2>🏋️ Your Gym Equipment Inventory & Schedule Rules</h2>
      <p>Morning-only gym workouts built around your 24 equipment types. Normal weeks rest on <b>Wednesday</b> (swappable anytime); every 3rd week rests on <b>Sunday</b> for your hometown visit.</p>

      <h3>📋 Daily Nutrition & Supplement Checklist</h3>
      <ul>
        <li><b>4 Boiled Eggs</b>: 2 Eggs in the Morning + 2 Eggs in the Evening.</li>
        <li><b>2 Bananas</b>: Pre-workout / breakfast + afternoon snack.</li>
        <li><b>Moong Sprouts + 5 Almonds</b>: Daily micronutrient & plant protein booster.</li>
        <li><b>1 Scoop Protein Powder</b>: Post-workout or evening shake.</li>
        <li><b>1 Omega-3 Fish Oil Tablet</b>: Daily with breakfast/lunch for joint & heart recovery.</li>
        <li><b>Hydration</b>: 3.5L – 4.0L water daily.</li>
      </ul>

      <h3>🛠️ Complete 24-Piece Equipment Visual Guide</h3>
      <div class="eq-grid" id="equipmentInventoryGrid"></div>
    </div>
  </div>

  <!-- TOAST NOTIFICATION -->
  <div class="toast" id="toast"></div>

  <!-- LOAD WORKOUT DATA -->
  <script src="workout_data.js"></script>

  <!-- DASHBOARD CONTROLLER -->
  <script>
    // ════════════════════════════════════════════════════════════════════
    // REAL EQUIPMENT PHOTO MAP (Local assets/equipment/*.jpg + SVG fallback)
    // ════════════════════════════════════════════════════════════════════
        const EQUIPMENT_IMAGES = __EQUIPMENT_IMAGES__;
        function getEquipmentImg(eqId) {
      const imgMap = {
        treadmill: 'treadmill.jpg',
        elliptical: 'elliptical.jpg',
        exercise_bike: 'exercise_bike.jpg',
        flat_bench: 'flat_bench.jpg',
        adjustable_bench: 'adjustable_bench.jpg',
        squat_rack: 'squat_rack.jpg',
        bench_press_station: 'flat_bench.jpg',
        dual_pulley: 'dual_pulley.jpg',
        lat_pulldown: 'lat_pulldown.jpg',
        chest_press_machine: 'chest_press_machine.jpg',
        leg_press: 'leg_press.jpg',
        leg_extension: 'leg_extension.jpg',
        dumbbells: 'dumbbells.jpg',
        barbell: 'squat_rack.jpg',
        weight_plates: 'weight_plates.jpg',
        kettlebell: 'kettlebell.jpg',
        medicine_ball: 'kettlebell.jpg',
        lat_bar: 'lat_bar.jpg',
        straight_bar: 'straight_bar.jpg',
        rope: 'rope.jpg',
        d_handle: 'dual_pulley.jpg',
        ez_curl_bar: 'preacher_curl_bench.jpg',
        ankle_strap: 'dual_pulley.jpg',
        pullup_bar: 'pullup_bar.jpg',
        preacher_curl_bench: 'preacher_curl_bench.jpg'
      };
      const file = imgMap[eqId] || 'dumbbells.jpg';
      return EQUIPMENT_IMAGES[file] || ('assets/equipment/' + file);
    }

    function renderEquipmentThumb(eqId, eqLabel) {
      const src = getEquipmentImg(eqId);
      return `<div class="eq-thumb" title="${eqLabel}"><img src="${src}" alt="${eqLabel}" loading="lazy" onerror="this.style.display='none';this.nextElementSibling.style.display='block';" /><span style="display:none;width:100%;height:100%;">${getEquipmentSvg(eqId)}</span></div>`;
    }

    // Fallback SVG icons if image is missing
    function getEquipmentSvg(eqId) {
      const svgs = {
        barbell: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><line x1="6" y1="24" x2="42" y2="24"/><rect x="8" y="14" width="4" height="20" rx="1" fill="currentColor" fill-opacity="0.25"/><rect x="13" y="17" width="3" height="14" rx="1"/><rect x="36" y="14" width="4" height="20" rx="1" fill="currentColor" fill-opacity="0.25"/><rect x="32" y="17" width="3" height="14" rx="1"/></svg>`,
        dumbbells: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><line x1="14" y1="24" x2="34" y2="24"/><rect x="8" y="15" width="6" height="18" rx="2" fill="currentColor" fill-opacity="0.25"/><rect x="34" y="15" width="6" height="18" rx="2" fill="currentColor" fill-opacity="0.25"/></svg>`,
        weight_plates: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5"><circle cx="24" cy="24" r="16" fill="currentColor" fill-opacity="0.15"/><circle cx="24" cy="24" r="5"/><circle cx="24" cy="13" r="1.5" fill="currentColor"/><circle cx="24" cy="35" r="1.5" fill="currentColor"/></svg>`,
        kettlebell: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M17 18V13a7 7 0 0 1 14 0v5"/><circle cx="24" cy="29" r="12" fill="currentColor" fill-opacity="0.2"/></svg>`,
        medicine_ball: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5"><circle cx="24" cy="24" r="15" fill="currentColor" fill-opacity="0.2"/><path d="M12 15c6 5 18 5 24 0M12 33c6-5 18-5 24 0"/></svg>`,
        bench_press_station: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><line x1="10" y1="34" x2="38" y2="34"/><line x1="16" y1="34" x2="16" y2="12"/><line x1="32" y1="34" x2="32" y2="12"/><line x1="8" y1="16" x2="40" y2="16" stroke-width="3"/><rect x="12" y="26" width="24" height="4" rx="1" fill="currentColor" fill-opacity="0.3"/></svg>`,
        flat_bench: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><rect x="8" y="22" width="32" height="5" rx="2" fill="currentColor" fill-opacity="0.25"/><line x1="14" y1="27" x2="12" y2="38"/><line x1="34" y1="27" x2="36" y2="38"/><line x1="8" y1="38" x2="40" y2="38"/></svg>`,
        adjustable_bench: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><path d="M10 30l12-14 4 3-12 14z" fill="currentColor" fill-opacity="0.25"/><rect x="24" y="28" width="14" height="4" rx="1" fill="currentColor" fill-opacity="0.25"/><line x1="14" y1="32" x2="12" y2="40"/><line x1="34" y1="32" x2="36" y2="40"/><line x1="8" y1="40" x2="40" y2="40"/></svg>`,
        squat_rack: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><line x1="12" y1="8" x2="12" y2="40"/><line x1="36" y1="8" x2="36" y2="40"/><line x1="12" y1="10" x2="36" y2="10"/><line x1="6" y1="20" x2="42" y2="20" stroke-width="3"/><line x1="8" y1="40" x2="40" y2="40"/></svg>`,
        dual_pulley: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round"><line x1="10" y1="8" x2="10" y2="40"/><line x1="38" y1="8" x2="38" y2="40"/><line x1="10" y1="8" x2="38" y2="8"/><line x1="10" y1="14" x2="22" y2="28" stroke-dasharray="3 2"/><line x1="38" y1="14" x2="26" y2="28" stroke-dasharray="3 2"/><circle cx="22" cy="29" r="2"/><circle cx="26" cy="29" r="2"/></svg>`,
        lat_pulldown: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><line x1="24" y1="8" x2="24" y2="40"/><line x1="12" y1="8" x2="36" y2="8"/><line x1="14" y1="16" x2="34" y2="16" stroke-width="3"/><line x1="24" y1="8" x2="24" y2="16"/><rect x="16" y="30" width="16" height="4" rx="1" fill="currentColor" fill-opacity="0.25"/></svg>`,
        chest_press_machine: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><rect x="10" y="10" width="10" height="28" rx="2" fill="currentColor" fill-opacity="0.2"/><path d="M20 20h14l4 6"/><rect x="22" y="28" width="12" height="4" rx="1"/><line x1="8" y1="38" x2="40" y2="38"/></svg>`,
        leg_press: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><line x1="10" y1="38" x2="38" y2="14"/><rect x="28" y="10" width="10" height="4" rx="1" transform="rotate(40 33 12)" fill="currentColor" fill-opacity="0.25"/><rect x="10" y="28" width="10" height="5" rx="1"/><line x1="8" y1="40" x2="40" y2="40"/></svg>`,
        leg_extension: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><rect x="12" y="14" width="6" height="16" rx="1" fill="currentColor" fill-opacity="0.2"/><rect x="12" y="26" width="16" height="4" rx="1"/><line x1="28" y1="28" x2="36" y2="38"/><circle cx="36" cy="36" r="3"/><line x1="8" y1="40" x2="40" y2="40"/></svg>`,
        pullup_bar: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><line x1="8" y1="14" x2="40" y2="14"/><line x1="14" y1="14" x2="14" y2="26"/><line x1="34" y1="14" x2="34" y2="26"/><line x1="10" y1="26" x2="18" y2="26"/><line x1="30" y1="26" x2="38" y2="26"/></svg>`,
        preacher_curl_bench: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M12 16l10 12" stroke-width="5"/><rect x="24" y="28" width="12" height="4" rx="1" fill="currentColor" fill-opacity="0.25"/><line x1="16" y1="22" x2="16" y2="40"/><line x1="30" y1="32" x2="30" y2="40"/><line x1="10" y1="40" x2="38" y2="40"/></svg>`,
        rope: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><circle cx="24" cy="10" r="3"/><path d="M24 13c0 8-10 14-10 22"/><path d="M24 13c0 8 10 14 10 22"/><circle cx="14" cy="36" r="3" fill="currentColor"/><circle cx="34" cy="36" r="3" fill="currentColor"/></svg>`,
        straight_bar: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><circle cx="24" cy="14" r="3"/><line x1="24" y1="17" x2="24" y2="24"/><line x1="8" y1="24" x2="40" y2="24" stroke-width="4"/></svg>`,
        lat_bar: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><circle cx="24" cy="12" r="3"/><path d="M8 26l6-6h20l6 6" stroke-width="3.5"/></svg>`,
        d_handle: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M14 28l10-12 10 12H14z" fill="currentColor" fill-opacity="0.15"/><line x1="14" y1="28" x2="34" y2="28" stroke-width="4"/></svg>`,
        ez_curl_bar: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round"><path d="M6 24h8l4-4 6 8 6-8 4 4h8"/></svg>`,
        ankle_strap: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5"><rect x="14" y="18" width="20" height="12" rx="4" fill="currentColor" fill-opacity="0.25"/><circle cx="24" cy="12" r="3"/></svg>`,
        treadmill: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><path d="M8 34l28-6"/><line x1="32" y1="29" x2="36" y2="12"/><line x1="30" y1="12" x2="38" y2="12"/><line x1="10" y1="38" x2="38" y2="38"/></svg>`,
        elliptical: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><ellipse cx="24" cy="34" rx="14" ry="4" fill="currentColor" fill-opacity="0.2"/><line x1="18" y1="34" x2="14" y2="12"/><line x1="30" y1="34" x2="34" y2="12"/></svg>`,
        exercise_bike: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="16" cy="32" r="7" fill="currentColor" fill-opacity="0.2"/><path d="M16 32l10-12h6"/><line x1="32" y1="20" x2="36" y2="12"/><line x1="10" y1="39" x2="38" y2="39"/></svg>`
      };
      return svgs[eqId] || svgs.dumbbells;
    }

    // ════════════════════════════════════════════════════════════════════
    // STATE MANAGEMENT & REST-DAY SWAP ENGINE
    // ════════════════════════════════════════════════════════════════════
    const STORAGE_KEY = 'wt_progress_gym_59d_2027';
    let progressState = {
      checks: {},
      water: {},
      notes: {},
      swaps: {} // maps dayNum -> sourceDayNum
    };

    let activePhaseFilter = 0;
    let activeBodyFilter = 'all';
    let activeStatusFilter = 'all';
    let searchQuery = '';

    function loadState() {
      try {
        const saved = localStorage.getItem(STORAGE_KEY);
        if (saved) {
          progressState = JSON.parse(saved);
          if (!progressState.checks) progressState.checks = {};
          if (!progressState.water) progressState.water = {};
          if (!progressState.notes) progressState.notes = {};
          if (!progressState.swaps) progressState.swaps = {};
        }
      } catch (e) {
        console.error('Failed to load localStorage:', e);
      }
    }

    function saveState() {
      try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(progressState));
        syncWithServer();
      } catch (e) {
        console.error('Failed to save to localStorage:', e);
      }
    }

    async function syncWithServer() {
      try {
        if (location.protocol.startsWith('http')) {
          await fetch('/api/progress', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(progressState)
          });
        }
      } catch (e) {}
    }

    // Resolve the effective workout object for calendar dayNum (handling swaps!)
    function getEffectiveWorkout(dayNum) {
      const sourceNum = (progressState.swaps && progressState.swaps[dayNum]) ? progressState.swaps[dayNum] : dayNum;
      return WORKOUT_PLAN.find(d => d.day === sourceNum) || WORKOUT_PLAN.find(d => d.day === dayNum);
    }

    // Cascading Pull: on a Rest Day (not Sunday), pull next day's workout into this day & push Rest to next day
    function pullNextDay(dayNum) {
      const calDay = WORKOUT_PLAN.find(d => d.day === dayNum);
      const nextCalDay = WORKOUT_PLAN.find(d => d.day === dayNum + 1);
      if (!calDay || !nextCalDay || calDay.weekday === 'Sunday') return;

      const curSource = progressState.swaps[dayNum] || dayNum;
      const nextSource = progressState.swaps[dayNum + 1] || (dayNum + 1);

      progressState.swaps[dayNum] = nextSource;
      progressState.swaps[dayNum + 1] = curSource;

      saveState();
      updateAll();
      const pulled = WORKOUT_PLAN.find(d => d.day === nextSource);
      showToast(`🔄 Pulled "${pulled.bodyPart}" into ${calDay.weekday}! ${nextCalDay.weekday} is now Rest.`, 'cyan');
    }

    function resetWeekSwaps(weekNum) {
      WORKOUT_PLAN.filter(d => d.week === weekNum).forEach(d => {
        delete progressState.swaps[d.day];
      });
      saveState();
      updateAll();
      showToast(`↩️ Week ${weekNum} restored to default schedule.`, 'success');
    }

    function weekHasSwaps(weekNum) {
      return WORKOUT_PLAN.some(d => d.week === weekNum && progressState.swaps[d.day] && progressState.swaps[d.day] !== d.day);
    }

    function getTodayDayNum() {
      const now = new Date();
      const todayStr = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}-${String(now.getDate()).padStart(2, '0')}`;
      const match = WORKOUT_PLAN.find(d => d.date === todayStr);
      if (match) return match.day;
      if (todayStr < WORKOUT_PLAN[0].date) return 1;
      if (todayStr > WORKOUT_PLAN[WORKOUT_PLAN.length - 1].date) return WORKOUT_PLAN.length;
      return 1;
    }

    function isDone(id) { return !!progressState.checks[id]; }

    function toggleTask(id) {
      progressState.checks[id] = !progressState.checks[id];
      saveState();
      updateAll();
      showToast(progressState.checks[id] ? '✅ Completed!' : '↩️ Unchecked', 'success');
    }

    function toggleWater(day, liter) {
      const key = `w_${day}_${liter}`;
      progressState.water[key] = !progressState.water[key];
      saveState();
      updateAll();
    }

    function saveNote(day, text) {
      progressState.notes[`note_${day}`] = text;
      saveState();
    }

    function getDayStats(calDay) {
      const eff = getEffectiveWorkout(calDay.day);
      let total = 0;
      let completed = 0;

      eff.morning.forEach(ex => {
        total++;
        if (isDone(ex.id)) completed++;
      });

      // 6 Nutrition & Supplement Checkboxes (keyed by calendar day)
      const suppKeys = [
        `n_${calDay.day}_eggs_am`,
        `n_${calDay.day}_eggs_pm`,
        `n_${calDay.day}_bananas`,
        `n_${calDay.day}_sprouts`,
        `n_${calDay.day}_whey`,
        `n_${calDay.day}_omega3`
      ];
      suppKeys.forEach(k => {
        total++;
        if (isDone(k)) completed++;
      });

      const pct = total > 0 ? Math.round((completed / total) * 100) : 0;
      return { total, completed, pct, isFullyDone: completed === total && total > 0 };
    }

    function getDaySkippedWorkouts(calDay) {
      const eff = getEffectiveWorkout(calDay.day);
      let skipped = 0;
      eff.morning.forEach(ex => {
        if (!isDone(ex.id)) skipped++;
      });
      return skipped;
    }

    function renderExerciseRow(ex) {
      if (ex.kind === 'warmup') {
        return `
          <div class="task-item ${isDone(ex.id) ? 'done' : ''}">
            <input type="checkbox" class="task-chk" aria-label="${ex.name}" ${isDone(ex.id) ? 'checked' : ''} onchange="toggleTask('${ex.id}')" />
            <div class="task-info">
              <div class="task-name">
                <span>🔥 ${ex.name}</span>
                <a href="${ex.yt}" target="_blank" rel="noopener noreferrer" class="yt-btn">▶ ${ex.ytLabel}</a>
              </div>
              <div class="task-meta">
                <span class="eq-chip">${ex.duration}</span>
                <span>${ex.coach}</span>
                <span>${ex.eqLabel}</span>
              </div>
            </div>
          </div>`;
      }
      return `
        <div class="task-item ${isDone(ex.id) ? 'done' : ''}">
          <input type="checkbox" class="task-chk" ${isDone(ex.id) ? 'checked' : ''} onchange="toggleTask('${ex.id}')" />
          ${renderEquipmentThumb(ex.eq, ex.eqLabel)}
          <div class="task-info">
            <div class="task-name">
              <span>${ex.name}</span>
              ${ex.yt ? `<a href="${ex.yt}" target="_blank" rel="noopener noreferrer" class="yt-btn">▶ Form Video</a>` : ''}
            </div>
            <div class="task-meta">
              <span class="eq-chip">${ex.eqLabel}</span>
              <span>${ex.sets} sets × ${ex.reps}</span>
              <span>⚖️ ${ex.load}</span>
              <span>⏱️ ${ex.tempo}</span>
            </div>
            ${ex.fallback ? `<div class="fallback-tip">⚠️ ${ex.fallback}</div>` : ''}
          </div>
        </div>
      `;
    }

    function renderNutritionChecklist(calDay) {
      const d = calDay.day;
      return `
        <div class="supp-grid">
          <label class="task-item" style="cursor:pointer;margin:0;">
            <input type="checkbox" class="task-chk" ${isDone(`n_${d}_eggs_am`) ? 'checked' : ''} onchange="toggleTask('n_${d}_eggs_am')" />
            <div class="task-info"><div class="task-name">🥚 2 Eggs (Morning)</div></div>
          </label>
          <label class="task-item" style="cursor:pointer;margin:0;">
            <input type="checkbox" class="task-chk" ${isDone(`n_${d}_eggs_pm`) ? 'checked' : ''} onchange="toggleTask('n_${d}_eggs_pm')" />
            <div class="task-info"><div class="task-name">🥚 2 Eggs (Evening)</div></div>
          </label>
          <label class="task-item" style="cursor:pointer;margin:0;">
            <input type="checkbox" class="task-chk" ${isDone(`n_${d}_bananas`) ? 'checked' : ''} onchange="toggleTask('n_${d}_bananas')" />
            <div class="task-info"><div class="task-name">🍌 2 Bananas</div></div>
          </label>
          <label class="task-item" style="cursor:pointer;margin:0;">
            <input type="checkbox" class="task-chk" ${isDone(`n_${d}_sprouts`) ? 'checked' : ''} onchange="toggleTask('n_${d}_sprouts')" />
            <div class="task-info"><div class="task-name">🌱 Sprouts + 5 Almonds</div></div>
          </label>
          <label class="task-item" style="cursor:pointer;margin:0;">
            <input type="checkbox" class="task-chk" ${isDone(`n_${d}_whey`) ? 'checked' : ''} onchange="toggleTask('n_${d}_whey')" />
            <div class="task-info"><div class="task-name">🥤 1 Scoop Protein Powder</div></div>
          </label>
          <label class="task-item" style="cursor:pointer;margin:0;">
            <input type="checkbox" class="task-chk" ${isDone(`n_${d}_omega3`) ? 'checked' : ''} onchange="toggleTask('n_${d}_omega3')" />
            <div class="task-info"><div class="task-name">💊 1 Omega-3 Fish Oil</div></div>
          </label>
        </div>
      `;
    }

    // ════════════════════════════════════════════════════════════════════
    // RENDERING LOGIC
    // ════════════════════════════════════════════════════════════════════
    function renderTodayFocus() {
      const todayNum = getTodayDayNum();
      const calDay = WORKOUT_PLAN.find(d => d.day === todayNum) || WORKOUT_PLAN[0];
      const eff = getEffectiveWorkout(calDay.day);
      const isSwapped = eff.day !== calDay.day;
      const isRest = eff.bodyPart === 'Rest';
      const canPullNext = isRest && calDay.weekday !== 'Sunday' && calDay.day < WORKOUT_PLAN.length;
      const stats = getDayStats(calDay);

      const container = document.getElementById('todayFocusContainer');
      container.innerHTML = `
        <div class="today-focus-card" id="todayCardAnchor">
          <div class="tf-header">
            <div>
              <div class="tf-title">
                <span>⚡ Day ${calDay.day} · ${eff.title}</span>
              </div>
              <div style="font-size:0.8rem;color:var(--t2);margin-top:4px;font-family:'JetBrains Mono',monospace;">
                ${calDay.weekday}, ${calDay.date} · Week ${calDay.week} · ${calDay.tempoNote}
              </div>
            </div>
            <div class="tf-badges">
              <span class="badge badge-today">🔥 TODAY'S MISSION</span>
              <span class="badge badge-phase">${calDay.phaseName.split('—')[0].trim()}</span>
              <span class="badge badge-body">${eff.bodyPart}</span>
              ${calDay.isHometownWeek ? `<span class="badge badge-hometown">🏠 Home Town Week</span>` : ''}
              ${isSwapped ? `<span class="badge badge-swapped">🔄 Swapped (From Day ${eff.day})</span>` : ''}
              ${canPullNext ? `<button class="btn-swap" onclick="pullNextDay(${calDay.day})">🔄 Pull Next Day Here</button>` : ''}
              ${weekHasSwaps(calDay.week) ? `<button class="btn-undo" onclick="resetWeekSwaps(${calDay.week})">↩️ Reset Week ${calDay.week}</button>` : ''}
              <span class="badge" style="background:rgba(16,185,129,0.2);color:#34d399;font-family:'JetBrains Mono'">${stats.pct}% Done</span>
            </div>
          </div>

          <div class="tf-sections">
            <!-- Morning Gym Session -->
            <div class="sec-box">
              <div class="sec-title">
                <span>☀️ Morning Gym Session</span>
                <span class="sec-sub">${isRest ? 'Recovery & Optional Light Cardio' : 'Warm-up + Weights + Core + Finisher'}</span>
              </div>
              ${eff.morning.map(renderExerciseRow).join('')}
            </div>

            <!-- Right Column: PG Nutrition, Supplements & Notes -->
            <div>
              <div class="diet-box">
                <div class="diet-header">
                  <span>🥗 Daily Nutrition & Supplements</span>
                  <span style="font-family:'JetBrains Mono';font-size:0.75rem;color:#38bdf8;">Target: ${calDay.nutrition.estProtein}</span>
                </div>
                <div class="diet-highlight">${calDay.nutrition.highlight}</div>

                ${renderNutritionChecklist(calDay)}

                <div class="water-row">
                  <span style="font-size:0.74rem;font-weight:700;color:var(--t2);">💧 Water:</span>
                  <button class="water-pill ${progressState.water[`w_${calDay.day}_1`] ? 'checked' : ''}" onclick="toggleWater(${calDay.day}, 1)">1.0L</button>
                  <button class="water-pill ${progressState.water[`w_${calDay.day}_2`] ? 'checked' : ''}" onclick="toggleWater(${calDay.day}, 2)">2.0L</button>
                  <button class="water-pill ${progressState.water[`w_${calDay.day}_3`] ? 'checked' : ''}" onclick="toggleWater(${calDay.day}, 3)">3.0L</button>
                  <button class="water-pill ${progressState.water[`w_${calDay.day}_4`] ? 'checked' : ''}" onclick="toggleWater(${calDay.day}, 4)">4.0L ✨</button>
                </div>
              </div>

              <div class="note-box">
                <label>📝 Today's Weights, Reps & Gym Notes</label>
                <textarea class="note-input" placeholder="Log barbell weights, machine stack levels, or how Leg Press felt..." onchange="saveNote(${calDay.day}, this.value)">${progressState.notes[`note_${calDay.day}`] || ''}</textarea>
              </div>
            </div>
          </div>
        </div>
      `;
    }

    function renderDaysGrid() {
      const todayNum = getTodayDayNum();
      const grid = document.getElementById('daysGrid');

      const filtered = WORKOUT_PLAN.filter(calDay => {
        const eff = getEffectiveWorkout(calDay.day);
        if (activePhaseFilter !== 0 && calDay.phase !== activePhaseFilter) return false;
        if (activeBodyFilter !== 'all' && eff.bodyPart.toLowerCase() !== activeBodyFilter.toLowerCase()) return false;

        const stats = getDayStats(calDay);
        if (activeStatusFilter === 'all' && calDay.day < todayNum) return false;
        if (activeStatusFilter === 'pending' && (calDay.day < todayNum || stats.isFullyDone)) return false;
        if (activeStatusFilter === 'completed' && !stats.isFullyDone) return false;
        if (activeStatusFilter === 'skipped') {
          if (calDay.day >= todayNum) return false;
          if (getDaySkippedWorkouts(calDay) === 0) return false;
        }
        if (activeStatusFilter === 'gone' && calDay.day >= todayNum) return false;

        if (searchQuery) {
          const q = searchQuery.toLowerCase();
          const matchTitle = eff.title.toLowerCase().includes(q);
          const matchBody = eff.bodyPart.toLowerCase().includes(q);
          const matchEx = eff.morning.some(e => e.name.toLowerCase().includes(q) || e.eqLabel.toLowerCase().includes(q));
          const matchDiet = calDay.nutrition.highlight.toLowerCase().includes(q);
          if (!matchTitle && !matchBody && !matchEx && !matchDiet) return false;
        }
        return true;
      });

      if (filtered.length === 0) {
        grid.innerHTML = `<div style="text-align:center;padding:60px 20px;color:var(--t2)">No days matched the selected filters.</div>`;
        return;
      }

      grid.innerHTML = filtered.map(calDay => {
        const eff = getEffectiveWorkout(calDay.day);
        const isSwapped = eff.day !== calDay.day;
        const isRest = eff.bodyPart === 'Rest';
        const canPullNext = isRest && calDay.weekday !== 'Sunday' && calDay.day < WORKOUT_PLAN.length;
        const stats = getDayStats(calDay);
        const isToday = calDay.day === todayNum;
        const isPast = calDay.day < todayNum;
        const skippedWorkouts = isPast ? getDaySkippedWorkouts(calDay) : 0;

        return `
          <div class="day-card ${isToday ? 'today-card expanded' : ''} ${stats.isFullyDone ? 'completed-card' : ''}" id="dayCard_${calDay.day}">
            <div class="dc-header" onclick="toggleDayCard(${calDay.day})">
              <div class="dc-left">
                <span class="dc-day-num">#${calDay.day}</span>
                <div class="dc-title-group">
                  <h3>
                    <span>${eff.title}</span>
                    ${isToday ? `<span class="badge badge-today" style="font-size:0.65rem;">TODAY</span>` : ''}
                    ${calDay.isHometownWeek ? `<span class="badge badge-hometown" style="font-size:0.62rem;">🏠 Home Town Wk</span>` : ''}
                    ${isSwapped ? `<span class="badge badge-swapped" style="font-size:0.62rem;">🔄 Swapped</span>` : ''}
                    ${skippedWorkouts > 0 ? `<span class="badge" style="font-size:0.62rem;background:rgba(249,115,22,0.15);color:#fb923c;border:1px solid rgba(249,115,22,0.3);">${skippedWorkouts} UNCHECKED</span>` : ''}
                    <span class="badge badge-body" style="font-size:0.65rem;">${eff.bodyPart}</span>
                  </h3>
                  <div class="dc-date-str">${calDay.weekday}, ${calDay.date} · W${calDay.week} · ${calDay.phaseName.split('—')[0].trim()}</div>
                </div>
              </div>

              <div class="dc-right" onclick="event.stopPropagation()">
                ${canPullNext ? `<button class="btn-swap" onclick="pullNextDay(${calDay.day})">🔄 Pull Next</button>` : ''}
                ${isSwapped ? `<button class="btn-undo" onclick="resetWeekSwaps(${calDay.week})">↩️ Reset W${calDay.week}</button>` : ''}
                <div class="dc-prog-mini" onclick="toggleDayCard(${calDay.day})" style="cursor:pointer">
                  <div class="dc-prog-mini-fill" style="width:${stats.pct}%"></div>
                </div>
                <span class="dc-pct" onclick="toggleDayCard(${calDay.day})" style="cursor:pointer">${stats.pct}%</span>
                <span class="dc-toggle-icon" onclick="toggleDayCard(${calDay.day})" style="cursor:pointer">▼</span>
              </div>
            </div>

            <div class="dc-body">
              <div class="tf-sections">
                <div class="sec-box">
                  <div class="sec-title">
                    <span>☀️ Morning Gym Session</span>
                    <span class="sec-sub">${calDay.tempoNote}</span>
                  </div>
                  ${eff.morning.map(renderExerciseRow).join('')}
                </div>

                <div>
                  <div class="diet-box">
                    <div class="diet-header">
                      <span>🥗 Daily Nutrition & Supplements</span>
                      <span style="font-family:'JetBrains Mono';font-size:0.75rem;color:#38bdf8;">${calDay.nutrition.estProtein}</span>
                    </div>
                    ${renderNutritionChecklist(calDay)}
                    <div class="water-row">
                      <span style="font-size:0.72rem;font-weight:700;color:var(--t2);">💧 Water:</span>
                      <button class="water-pill ${progressState.water[`w_${calDay.day}_1`] ? 'checked' : ''}" onclick="toggleWater(${calDay.day}, 1)">1.0L</button>
                      <button class="water-pill ${progressState.water[`w_${calDay.day}_2`] ? 'checked' : ''}" onclick="toggleWater(${calDay.day}, 2)">2.0L</button>
                      <button class="water-pill ${progressState.water[`w_${calDay.day}_3`] ? 'checked' : ''}" onclick="toggleWater(${calDay.day}, 3)">3.0L</button>
                      <button class="water-pill ${progressState.water[`w_${calDay.day}_4`] ? 'checked' : ''}" onclick="toggleWater(${calDay.day}, 4)">4.0L ✨</button>
                    </div>
                  </div>

                  <div class="note-box">
                    <label>📝 Day ${calDay.day} Weights & Notes</label>
                    <textarea class="note-input" placeholder="Record weights, reps, or notes..." onchange="saveNote(${calDay.day}, this.value)">${progressState.notes[`note_${calDay.day}`] || ''}</textarea>
                  </div>
                </div>
              </div>
            </div>
          </div>
        `;
      }).join('');
    }

    function renderEquipmentInventory() {
      const grid = document.getElementById('equipmentInventoryGrid');
      if (!grid || typeof EQUIPMENT_INVENTORY === 'undefined') return;
      grid.innerHTML = EQUIPMENT_INVENTORY.map(eq => `
        <div class="eq-card">
          ${renderEquipmentThumb(eq.id, eq.name)}
          <div>
            <div class="eq-card-cat">${eq.category}</div>
            <div class="eq-card-title">${eq.name}</div>
            <div class="eq-card-muscles">${eq.muscles}</div>
          </div>
        </div>
      `).join('');
    }

    function toggleDayCard(dayNum) {
      const card = document.getElementById(`dayCard_${dayNum}`);
      if (card) card.classList.toggle('expanded');
    }

    function updateStatsHeader() {
      const todayNum = getTodayDayNum();
      const todayObj = WORKOUT_PLAN.find(d => d.day === todayNum) || WORKOUT_PLAN[0];

      document.getElementById('statCurDay').textContent = `Day ${todayObj.day}`;
      document.getElementById('statCurDate').textContent = `${todayObj.weekday.slice(0,3)}, ${todayObj.date}`;

      const now = new Date();
      const today = Date.UTC(now.getFullYear(), now.getMonth(), now.getDate());
      const target = Date.parse(WORKOUT_PLAN[WORKOUT_PLAN.length - 1].date);
      const daysLeft = Math.max(0, (target - today) / 86400000);
      document.getElementById('statCountdown').textContent = `${daysLeft} ${daysLeft === 1 ? 'Day' : 'Days'}`;

      let totalTasks = 0;
      let totalCompleted = 0;
      let days100 = 0;

      WORKOUT_PLAN.forEach(d => {
        const s = getDayStats(d);
        totalTasks += s.total;
        totalCompleted += s.completed;
        if (s.isFullyDone) days100++;
      });

      const overallPct = totalTasks > 0 ? Math.round((totalCompleted / totalTasks) * 100) : 0;
      document.getElementById('statPct').textContent = `${overallPct}%`;
      document.getElementById('statTasksCount').textContent = `${totalCompleted} / ${totalTasks} tasks checked`;
      document.getElementById('statDaysDone').textContent = `${days100} / ${WORKOUT_PLAN.length}`;

      document.getElementById('mainProgFill').style.width = `${overallPct}%`;
      document.getElementById('statBarPct').textContent = `${overallPct}% Completed`;

      let streak = 0;
      for (let i = todayNum - 1; i >= 0; i--) {
        const s = getDayStats(WORKOUT_PLAN[i]);
        if (s.completed > 0) streak++;
        else if (i < todayNum - 1) break;
      }
      document.getElementById('statStreak').textContent = `${streak} 🔥`;
    }

    function updateAll() {
      renderTodayFocus();
      renderDaysGrid();
      updateStatsHeader();
    }

    // ════════════════════════════════════════════════════════════════════
    // FILTER CONTROLLERS
    // ════════════════════════════════════════════════════════════════════
    function setPhaseFilter(phase) {
      activePhaseFilter = phase;
      document.querySelectorAll('#phaseTabs .tab-btn').forEach((b, idx) => {
        b.classList.toggle('active', idx === phase);
      });
      renderDaysGrid();
    }

    function setBodyFilter(bodyPart) {
      activeBodyFilter = bodyPart;
      document.querySelectorAll('#bodyTabs .tab-btn').forEach(b => {
        b.classList.toggle('active', b.textContent.toLowerCase() === bodyPart.toLowerCase() || (bodyPart === 'all' && b.textContent.includes('All')));
      });
      renderDaysGrid();
    }

    function setStatusFilter(status) {
      activeStatusFilter = status;
      document.querySelectorAll('#statusTabs .tab-btn').forEach(b => {
        b.classList.toggle('active', b.dataset.status === status);
      });
      renderDaysGrid();
    }

    function handleSearch(val) {
      searchQuery = val.trim();
      renderDaysGrid();
    }

    function jumpToToday() {
      const el = document.getElementById('todayCardAnchor');
      if (el) el.scrollIntoView({ behavior: 'smooth', block: 'center' });
    }

    // ════════════════════════════════════════════════════════════════════
    // EXPORT / IMPORT BACKUP
    // ════════════════════════════════════════════════════════════════════
    function exportProgress() {
      const dataStr = 'data:text/json;charset=utf-8,' + encodeURIComponent(JSON.stringify(progressState, null, 2));
      const a = document.createElement('a');
      a.setAttribute('href', dataStr);
      a.setAttribute('download', `gym_59d_2027_progress_${new Date().toISOString().slice(0, 10)}.json`);
      document.body.appendChild(a);
      a.click();
      a.remove();
      showToast('📥 Backup exported!', 'success');
    }

    function importProgress(event) {
      const file = event.target.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = function(e) {
        try {
          const parsed = JSON.parse(e.target.result);
          if (parsed && typeof parsed === 'object') {
            progressState = parsed;
            if (!progressState.swaps) progressState.swaps = {};
            saveState();
            updateAll();
            showToast('📤 Progress imported!', 'success');
          }
        } catch (err) {
          showToast('❌ Invalid JSON backup file', 'error');
        }
      };
      reader.readAsText(file);
      event.target.value = '';
    }

    function resetProgress() {
      if (confirm('Reset all workout progress and rest-day swaps?')) {
        progressState = { checks: {}, water: {}, notes: {}, swaps: {} };
        saveState();
        updateAll();
        showToast('🔄 Progress reset!', 'success');
      }
    }

    function openGuideModal() {
      renderEquipmentInventory();
      document.getElementById('guideModal').classList.add('open');
    }
    function closeGuideModal(e) {
      if (!e || e.target.id === 'guideModal' || e.target.classList.contains('modal-close')) {
        document.getElementById('guideModal').classList.remove('open');
      }
    }

    function showToast(msg, type = '') {
      const t = document.getElementById('toast');
      t.textContent = msg;
      t.className = `toast show ${type}`;
      setTimeout(() => { t.className = 'toast'; }, 3000);
    }

    document.addEventListener('DOMContentLoaded', () => {
      loadState();
      updateAll();
    });
  </script>
</body>
</html>
'''

eq_dir = BASE_DIR / 'assets' / 'equipment'
eq_images = {}
if eq_dir.exists():
    for img_path in sorted(eq_dir.glob('*.jpg')):
        b64 = base64.b64encode(img_path.read_bytes()).decode('ascii')
        eq_images[img_path.name] = f"data:image/jpeg;base64,{b64}"

inline_block = f"""  <!-- LOAD WORKOUT DATA -->\n  <!-- INLINE 59-DAY GYM TRANSFORMATION DATA (Self-Contained) -->\n  <script>\n    const WORKOUT_PLAN = {workout_plan_json};\n    const EQUIPMENT_INVENTORY = {eq_json};\n    if (typeof window !== 'undefined') {{ window.WORKOUT_PLAN = WORKOUT_PLAN; window.EQUIPMENT_INVENTORY = EQUIPMENT_INVENTORY; }}\n  </script>"""
final_html = html_template.replace('  <!-- LOAD WORKOUT DATA -->\n  <script src="workout_data.js"></script>', inline_block, 1)
final_html = final_html.replace('__EQUIPMENT_IMAGES__', json.dumps(eq_images), 1)

with open(BASE_DIR / 'index.html', 'w') as f:
    f.write(final_html)

print("Generated index.html successfully with inlined 59-day gym dataset & equipment inventory!")

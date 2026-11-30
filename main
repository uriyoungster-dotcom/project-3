<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>חיזוי איכות יין – פרויקט 3</title>
<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;500;700;800&display=swap" rel="stylesheet">
<style>
  :root { --wine:#6b1d2a; --wine2:#8f2a3b; --soft:#f3e4e6; --bg:#faf6f0; --ink:#2a2023; --muted:#7a6d70;
          --line:#e8ddd6; --good:#2f7d4f; --model:#3a5f9a; }
  * { box-sizing: border-box; }
  body { margin:0; font-family:"Heebo",system-ui,sans-serif; background:var(--bg); color:var(--ink); line-height:1.6; }
  header { background:var(--wine); color:#fff; padding:32px 20px; }
  .wrap { max-width:960px; margin:0 auto; }
  header h1 { margin:0; font-size:2rem; font-weight:800; }
  header p { margin:4px 0 14px; opacity:.85; }
  header a { color:#fff; font-weight:700; background:rgba(255,255,255,.15); padding:8px 14px; border-radius:10px; text-decoration:none; margin-left:6px; display:inline-block; margin-top:4px; }
  main { padding:28px 20px 60px; }
  .card { background:#fff; border:1px solid var(--line); border-radius:16px; padding:22px; margin-bottom:18px; }
  h2 { color:var(--wine); margin:0 0 10px; } h3 { margin:0 0 8px; }
  .muted { color:var(--muted); }
  .btn { background:var(--wine); color:#fff; border:0; font:inherit; font-weight:700; padding:12px 22px; border-radius:12px; cursor:pointer; }
  .btn:hover { background:var(--wine2); }
  .eq { direction:ltr; text-align:center; font-family:ui-monospace,monospace; background:var(--bg); padding:12px; border-radius:12px; overflow-x:auto; }
  .metrics { display:grid; grid-template-columns:repeat(auto-fit,minmax(170px,1fr)); gap:12px; margin-top:12px; }
  .metric { background:var(--bg); border-radius:12px; padding:12px; text-align:center; }
  .metric b { display:block; font-size:1.45rem; color:var(--wine); }

  /* code */
  .nb-md { margin:14px 0 6px; font-weight:500; }
  pre.code, pre.out { direction:ltr; text-align:left; margin:0; padding:14px 16px; border-radius:12px; overflow-x:auto; font-size:.86rem; }
  pre.code { background:#fbfbfc; border:1px solid var(--line); }
  pre.out { background:#f6f1ec; color:#4a3f42; margin-top:6px; font-size:.8rem; }

  /* game */
  .scorebar { display:flex; gap:12px; flex-wrap:wrap; align-items:center; justify-content:space-between; }
  .pill { padding:6px 14px; border-radius:999px; font-weight:700; margin-right:6px; }
  .pill.you { background:#e7f2ea; color:var(--good); } .pill.model { background:#e6ecf6; color:var(--model); }
  .grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:12px; margin:16px 0; }
  .feat { border:1px solid var(--line); border-radius:12px; padding:12px 14px; }
  .feat .name { font-weight:700; } .feat .val { font-size:1.5rem; font-weight:800; color:var(--wine); }
  .feat .unit, .feat .hint { font-size:.82rem; color:var(--muted); }
  .track { position:relative; height:8px; border-radius:4px; background:var(--line); margin:8px 0 4px; direction:ltr; }
  .track .dot { position:absolute; top:-4px; width:16px; height:16px; margin-left:-8px; border-radius:50%; background:var(--wine); }
  .track .avg { position:absolute; top:-3px; width:2px; height:14px; background:var(--muted); }
  .choices { display:flex; gap:8px; flex-wrap:wrap; justify-content:center; margin:10px 0; }
  .choices button { width:56px; height:56px; border-radius:14px; border:2px solid var(--line); background:#fff; font:inherit;
                    font-size:1.35rem; font-weight:800; cursor:pointer; color:var(--ink); }
  .choices button:hover:not(:disabled) { border-color:var(--wine); color:var(--wine); }
  .choices button.picked { background:var(--wine); color:#fff; border-color:var(--wine); }
  .reveal { display:grid; grid-template-columns:repeat(3,1fr); gap:10px; text-align:center; margin-top:14px; }
  .reveal div { border-radius:12px; padding:10px; background:var(--bg); } .reveal b { display:block; font-size:1.6rem; }
  .verdict { text-align:center; font-weight:700; margin-top:10px; font-size:1.1rem; }
  table { width:100%; border-collapse:collapse; margin:12px 0; }
  td, th { padding:8px 10px; border-bottom:1px solid var(--line); text-align:right; }
  .big { font-size:1.4rem; font-weight:800; text-align:center; margin:8px 0; }
  .slider-row { display:grid; grid-template-columns:170px 1fr 64px; gap:12px; align-items:center; margin:8px 0; }
  .slider-row input { width:100%; accent-color:var(--wine); direction:ltr; }
  .slider-row output { font-weight:700; text-align:center; }
  .predict-out { text-align:center; font-size:2rem; font-weight:800; color:var(--wine); margin-top:8px; }
  @media (max-width:600px) { .slider-row { grid-template-columns:1fr; } .reveal { grid-template-columns:1fr; } }
</style>
</head>
<body>
<header>
  <div class="wrap">
    <h1>🍷 חיזוי איכות יין אדום</h1>
    <p>פרויקט 3 – רגרסיה ליניארית במספר מאפיינים</p>
    <a href="#project">הפרויקט</a><a href="#code">הקוד</a><a href="#game">🎮 המיני-משחק</a>
  </div>
</header>

<main class="wrap">
  <!-- PROJECT -->
  <div class="card" id="project">
    <h2>על הפרויקט</h2>
    <p><b>הדאטה:</b> הדאטהסט <bdi>Red Wine Quality</bdi> מ-Kaggle – 1,599 יינות אדומים מפורטוגל.<br>
       <b>מה המודל חוזה:</b> את ציון האיכות שנתנו ליין טועמים מקצועיים, בסולם 0–10.<br>
       <b>לפי מה:</b> 4 מדידות כימיות – אחוז אלכוהול, חומציות נדיפה, סולפטים וחומצת לימון.</p>
    <h3>המשוואה שהמודל למד</h3>
    <div class="eq" id="equation"></div>
    <div class="metrics" id="metrics"></div>
  </div>

  <div class="card">
    <h3>נסה בעצמך</h3>
    <p class="muted">הזז את המחוונים, והמודל יחזה את ציון האיכות של יין עם הנתונים האלה.</p>
    <div id="sliders"></div>
    <div class="predict-out" id="predict-out"></div>
  </div>

  <!-- CODE -->
  <div class="card" id="code">
    <h2>הקוד</h2>
    <p class="nb-md">הגדרתי את מקור הנתונים ואת העמודות, וייבאתי את הספריות הדרושות.</p>
    <pre class="code">KAGGLE_DATASET = &quot;uciml/red-wine-quality-cortez-et-al-2009&quot;
FEATURE_COLUMNS = [&quot;alcohol&quot;, &quot;volatile acidity&quot;, &quot;sulphates&quot;, &quot;citric acid&quot;]
TARGET_COLUMN = &quot;quality&quot;

import kagglehub
import pandas as pd
import os
import numpy as np</pre>
    <p class="nb-md">הורדתי וטענתי את נתוני היין לטבלה והצגתי אותם.</p>
    <pre class="code">def load_data():

    # Download latest version
    path = kagglehub.dataset_download(KAGGLE_DATASET)

    csv_path = os.path.join(path, &quot;winequality-red.csv&quot;)
    data = pd.read_csv(csv_path)

    return data


data = load_data()
data.dropna()
data</pre>
    <pre class="out">[1599 rows x 12 columns]</pre>
    <p class="nb-md">הפרדתי את הנתונים למאפייני הקלט ולציוני איכות היין.</p>
    <pre class="code">X = data[FEATURE_COLUMNS].to_numpy()
y = data[TARGET_COLUMN].to_numpy()</pre>
    <p class="nb-md">חישבתי תחזית בסיס לפי ממוצע ציוני האיכות ואת השגיאה המוחלטת הממוצעת שלה.</p>
    <pre class="code">baseline_prediction = np.mean(y)
baseline_loss = np.mean(np.abs(y - baseline_prediction))
print(baseline_prediction)</pre>
    <pre class="out">5.6360225140712945</pre>
    <p class="nb-md">אימנתי מודל רגרסיה ליניארית והצגתי את המשקלים ואת האיבר החופשי.</p>
    <pre class="code">from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit(X, y)

w_alcohol = model.coef_[0]
w_volatile = model.coef_[1]
w_sulphates = model.coef_[2]
w_citric = model.coef_[3]
b = model.intercept_

print(&quot;Alcohol Weight:&quot;, w_alcohol)
print(&quot;Volatile Weight:&quot;, w_volatile)
print(&quot;Sulphates Weight:&quot;, w_sulphates)
print(&quot;Citric Acid Weight:&quot;, w_citric)
print(&quot;B:&quot;, b)</pre>
    <pre class="out">Alcohol Weight:  0.3090781452926269
Volatile Weight:  -1.2650584518192973
Sulphates Weight:  0.6955161056654167
Citric Acid Weight:  -0.07912506173733946
B:  2.64591786702998</pre>
    <p class="nb-md">חיזיתי את איכות היין בנתוני האימון וחישבתי את השגיאה המוחלטת הממוצעת.</p>
    <pre class="code">y_hat = model.predict(X)

model_loss = np.mean(np.abs(y - y_hat))

print(model_loss)</pre>
    <pre class="out">0.515526054182995</pre>
    <p class="nb-md">קלטתי מהמשתמש מאפייני יין והצגתי את תחזית האיכות של המודל.</p>
    <pre class="code">user_alcohol = float(input(&quot;Enter Alcohol Precentage: &quot;))
user_volatile = float(input(&quot;Enter Volatile Acidity: &quot;))
user_sulphates = float(input(&quot;Enter Sulphates: &quot;))
user_citric = float(input(&quot;Enter Citric Acid: &quot;))
prediction = model.predict(np.array([[user_alcohol, user_volatile, user_sulphates, user_citric]]))[0]
print(&quot;Quality Index:&quot;, prediction)</pre>
    <pre class="out">Enter Alcohol Precentage: 9
Enter Volatile Acidity: 0.3
Enter Sulphates: 0.8
Enter Citric Acid: 0.1
5.596604017476432</pre>
  </div>

  <!-- GAME -->
  <div class="card" id="game">
    <h2>🎮 מיני-משחק: מי מבין ביין יותר – אתה או המודל?</h2>
    <div id="intro">
      <p>בכל סיבוב תקבל יין אמיתי מהדאטהסט, עם ארבע המדידות שהמודל מקבל. נחש איזה ציון קיבל מהטועמים.
         גם המודל מנחש, לפי המשקולות שלמד. בסוף נראה מי טעה פחות.</p>
      <p class="muted">טיפ: אלכוהול וסולפטים מעלים את הציון, חומציות נדיפה (טעם חומץ) מורידה אותו. רוב היינות מקבלים 5 או 6.</p>
      <p class="muted" id="pool-info"></p>
      <button class="btn" id="start-btn">מתחילים!</button>
    </div>

    <div id="round" hidden>
      <div class="scorebar">
        <h3 id="round-title"></h3>
        <div><span class="pill you" id="you-score"></span><span class="pill model" id="model-score"></span></div>
      </div>
      <div class="grid" id="wine-grid"></div>
      <p style="text-align:center;margin:0">מה ציון האיכות של היין הזה?</p>
      <div class="choices" id="choices"></div>
      <div id="reveal" hidden>
        <div class="reveal">
          <div>הניחוש שלך<b id="r-you"></b></div>
          <div>המודל חזה<b id="r-model" style="color:var(--model)"></b></div>
          <div>הציון האמיתי<b id="r-true" style="color:var(--wine)"></b></div>
        </div>
        <div class="verdict" id="r-verdict"></div>
        <div style="text-align:center;margin-top:12px"><button class="btn" id="next-btn"></button></div>
      </div>
    </div>

    <div id="final" hidden>
      <div class="big" id="final-verdict"></div>
      <table>
        <tr><th></th><th>נקודות</th><th>טעות ממוצעת (MAE)</th></tr>
        <tr><td>אתה</td><td id="f-you-pts"></td><td id="f-you-mae"></td></tr>
        <tr><td>המודל</td><td id="f-model-pts"></td><td id="f-model-mae"></td></tr>
        <tr><td>baseline (תמיד חוזה את הממוצע)</td><td id="f-base-pts"></td><td id="f-base-mae"></td></tr>
      </table>
      <p class="muted">ניקוד: 100 על פגיעה מדויקת, ופחות ככל שהטעות גדלה (טעות של 3 ומעלה = 0).</p>
      <button class="btn" id="again-btn">עוד משחק</button>
    </div>
  </div>
</main>

<script>
// ===== המודל מהמחברת (המשקולות שיצאו באימון) =====
const MODEL = {
  w: [0.3090781452926269, -1.2650584518192973, 0.6955161056654167, -0.07912506173733946],
  b: 2.64591786702998,
};
const BASELINE = 5.6360225140712945;   // ממוצע ציוני האיכות
const MODEL_MAE = 0.515526054182995;   // ה-loss של המודל במחברת

const FEATURES = ["alcohol", "volatile acidity", "sulphates", "citric acid"];
const INFO = {
  "alcohol":          { he: "אלכוהול",       unit: "% נפח",    step: 0.1,  d: 1, hint: "↑ מעלה ציון",  min: 8.4,  max: 14.9, mean: 10.42 },
  "volatile acidity": { he: "חומציות נדיפה", unit: "גרם/ליטר", step: 0.01, d: 2, hint: "↑ טעם חומץ, מוריד", min: 0.12, max: 1.58, mean: 0.53 },
  "sulphates":        { he: "סולפטים",       unit: "גרם/ליטר", step: 0.01, d: 2, hint: "↑ מעלה ציון",  min: 0.33, max: 2.0,  mean: 0.66 },
  "citric acid":      { he: "חומצת לימון",   unit: "גרם/ליטר", step: 0.01, d: 2, hint: "השפעה קטנה",   min: 0,    max: 1,    mean: 0.27 },
};

// יינות אמיתיים מהדאטהסט (מהפלט של המחברת). אם מעלים לריפו את winequality-red.csv – המשחק ישתמש בכל 1,599 היינות.
let WINES = [
  { "alcohol": 9.4,  "volatile acidity": 0.700, "sulphates": 0.56, "citric acid": 0.00, quality: 5 },
  { "alcohol": 9.8,  "volatile acidity": 0.880, "sulphates": 0.68, "citric acid": 0.00, quality: 5 },
  { "alcohol": 9.8,  "volatile acidity": 0.760, "sulphates": 0.65, "citric acid": 0.04, quality: 5 },
  { "alcohol": 9.8,  "volatile acidity": 0.280, "sulphates": 0.58, "citric acid": 0.56, quality: 6 },
  { "alcohol": 10.5, "volatile acidity": 0.600, "sulphates": 0.58, "citric acid": 0.08, quality: 5 },
  { "alcohol": 11.2, "volatile acidity": 0.550, "sulphates": 0.76, "citric acid": 0.10, quality: 6 },
  { "alcohol": 11.0, "volatile acidity": 0.510, "sulphates": 0.75, "citric acid": 0.13, quality: 6 },
  { "alcohol": 10.2, "volatile acidity": 0.645, "sulphates": 0.71, "citric acid": 0.12, quality: 5 },
  { "alcohol": 11.0, "volatile acidity": 0.310, "sulphates": 0.66, "citric acid": 0.47, quality: 6 },
];

const $ = id => document.getElementById(id);
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const predict = vals => vals.reduce((s, v, i) => s + MODEL.w[i] * v, MODEL.b);
const predictWine = wine => clamp(predict(FEATURES.map(f => wine[f])), 0, 10);
const points = err => Math.round(100 * Math.max(0, 1 - Math.abs(err) / 3));
const mae = (t, p) => t.reduce((s, y, i) => s + Math.abs(p[i] - y), 0) / t.length;

// ===== על הפרויקט =====
function renderProject(extra) {
  const names = ["alcohol", "volatile", "sulphates", "citric"];
  $("equation").textContent = "quality = " + MODEL.w.map((w, i) =>
    `${i === 0 ? (w < 0 ? "-" : "") : (w < 0 ? " - " : " + ")}${Math.abs(w).toFixed(3)}·${names[i]}`).join("")
    + ` + ${MODEL.b.toFixed(3)}`;
  $("metrics").innerHTML = `
    <div class="metric">חיזוי ה-baseline (ממוצע)<b>${BASELINE.toFixed(3)}</b></div>
    <div class="metric">ה-loss של המודל (MAE)<b>${MODEL_MAE.toFixed(3)}</b></div>` + (extra || "");
}

function renderSliders() {
  $("sliders").innerHTML = FEATURES.map((f, i) => { const s = INFO[f];
    return `<div class="slider-row"><label for="s${i}">${s.he} (${s.unit})</label>
      <input type="range" id="s${i}" min="${s.min}" max="${s.max}" step="${s.step}" value="${s.mean}">
      <output id="o${i}"></output></div>`; }).join("");
  const update = () => {
    const vals = FEATURES.map((f, i) => { const v = parseFloat($("s" + i).value); $("o" + i).textContent = v.toFixed(INFO[f].d); return v; });
    $("predict-out").textContent = `ציון חזוי: ${clamp(predict(vals), 0, 10).toFixed(2)} מתוך 10`;
  };
  document.querySelectorAll("#sliders input").forEach(el => el.addEventListener("input", update));
  update();
}

// ===== המיני-משחק =====
let game = null;
function newGame() {
  const rounds = Math.min(10, WINES.length);
  const pool = WINES.slice().sort(() => Math.random() - 0.5).slice(0, rounds);
  game = { pool, rounds, i: 0, you: [], model: [], truth: [], youPts: 0, modelPts: 0, basePts: 0 };
  $("intro").hidden = true; $("final").hidden = true; $("round").hidden = false;
  showRound();
}
function showRound() {
  const wine = game.pool[game.i];
  $("round-title").textContent = `סיבוב ${game.i + 1} מתוך ${game.rounds}`;
  $("you-score").textContent = `אתה: ${game.youPts}`;
  $("model-score").textContent = `המודל: ${game.modelPts}`;
  $("wine-grid").innerHTML = FEATURES.map(f => { const s = INFO[f];
    const pos = clamp(100 * (wine[f] - s.min) / (s.max - s.min), 0, 100), avg = 100 * (s.mean - s.min) / (s.max - s.min);
    return `<div class="feat"><div class="name">${s.he}</div>
      <div><span class="val">${wine[f].toFixed(s.d)}</span> <span class="unit">${s.unit}</span></div>
      <div class="track"><span class="avg" style="left:${avg}%"></span><span class="dot" style="left:${pos}%"></span></div>
      <div class="hint">קו אפור = ממוצע · ${s.hint}</div></div>`; }).join("");
  $("choices").innerHTML = "";
  for (let q = 3; q <= 8; q++) {
    const b = document.createElement("button"); b.textContent = q; b.onclick = () => answer(q, b); $("choices").appendChild(b);
  }
  $("reveal").hidden = true;
}
function answer(guess, btn) {
  const wine = game.pool[game.i], truth = wine.quality, m = predictWine(wine);
  document.querySelectorAll("#choices button").forEach(b => b.disabled = true);
  btn.classList.add("picked");
  game.you.push(guess); game.model.push(m); game.truth.push(truth);
  const yp = points(guess - truth), mp = points(m - truth);
  game.youPts += yp; game.modelPts += mp; game.basePts += points(BASELINE - truth);
  $("r-you").textContent = guess; $("r-model").textContent = m.toFixed(2); $("r-true").textContent = truth;
  const ye = Math.abs(guess - truth), me = Math.abs(m - truth);
  $("r-verdict").textContent = ye === 0 ? `בול! +${yp} לך, +${mp} למודל`
    : ye < me ? `ניצחת בסיבוב הזה! +${yp} לך, +${mp} למודל`
    : `המודל היה קרוב יותר. +${yp} לך, +${mp} למודל`;
  $("you-score").textContent = `אתה: ${game.youPts}`; $("model-score").textContent = `המודל: ${game.modelPts}`;
  $("next-btn").textContent = game.i + 1 < game.rounds ? "ליין הבא ←" : "לתוצאות ←";
  $("reveal").hidden = false;
}
function next() {
  game.i++;
  if (game.i < game.rounds) return showRound();
  $("round").hidden = true; $("final").hidden = false;
  const base = game.truth.map(() => BASELINE);
  $("f-you-pts").textContent = game.youPts; $("f-model-pts").textContent = game.modelPts; $("f-base-pts").textContent = game.basePts;
  $("f-you-mae").textContent = mae(game.truth, game.you).toFixed(2);
  $("f-model-mae").textContent = mae(game.truth, game.model).toFixed(2);
  $("f-base-mae").textContent = mae(game.truth, base).toFixed(2);
  $("final-verdict").textContent = game.youPts > game.modelPts ? "🏆 ניצחת את המודל! יש לך חך של סומלייה"
    : game.youPts === game.modelPts ? "🤝 תיקו מושלם" : "🤖 המודל ניצח הפעם. רוצה נקמה?";
}
$("start-btn").onclick = newGame; $("next-btn").onclick = next; $("again-btn").onclick = newGame;

// ===== טעינה =====
renderProject(); renderSliders();
$("pool-info").textContent = `במאגר המשחק: ${WINES.length} יינות.`;

// אם winequality-red.csv נמצא בריפו – טוענים את כל היינות
fetch("winequality-red.csv").then(r => r.ok ? r.text() : Promise.reject()).then(text => {
  const lines = text.trim().split(/\r?\n/), sep = lines[0].includes(";") ? ";" : ",";
  const clean = s => s.trim().replace(/^"|"$/g, "");
  const header = lines[0].split(sep).map(clean);
  const rows = lines.slice(1).map(l => { const v = l.split(sep).map(clean).map(Number), r = {};
    header.forEach((h, i) => r[h] = v[i]); return r; })
    .filter(r => [...FEATURES, "quality"].every(c => Number.isFinite(r[c])));
  if (rows.length < 20) return;
  WINES = rows;
  for (const f of FEATURES) { const v = rows.map(r => r[f]);
    INFO[f].min = Math.min(...v); INFO[f].max = Math.max(...v); INFO[f].mean = v.reduce((a, b) => a + b, 0) / v.length; }
  const y = rows.map(r => r.quality);
  renderProject(`<div class="metric">ה-loss של ה-baseline (MAE)<b>${mae(y, y.map(() => BASELINE)).toFixed(3)}</b></div>`);
  renderSliders();
  $("pool-info").textContent = `במאגר המשחק: ${rows.length} יינות.`;
}).catch(() => {});
</script>
</body>
</html>

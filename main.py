import os
from flask import Flask, render_template_string

app = Flask(__name__)

# Replace this URL with your APK / Google Drive / MediaFire download link.
DOWNLOAD_URL = os.environ.get(
    "DOWNLOAD_URL",
    "https://t.me/axemoteserver"
)

PAGE = r"""
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#08020f">
  <meta name="description" content="AX EMOTE SERVER APK UPDATE — download the latest update.">
  <title>AX EMOTE SERVER APK UPDATE</title>
  <style>
    :root { --pink:#ff35d2; --yellow:#ffe36e; --purple:#6c2bff; }
    * { box-sizing:border-box; }
    html { min-height:100%; }
    body {
      margin:0; min-height:100vh; color:#fff; font-family:Arial,Helvetica,sans-serif;
      background:#050308 url("/static/background.jpg") center center / cover fixed no-repeat;
      display:flex; align-items:center; justify-content:center; padding:28px 16px;
      overflow-x:hidden; position:relative;
    }
    body:before {
      content:""; position:fixed; inset:0; z-index:0;
      background:linear-gradient(145deg,rgba(3,0,12,.88),rgba(5,0,13,.76) 48%,rgba(0,0,0,.91));
      backdrop-filter:blur(2px);
    }
    .stars { position:fixed; inset:0; z-index:0; pointer-events:none; overflow:hidden; }
    .star { position:absolute; width:4px; height:4px; border-radius:50%; background:var(--yellow);
      box-shadow:0 0 12px currentColor; opacity:.75; animation:twinkle 2.5s infinite alternate; }
    @keyframes twinkle { from{opacity:.2;transform:scale(.7)} to{opacity:1;transform:scale(1.35)} }
    .wrap { width:min(100%,560px); position:relative; z-index:1; text-align:center; padding:36px 22px 30px;
      border:1px solid rgba(255,53,210,.45); border-radius:28px;
      background:rgba(9,4,22,.72); box-shadow:0 0 35px rgba(255,53,210,.16), inset 0 0 28px rgba(108,43,255,.10);
      backdrop-filter:blur(12px); }
    .tag { display:inline-block; padding:8px 16px; border:1px solid rgba(255,227,110,.7);
      border-radius:30px; color:var(--yellow); letter-spacing:3px; font-size:11px; font-weight:800; }
    .logo { width:84px; height:84px; margin:22px auto 16px; display:grid; place-items:center;
      border-radius:24px; color:var(--yellow); font-size:34px; font-weight:1000;
      background:linear-gradient(145deg,#32106e,#120626); border:2px solid var(--pink);
      box-shadow:0 0 22px rgba(255,53,210,.55); transform:rotate(-7deg); }
    h1 { margin:0; line-height:1.08; font-size:clamp( thirty, 8vw, 48px); font-size:clamp(30px,8vw,48px);
      font-weight:1000; letter-spacing:1px; color:var(--yellow);
      -webkit-text-stroke:1px #ff8bdc; text-shadow:3px 4px 0 #7c16a8,0 0 22px rgba(255,53,210,.5); }
    h1 span { display:block; color:#fff1a6; }
    .subtitle { color:#e9dff5; margin:17px auto 0; max-width:410px; line-height:1.7; font-size:15px; }
    .features { display:flex; flex-wrap:wrap; gap:9px; justify-content:center; margin:24px 0 27px; }
    .feature { font-size:12px; color:#f5eaff; border:1px solid rgba(255,255,255,.18);
      background:rgba(255,255,255,.06); border-radius:30px; padding:9px 13px; }
    .download {
      display:inline-flex; justify-content:center; align-items:center; gap:10px; width:min(100%,340px);
      padding:17px 22px; border-radius:50px; color:#19051d; text-decoration:none; font-weight:1000;
      letter-spacing:1.8px; font-size:16px; background:linear-gradient(100deg,#ff35d2,#ff9c83,#ffe36e);
      box-shadow:0 0 22px rgba(255,53,210,.48); border:2px solid rgba(255,255,255,.7);
      animation:pulseZoom 1.45s ease-in-out infinite; transition:filter .2s, transform .2s; }
    .download:hover { filter:brightness(1.12); transform:scale(1.04); }
    @keyframes pulseZoom { 0%,100%{transform:scale(1)} 50%{transform:scale(1.065)} }
    .note { color:#bdb0ca; font-size:12px; margin:18px 0 0; line-height:1.6; }
    .footer { margin-top:30px; color:#c8b4d8; font-size:11px; letter-spacing:4px; }
    .line { width:130px; height:2px; margin:12px auto 0; background:linear-gradient(90deg,transparent,var(--pink),var(--yellow),transparent); }
    @media(max-width:420px) { .wrap{padding:30px 16px 25px} .subtitle{font-size:14px} }
    @media(prefers-reduced-motion:reduce) { *,*:before,*:after{animation:none!important;scroll-behavior:auto!important} }
  </style>
</head>
<body>
  <div class="stars" aria-hidden="true">
    <i class="star" style="left:8%;top:13%"></i><i class="star" style="left:83%;top:18%;background:#36e9ff"></i>
    <i class="star" style="left:22%;top:77%;background:#d94cff"></i><i class="star" style="left:91%;top:69%"></i>
    <i class="star" style="left:69%;top:87%;background:#36e9ff"></i><i class="star" style="left:48%;top:8%;background:#d94cff"></i>
    <i class="star" style="left:13%;top:53%;background:#36e9ff"></i><i class="star" style="left:76%;top:45%"></i>
  </div>
  <main class="wrap">
    <div class="tag">✦ OFFICIAL UPDATE ✦</div>
    <div class="logo">AX</div>
    <h1>AX EMOTE <span>SERVER</span> APK UPDATE</h1>
    <p class="subtitle">Level up your game experience! Get the latest AX Emote Server update and enjoy a fresh, stylish experience.</p>
    <div class="features">
      <span class="feature">⚡ Latest Update</span>
      <span class="feature">🎮 Gaming Style</span>
      <span class="feature">🛡️ Easy Download</span>
    </div>
    <a class="download" href="{{ download_url }}" target="_blank" rel="noopener noreferrer">⬇ DOWNLOAD NOW</a>
    <p class="note">Tap the button above to get the APK.<br>Make sure you download from a trusted source.</p>
    <div class="footer">AX ROMJAN YT<div class="line"></div></div>
  </main>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE, download_url=DOWNLOAD_URL)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=False)

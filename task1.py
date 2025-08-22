# app.py
from flask import Flask, Response

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Responsive Landing Page</title>
<style>
  :root{
    --nav-bg: transparent;
    --nav-text: #ffffff;
    --nav-bg-scrolled: #0f1226ee;
    --nav-text-scrolled: #f7f7f7;
    --accent: #ff3b3b;
  }

  *{box-sizing:border-box; margin:0; padding:0}
  body{
    font-family: system-ui, -apple-system, Segoe UI, Roboto, Ubuntu, Cantarell, 'Helvetica Neue', Arial, 'Noto Sans', 'Apple Color Emoji','Segoe UI Emoji', 'Segoe UI Symbol';
    color:#e9e9f1;
    background: radial-gradient(1200px 800px at 10% -10%, #2b2f64 0%, #161728 40%, #0c0c14 100%);
    line-height:1.6;
  }

  /* ===== Fixed Nav ===== */
  .nav{
    position:fixed; top:0; left:0; right:0;
    display:flex; align-items:center; justify-content:space-between;
    padding: 14px clamp(16px, 4vw, 40px);
    backdrop-filter: blur(6px);
    background: var(--nav-bg);
    z-index:1000;
    transition: background 220ms ease, box-shadow 220ms ease, transform 220ms ease;
  }
  .brand{
    font-weight:800; letter-spacing:.5px;
    color: var(--nav-text); text-decoration:none; font-size:1.2rem;
  }
  .brand span{ color: var(--accent); }
  .menu{ display:flex; gap: clamp(12px, 3vw, 28px); list-style:none; }
  .menu a{
    color: var(--nav-text); text-decoration:none; font-weight:600;
    padding: 8px 10px; border-radius: 10px; transition: transform 160ms ease, background 160ms ease;
  }
  .menu a:hover, .menu a:focus-visible{
    background: #ffffff14;
    transform: translateY(-2px);
  }

  /* When page is scrolled */
  .nav.scrolled{
    background: var(--nav-bg-scrolled);
    box-shadow: 0 6px 30px #00000055;
  }
  .nav.scrolled .menu a,
  .nav.scrolled .brand{
    color: var(--nav-text-scrolled);
  }

  /* ===== Mobile toggle ===== */
  .toggle{
    display:none;
    background:none; border:none; font-size:1.6rem; cursor:pointer;
    color: var(--nav-text);
  }
  @media (max-width: 760px){
    .toggle{ display:block; }
    .menu{
      position:fixed; top:62px; right:16px; left:16px;
      flex-direction:column; gap:10px; padding:12px;
      background:#101225f0; border:1px solid #ffffff22; border-radius:14px;
      transform-origin: top right;
      transform: scale(.98) translateY(-10px);
      opacity:0; pointer-events:none; transition: opacity 160ms ease, transform 160ms ease;
    }
    .menu.open{ opacity:1; pointer-events:auto; transform: scale(1) translateY(0); }
  }

  /* ===== Sections ===== */
  section{
    min-height: 100vh; padding: 110px clamp(16px, 5vw, 56px) 64px;
    display:grid; align-content:center; gap:22px;
  }
  h1{ font-size: clamp(2rem, 4.6vw, 3.5rem); }
  p.lead{ font-size: clamp(1rem, 1.6vw, 1.2rem); opacity:.9; max-width: 65ch; }
  .cta{
    display:inline-block; margin-top:8px; padding:12px 18px; font-weight:700;
    border-radius:14px; text-decoration:none; color:#0b0b12; background:#f4f4f4;
  }
  .cta:hover{ filter:brightness(.92); }

  .panel{
    border:1px solid #ffffff22; border-radius:20px; padding:22px;
    background: #0d1022aa;
  }
</style>
</head>
<body>

  <!-- Fixed Navigation -->
  <nav class="nav" id="nav">
    <a class="brand" href="#home">My<span>Site</span></a>
    <button class="toggle" aria-label="Toggle menu" id="toggle">☰</button>
    <ul class="menu" id="menu">
      <li><a href="#home">Home</a></li>
      <li><a href="#features">Features</a></li>
      <li><a href="#about">About</a></li>
      <li><a href="#contact">Contact</a></li>
    </ul>
  </nav>

  <!-- Content -->
  <section id="home">
    <h1>Build a Responsive Landing Page</h1>
    <p class="lead">This demo shows a fixed navigation bar that changes color when the page is scrolled and provides hover effects on each menu item.</p>
    <a class="cta" href="#features">Explore Features →</a>
  </section>

  <section id="features">
    <div class="panel">
      <h2>Features</h2>
      <ul>
        <li>Fixed top navigation—always visible.</li>
        <li>Hover feedback on menu items.</li>
        <li>Style shift once you start scrolling.</li>
        <li>Responsive mobile menu with a toggle.</li>
      </ul>
    </div>
  </section>

  <section id="about">
    <div class="panel">
      <h2>About</h2>
      <p>This page is rendered entirely from a single Python file using Flask. CSS and JavaScript are embedded for simplicity.</p>
    </div>
  </section>

  <section id="contact">
    <div class="panel">
      <h2>Contact</h2>
      <p>Say hello 👋 — this section exists so you can scroll and see the nav behavior.</p>
    </div>
  </section>

<script>
  // Change nav style on scroll
  const nav = document.getElementById('nav');
  const onScroll = () => {
    if (window.scrollY > 10) {
      nav.classList.add('scrolled');
    } else {
      nav.classList.remove('scrolled');
    }
  };
  document.addEventListener('scroll', onScroll, { passive: true });
  onScroll(); // initialize on load

  // Mobile menu toggle
  const toggle = document.getElementById('toggle');
  const menu = document.getElementById('menu');
  toggle.addEventListener('click', () => {
    menu.classList.toggle('open');
  });
  // Close menu on link click (mobile)
  menu.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
    menu.classList.remove('open');
  }));
</script>

</body>
</html>
"""

@app.route("/")
def index():
    return Response(HTML, mimetype="text/html")

if __name__ == "__main__":
    # Run the development server
    app.run(host="0.0.0.0", port=5000, debug=True)

from flask import Flask, Response

app = Flask(__name__)

CSS = """
  body{margin:0;padding:0;font-family:system-ui,Roboto,Arial,sans-serif;background:#0f0f17;color:#f2f2f7;display:flex;flex-direction:column;align-items:center;justify-content:center;height:100vh}
  h1{margin-bottom:30px}
  #time{font-size:64px;font-weight:600;margin:20px 0}
  .buttons{display:flex;gap:15px;margin-bottom:20px}
  button{padding:10px 20px;font-size:16px;border:none;border-radius:10px;cursor:pointer;transition:all .2s ease}
  button:hover{opacity:0.85}
  .start{background:#28a745;color:#fff}
  .pause{background:#ffc107;color:#000}
  .reset{background:#dc3545;color:#fff}
  .lap{background:#007bff;color:#fff}
  ul{list-style:none;padding:0;max-height:200px;overflow-y:auto;width:250px;text-align:left}
  li{background:rgba(255,255,255,.05);margin:5px 0;padding:8px 12px;border-radius:6px}
"""

JS = """
  <script>
    let timer=null, startTime=0, elapsed=0;
    function updateTime(){
      const now=Date.now();
      const diff=elapsed+ (now-startTime);
      const ms=Math.floor(diff%1000/10).toString().padStart(2,'0');
      const s=Math.floor(diff/1000)%60;
      const m=Math.floor(diff/60000);
      document.getElementById('time').textContent =
        m.toString().padStart(2,'0')+":"+s.toString().padStart(2,'0')+"."+ms;
    }
    function start(){
      if(timer) return;
      startTime=Date.now();
      timer=setInterval(updateTime,10);
    }
    function pause(){
      if(!timer) return;
      clearInterval(timer);timer=null;
      elapsed += Date.now()-startTime;
    }
    function reset(){
      clearInterval(timer);timer=null;
      startTime=0;elapsed=0;
      document.getElementById('time').textContent="00:00.00";
      document.getElementById('laps').innerHTML="";
    }
    function lap(){
      if(!timer && elapsed===0) return;
      const lapTime=document.getElementById('time').textContent;
      const li=document.createElement('li');
      li.textContent="Lap: "+lapTime;
      document.getElementById('laps').prepend(li);
    }
  </script>
"""

HTML = f"""
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Stopwatch App</title>
  <style>{CSS}</style>
</head>
<body>
  <h1>⏱ Stopwatch</h1>
  <div id="time">00:00.00</div>
  <div class="buttons">
    <button class="start" onclick="start()">Start</button>
    <button class="pause" onclick="pause()">Pause</button>
    <button class="lap" onclick="lap()">Lap</button>
    <button class="reset" onclick="reset()">Reset</button>
  </div>
  <ul id="laps"></ul>
  {JS}
</body>
</html>
"""

@app.route("/")
def stopwatch() -> Response:
    return Response(HTML, mimetype="text/html")

if __name__ == "__main__":
    app.run(debug=True)

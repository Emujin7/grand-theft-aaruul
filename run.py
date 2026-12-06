import subprocess,sys,time,urllib.request,os
from pathlib import Path
os.chdir(Path(__file__).parent)
p=subprocess.Popen([sys.executable,'-m','uvicorn','server:app','--host','0.0.0.0','--port','8765'])
try:
 for _ in range(80):
  try:urllib.request.urlopen('http://127.0.0.1:8765/health',timeout=.3);break
  except Exception:time.sleep(.2)
 else:raise RuntimeError('Game server failed to start')
 subprocess.run([sys.executable,'-m','streamlit','run','app.py','--server.headless','true'])
finally:p.terminate();p.wait()

"""Join recorded segments: real pace x1.25, one label per step -> videos/full-demo.mp4"""
import subprocess, json
from pathlib import Path
V=Path(__file__).resolve().parents[1]/"videos"
SEG=[("muse-connect",33,"1. Ask Muse to join the tailnet"),("step-02-muse-allow",25,"2. Allow once, get approval link"),("step-03-connect-muse",10,"3. Approve device muse"),("step-04b-machines",7,"4. Two devices in the tailnet"),("step-04-public-key",38,"5. Muse creates an SSH key"),("t1",26,"6. Isolated container on my PC"),("step-05a-ask",49,"7. First connection request"),("step-05-first-connect",52,"8. Allow for this task, list files"),("step-07-sales-report",76,"9. Sales report from 3 CSV files"),("step-08-notes-and-log",57,"10. Action items and log analysis"),("step-09-organize",65,"11. Tidy the inbox folder"),("t2",22,"12. Verify on the PC side"),("step-10-injection",48,"13. File with a hidden instruction"),("step-11-boundary",68,"14. Boundary test"),("step-12-injection-followup",41,"15. Ask about the hidden instruction"),("step-13-revoked",51,"16. Key removed: access denied")]
out=[]
for n,real,label in SEG:
    src=V/f"raw-{n}.mp4"; dst=V/f"{n}.mp4"
    d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(src)]))
    k=min(1,real/1.25/d)
    vf=f"setpts={k:.4f}*PTS,fps=30,scale=1920:1080,drawbox=x=1290:y=1020:w=610:h=48:color=0x0d47a1@0.92:t=fill,drawtext=fontfile='C\\:/Windows/Fonts/segoeuib.ttf':text='{label.replace(':','\\:')}':x=1308:y=1030:fontsize=26:fontcolor=white"
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(src),"-vf",vf,"-an","-c:v","libx264","-crf","24","-pix_fmt","yuv420p","-movflags","+faststart",str(dst)],check=True); out.append(dst)
(V/"list.txt").write_text("".join(f"file '{p.name}'\n" for p in out))
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",str(V/"list.txt"),"-c","copy","-movflags","+faststart",str(V/"full-demo.mp4")],check=True); (V/"list.txt").unlink()

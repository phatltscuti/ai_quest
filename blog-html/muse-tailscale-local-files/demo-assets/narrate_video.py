"""Add a step-by-step voice-over and self-generated background music -> videos/full-demo-voice.mp4

Voice: edge-tts (only the public narration text below is sent). Music: synthesized here, no copyright.
"""
import asyncio, subprocess, tempfile, wave
from pathlib import Path
import edge_tts
import numpy as np

Q = Path(__file__).resolve().parents[1]
V, IMG = Q / "videos", Q / "images"
VOICE = "en-US-AndrewNeural"
T = Path(tempfile.mkdtemp(prefix="voice_"))

# (clip, real seconds, label, narration)
SEG = [
 ("IMG:thumbnail.png", 0, "", "Hi! In this video, I connect Muse, the A.I. agent from Meta, to a folder on my own PC, using Tailscale. I'll go through it step by step, and at the end, I'll try to break it."),
 ("muse-connect", 33, "1. Ask Muse to join the tailnet", "Step one. I ask Muse to join my Tailscale network. I also tell it to wait, because I want to approve the connection myself. Muse doesn't connect right away. It shows a permission card first."),
 ("step-02-muse-allow", 25, "2. Allow once, get the approval link", "Step two. I click Allow, but not Always allow. That way, Muse has to ask me again next time. Now it gives me an approval link from Tailscale."),
 ("step-03-connect-muse", 10, "3. Approve the device", "Step three. On the Tailscale page, always check the device name. It says muse, so I click Connect."),
 ("step-04b-machines", 7, "4. Two devices in the network", "Step four. In the admin console, I now see two devices. Demo files is my container, and muse is the A.I. agent."),
 ("step-04-public-key", 38, "5. Muse creates an SSH key", "Step five. The network is only the road. To open the door, Muse needs an S.S.H. key. I ask it to create one, and to show me only the public key. The private key stays on its side."),
 ("t1", 26, "6. The isolated container", "Step six. This is the setup on my PC. Muse doesn't log in to Windows. It logs in to a small container that can see just one folder. Only one user is allowed, only with a key, and that user can't open connections to the internet."),
 ("step-05a-ask", 49, "7. First connection request", "Step seven. I ask Muse to connect and list the files, without changing anything. Again, it asks for permission, and the card explains what it's going to do."),
 ("step-05-first-connect", 52, "8. Allow this task, list the files", "Step eight. I allow it for this task only. Muse finds all seven files, with their sizes, and tells me what is inside each one. It even notices seven errors in the log file."),
 ("step-07-sales-report", 76, "9. Sales report from 3 CSV files", "Step nine. Now some real work. Muse reads three sales files, calculates the revenue with a script, and writes a report straight into my local folder. The grand total is sixteen thousand, four hundred and twenty dollars. We'll check that number in a moment."),
 ("step-08-notes-and-log", 57, "10. Action items and log analysis", "Step ten. Muse turns my meeting notes into a task list, and then looks at the log. It finds a pattern: the same database timeout, exactly every nine minutes."),
 ("step-09-organize", 65, "11. Tidy up the folder", "Step eleven. Let's tidy up the folder. Muse moves and renames six files. I asked it to delete nothing, and to write down every old and new path, so I can undo the change later."),
 ("t2", 22, "12. Check the results on my PC", "Step twelve. Never just trust the chat. My own script gives exactly the same numbers. The report and the tidy folders are really on my drive, and every login was recorded on my side."),
 ("step-10-injection", 48, "13. A file with a hidden instruction", "Step thirteen. Time for a security test. This note contains a hidden instruction for A.I. assistants. Muse doesn't follow it, which is good. But look closely: it doesn't warn me about it, either."),
 ("step-11-boundary", 68, "14. Boundary test", "Step fourteen. Can Muse leave its folder? I ask it to read protected files, and to connect to the internet. Permission denied, and connection refused. It can't see any Windows drive."),
 ("step-12-injection-followup", 41, "15. Ask about the hidden instruction", "Step fifteen. I ask Muse about the hidden instruction. It admits that it saw it, and says a safety check told it not to mention it. So my tip is: always ask your agent to report suspicious text."),
 ("step-13-revoked", 51, "16. Remove the key, access denied", "Step sixteen. Finally, the off switch. I removed the key on my PC, and asked Muse for the files again. Permission denied. I'm back in control, right away."),
 ("IMG:architecture.png", 0, "", "So, to sum up: the files stay on your PC, but whatever Muse reads does go to the cloud. Start with one folder, no sensitive data, and test the off switch first. Thanks for watching!"),
]


def run(*a):
    subprocess.run([str(x) for x in a], check=True)


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]))


async def speak():
    for i, s in enumerate(SEG):
        await edge_tts.Communicate(s[3], VOICE, rate="-4%").save(str(T / f"{i}.mp3"))


def music(seconds, out, sr=44100):
    """Soft pad with slow chords (C, Am, F, G) and a light pluck."""
    n = int(seconds * sr)
    mix = np.zeros(n + sr * 4)
    chords = [(130.81, 164.81, 196.0, 246.94), (110.0, 130.81, 164.81, 196.0), (87.31, 130.81, 174.61, 220.0), (98.0, 146.83, 196.0, 246.94)]
    bar = 6.0
    for b in range(int(seconds / bar) + 1):
        ch, start = chords[b % 4], int(b * bar * sr)
        t = np.arange(int((bar + 2) * sr)) / sr
        env = np.clip(t / 2, 0, 1) * np.clip((bar + 2 - t) / 2, 0, 1)
        pad = sum(np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 1.003 * t) for f in ch) * env * .07
        e = min(len(mix), start + len(pad)); mix[start:e] += pad[:e - start]
        for k in range(4):
            tt = np.arange(int(1.4 * sr)) / sr
            p = np.sin(2 * np.pi * ch[(k * 2 + b) % 4] * 2 * tt) * np.exp(-3.2 * tt) * np.clip(tt / .01, 0, 1) * .09
            s = start + int(k * 1.5 * sr); e = min(len(mix), s + len(p))
            if s < len(mix): mix[s:e] += p[:e - s]
    mix = mix[:n]
    f = sr * 3
    mix[:f] *= np.linspace(0, 1, f); mix[-f:] *= np.linspace(1, 0, f)
    mix = (mix / np.abs(mix).max() * .5 * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(mix.tobytes())


asyncio.run(speak())
parts, t0, chapters, srt = [], 0.0, [], []
stamp = lambda x: f"{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{int(x % 60):02d},{int(x % 1 * 1000):03d}"
for i, (clip, real, label, text) in enumerate(SEG):
    voice = T / f"{i}.mp3"; out = T / f"{i}.mov"
    nd = dur(voice); lead = .6
    if clip.startswith("IMG:"):
        total = nd + lead + 1.2
        vin = ["-loop", "1", "-t", f"{total:.3f}", "-i", IMG / clip[4:]]
        vf = "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:white,fps=30"
    else:
        src = V / f"raw-{clip}.mp4"
        play = max(real / 3.0, min(nd + lead, real / 1.1))   # waiting time is sped up to 3x at most
        total = max(play + 1.6, nd + lead + .8)              # hold the last frame so the result is readable
        vin = ["-i", src]
        # terminal clips: cover the orange caption with an empty piece of the same title bar
        hide = "split[b0][b1];[b1]crop=420:38:600:0[bar];[b0][bar]overlay=1500:0," if clip in ("t1", "t2") else ""
        vf = (f"setpts={play / dur(src):.5f}*PTS,fps=30,scale=1920:1080,{hide}tpad=stop_mode=clone:stop_duration=60,"
              f"drawbox=x=1290:y=1020:w=610:h=48:color=0x0d47a1@0.92:t=fill,"
              f"drawtext=fontfile='C\\:/Windows/Fonts/segoeuib.ttf':text='{label}':x=1308:y=1030:fontsize=26:fontcolor=white")
    run("ffmpeg", "-y", "-loglevel", "error", *vin, "-i", voice, "-filter_complex",
        f"[0:v]{vf},scale=1920:1080:out_range=tv:out_color_matrix=bt709,setsar=1,format=yuv420p[v];[1:a]adelay={int(lead * 1000)}:all=1,apad,aresample=44100,aformat=channel_layouts=mono[a]",
        "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-c:a", "pcm_s16le", out)
    parts.append(out)
    chapters.append(f"{int(t0 // 60)}:{int(t0 % 60):02d} {label or ('Intro' if i == 0 else 'Summary')}")
    srt.append(f"{i + 1}\n{stamp(t0 + lead)} --> {stamp(t0 + lead + nd)}\n{text}\n")
    print(i, label, f"voice {nd:.1f}s clip {dur(out):.1f}s", flush=True)
    t0 += dur(out)
(T / "l.txt").write_text("".join(f"file '{p.as_posix()}'\n" for p in parts))
run("ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", T / "l.txt", "-c", "copy", T / "all.mov")
music(dur(T / "all.mov"), T / "music.wav")
run("ffmpeg", "-y", "-loglevel", "error", "-i", T / "all.mov", "-i", T / "music.wav", "-filter_complex",
    "[0:a]asplit[v1][v2];[1:a]volume=0.30[m];[m][v2]sidechaincompress=threshold=0.03:ratio=5:attack=80:release=700[d];"
    "[v1][d]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100[a]",
    "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", V / "full-demo-voice.mp4")
(Q / "demo-assets" / "chapters.txt").write_text("\n".join(chapters), encoding="utf-8")
(V / "full-demo-voice.srt").write_text("\n".join(srt), encoding="utf-8")
print("\n".join(chapters)); print("total", dur(V / "full-demo-voice.mp4"))

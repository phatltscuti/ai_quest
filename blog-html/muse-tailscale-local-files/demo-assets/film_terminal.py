"""Run the real host-side commands, record the output, film the replay."""
import sys
from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parents[2]/"tools"))
from termcast import run_steps
from film import film_cast
P=r"PS D:\ai_quest\muse-demo>"
def s(c,show,run=None): return {"comment":c,"show":show,"run":run or show,"cwd":str(H),"prompt":P}
SEG={
"t1":[s("The only host folder the container can see","type docker-compose.yml"),
      s("SSH server: key only, one user, no forwarding","type docker\\sshd_config"),
      s("Start the isolated container","docker compose up -d"),
      s("Tailnet members (IP and account masked)","docker compose exec files tailscale status",
        'docker compose exec -T files sh -c "tailscale status | awk \'{print \\"100.x.y.z\\", $2, $4}\'"'),
      s("Firewall rule: the SSH user gets no outbound network","docker compose exec files iptables -S OUTPUT","docker compose exec -T files iptables -S OUTPUT")],
"t2":[s("Check Muse's numbers with my own script","python ground_truth.py"),
      s("The report Muse wrote, seen from Windows","type workspace\\reports\\sales-summary.md"),
      s("The folder on drive D after tidying","tree /F /A workspace"),
      s("Every SSH session is logged on my side","docker compose logs files | findstr Accepted",'docker compose logs files | findstr /C:"Accepted publickey"')],
}
for k in sys.argv[1:]:
    run_steps(SEG[k],H/"casts"/f"{k}.json"); film_cast(H/"casts"/f"{k}.json",H.parent/"videos"/f"raw-{k}.mp4",16,1200)

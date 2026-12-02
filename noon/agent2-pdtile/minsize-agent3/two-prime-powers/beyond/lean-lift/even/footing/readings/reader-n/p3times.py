import glob, os, re, time
F='/home/agent3/lean/lift-check/even/footing/'
fs=sorted(glob.glob(F+'*time*.txt')+glob.glob(F+'second-look-*.txt'))
T={}
for f in fs:
    s=open(f).read().strip(); T[os.path.basename(f)]=s
    print(os.path.basename(f),repr(s),'mtime',time.strftime('%H:%M:%S',time.gmtime(os.path.getmtime(f))))
def mins(a,b):
    ha,ma=map(int,T[a].split(':')); hb,mb=map(int,T[b].split(':')); return (hb*60+mb)-(ha*60+ma)
print('trace: launch->return',mins('launch-time-trace.txt','return-time-trace.txt'))
print('referee: launch->return',mins('launch-time-referee-trace.txt','return-time-referee-trace.txt'))
print('author after referee: sent->return',mins('sent-time-trace-after-referee.txt','return-time-trace-after-referee.txt'))
print('referee second look: launch->return',mins('second-look-launch-referee-trace.txt','second-look-return-referee-trace.txt'))
print('author last: sent->return',mins('sent-time-trace-last.txt','return-time-trace-final.txt'))
for f in ['trace/result.as-returned.md','trace/result.as-at-second-look.md','trace/result.final.md','trace/result.md']:
    t=open(F+f,encoding='utf-8').read(); print(f,'words',len(t.split()),'mtime',time.strftime('%H:%M:%S',time.gmtime(os.path.getmtime(F+f))))
for f in ['save-trace.out','save-referee-trace.out','save-trace-2.out','save-referee-trace-2.out','save-trace-3.out','trace/result.final.sha256','trace/result.after-referee.sha256']:
    print(f,':',open(F+f).read().strip())
for f in ['report-trace.md','report-trace-after-referee.md','report-trace-last.md','report-referee-trace.md','report-referee-trace-2.md']:
    t=open(F+f,encoding='utf-8').read(); print(f,'words',len(t.split()),'mtime',time.strftime('%H:%M:%S',time.gmtime(os.path.getmtime(F+f))))

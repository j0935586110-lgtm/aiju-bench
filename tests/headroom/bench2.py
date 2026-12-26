import json
from headroom import compress
recs=[{"id":i,"user":f"user_{i%80}","status":"error" if i%37==0 else "ok",
       "latency_ms":120+(i*7)%300,"region":"ap-northeast-1","service":"checkout-api",
       "message":"request completed successfully with all checks passing"} for i in range(500)]
recs[377]["latency_ms"]=99999
r=compress([{"role":"user","content":"q"},{"role":"tool","content":json.dumps(recs)}],model="gpt-4o")
out=r.messages[1]["content"]
print("JSON rows_in_out", out.count("\n"), "error_rows", out.count(",error,"), "true_errors", sum(1 for x in recs if x["status"]=="error"))
lines=[]
for i in range(3000):
    if i in (100,500,999,1500,2000,2500,2999):
        lines.append(f"2026-12-26T10:{i%60:02d}:00 ERROR code=E{i} payment gateway timeout trace=abc{i}")
    else:
        lines.append(f"2026-12-26T10:{i%60:02d}:00 INFO worker-{i%8} processed job {i} in {50+i%90}ms status=ok")
r2=compress([{"role":"user","content":"q"},{"role":"tool","content":"\n".join(lines)}],model="gpt-4o")
out2=r2.messages[1]["content"]
print("LOG lines_in_out", out2.count("\n")+1, "error_lines", out2.count("ERROR"), "true_errors 7")
print("LOG tail:", out2[-500:])
print("version check")
import importlib.metadata as m; print("headroom-ai", m.version("headroom-ai"))

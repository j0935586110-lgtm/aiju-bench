import json, time, statistics, glob
from headroom import compress
import tiktoken
enc = tiktoken.get_encoding("cl100k_base")
tok = lambda s: len(enc.encode(s))

def run(name, content, checks):
    msgs=[{"role":"user","content":"Answer questions about this tool output."},
          {"role":"tool","content":content}]
    times=[]; r=None
    for _ in range(3):
        t=time.time(); r=compress(msgs, model="gpt-4o"); times.append(time.time()-t)
    out=r.messages[1]["content"] if len(r.messages)>1 else ""
    if not isinstance(out,str): out=json.dumps(out)
    print(json.dumps({
      "case":name,"chars_before":len(content),"chars_after":len(out),
      "tiktoken_before":tok(content),"tiktoken_after":tok(out),
      "saved_pct":round(100*(1-tok(out)/max(tok(content),1)),1),
      "headroom_before":r.tokens_before,"headroom_after":r.tokens_after,
      "transforms":r.transforms_applied,"lossless":r.lossless,
      "median_sec":round(statistics.median(times),3),
      "checks":{k:(v in out) for k,v in checks.items()},
      "out_head":out[:400]}, ensure_ascii=False))

# A: JSON tool output, 500 records, 13 errors, outlier
recs=[{"id":i,"user":f"user_{i%80}","status":"error" if i%37==0 else "ok",
       "latency_ms":120+(i*7)%300,"region":"ap-northeast-1","service":"checkout-api",
       "message":"request completed successfully with all checks passing"} for i in range(500)]
recs[377]["latency_ms"]=99999; recs[377]["message"]="CRITICAL_OUTLIER_XYZ database timeout"
run("json_500_records", json.dumps(recs),
    {"outlier_value":"99999","outlier_marker":"CRITICAL_OUTLIER_XYZ","first_id":'"id": 0',"last_id":"499"})

# B: log 3000 lines, 7 errors
lines=[]
for i in range(3000):
    if i in (100,500,999,1500,2000,2500,2999):
        lines.append(f"2026-12-26T10:{i%60:02d}:00 ERROR code=E{i} payment gateway timeout trace=abc{i}")
    else:
        lines.append(f"2026-12-26T10:{i%60:02d}:00 INFO worker-{i%8} processed job {i} in {50+i%90}ms status=ok")
run("log_3000_lines","\n".join(lines),
    {"err_first":"E100","err_mid":"E1500","err_last":"E2999","error_word":"ERROR"})

# C: real code from stdlib on this machine
code=""
for f in sorted(glob.glob("/usr/lib/python3.12/json/*.py"))+sorted(glob.glob("/usr/lib/python3.12/http/*.py")):
    code+=open(f,errors="ignore").read()+"\n"
run("real_python_code",code[:120000],{"def_marker":"def ","class_marker":"class "})

# D: prose (repeat varied paragraphs - realistic RAG chunks)
paras=[f"Section {i}: The quarterly report discusses revenue growth, customer retention, "
       f"operating costs and market expansion in region {i%12}. Management noted that "
       f"churn decreased while average order value increased during period {i}." for i in range(300)]
run("prose_rag_300_chunks","\n\n".join(paras),{"section_0":"Section 0","section_299":"Section 299"})

# E: small payload (typical short tool output)
run("small_json_20",json.dumps(recs[:20]),{"first_id":'"id": 0'})

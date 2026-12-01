p="index.html"
s=open(p,encoding="utf-8").read()
s=s.replace("body{margin:0;background:var(--bg);color:var(--text);font-family:Inter,system-ui,-apple-system,Segoe UI,sans-serif;line-height:1.6}",
            "body{margin:0;background:radial-gradient(1200px 600px at 80% -10%,#133a22 0%,#070b09 60%);color:var(--text);font-family:Inter,system-ui,-apple-system,Segoe UI,sans-serif;line-height:1.6}")
s=s.replace(".hero{padding:80px 0 60px;border-bottom:1px solid var(--border)}",
            ".hero{padding:96px 0 72px;border-bottom:1px solid var(--border);background:linear-gradient(180deg,rgba(20,60,34,.35),transparent)}")
s=s.replace(".btn-primary{background:var(--accent2);color:#04110a;border-color:var(--accent2)}",
            ".btn-primary{background:linear-gradient(135deg,#2fbf6a,#168a46);color:#04110a;border-color:#2fbf6a;box-shadow:0 8px 24px rgba(31,163,90,.35)}")
s=s.replace(".screenshot{border:1px solid var(--border);border-radius:10px;overflow:hidden;background:var(--panel)}",
            ".screenshot{border:1px solid var(--border);border-radius:12px;overflow:hidden;background:var(--panel);box-shadow:0 24px 60px rgba(0,0,0,.45)}")
open(p,"w",encoding="utf-8").write(s)
print("done")

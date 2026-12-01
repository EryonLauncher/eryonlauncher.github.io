p="index.html"
s=open(p,encoding="utf-8").read()

# Add a showcase section after hero (before caracteristicas)
anchor='    <section id="caracteristicas">'
showcase='''    <section id="showcase" style="padding:40px 0 0">
      <div class="wrap">
        <div class="screenshot reveal" style="border-radius:14px">
          <img src="images/login-screen.png" alt="Pantalla de inicio de sesión de Eryon Launcher" style="width:100%;display:block">
        </div>
        <p style="color:var(--muted);margin-top:12px;font-size:13px">Pantalla de inicio de sesión real del launcher.</p>
      </div>
    </section>

'''
s=s.replace(anchor, showcase+anchor, 1)

# Improve hero title spacing
s=s.replace("h1{font-size:clamp(38px,5.5vw,62px);line-height:1.02;margin:0 0 18px;letter-spacing:-.035em}",
            "h1{font-size:clamp(40px,6vw,68px);line-height:1.0;margin:0 0 20px;letter-spacing:-.04em;font-weight:800}")

open(p,"w",encoding="utf-8").write(s)
print("done")

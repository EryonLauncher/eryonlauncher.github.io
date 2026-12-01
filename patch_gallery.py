p="index.html"
s=open(p,encoding="utf-8").read()
anchor='    <section id="descargar" class="wrap cta">'
gallery='''    <section id="capturas" class="wrap section">
      <div class="section-heading">
        <div class="section-tag">Capturas reales</div>
        <h2>Asi se ve Eryon.</h2>
        <p>Interfaz real del launcher, sin maquetas.</p>
      </div>
      <div class="features">
        <article class="feature"><img src="images/home-dashboard.png" alt="Panel principal" style="width:100%;border-radius:8px"><p>Panel principal</p></article>
        <article class="feature"><img src="images/login-screen.png" alt="Inicio de sesion" style="width:100%;border-radius:8px"><p>Inicio de sesion</p></article>
        <article class="feature"><img src="images/account-manager.png" alt="Gestion de cuentas" style="width:100%;border-radius:8px"><p>Gestion de cuentas</p></article>
        <article class="feature"><img src="images/version-selector.png" alt="Selector de versiones" style="width:100%;border-radius:8px"><p>Selector de versiones</p></article>
        <article class="feature"><img src="images/game-config.png" alt="Configuracion" style="width:100%;border-radius:8px"><p>Configuracion</p></article>
        <article class="feature"><img src="images/java-settings.png" alt="Java" style="width:100%;border-radius:8px"><p>Java</p></article>
      </div>
    </section>

'''
assert anchor in s
s=s.replace(anchor, gallery+anchor, 1)
open(p,"w",encoding="utf-8").write(s)
print("done")

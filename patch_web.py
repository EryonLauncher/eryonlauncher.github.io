p="index.html"
s=open(p,encoding="utf-8").read()

old_features = "PLACEHOLDER"
# We'll just do simple replacements for version handling and add sections via string replace of anchor.
anchor = '    <section id="descargar" class="wrap cta">'
addition = '''    <section id="compatibilidad" class="wrap section">
      <div class="section-heading">
        <div class="section-tag">Compatibilidad</div>
        <h2>Requisitos para jugar.</h2>
        <p>Windows compatible, conexion a Internet, cuenta Microsoft con acceso a Minecraft Java Edition y espacio libre en disco.</p>
      </div>
    </section>

    <section id="faq" class="wrap section">
      <div class="section-heading">
        <div class="section-tag">Preguntas frecuentes</div>
        <h2>Resolvemos tus dudas.</h2>
      </div>
      <div class="features">
        <article class="feature">
          <h3>El launcher no inicia Minecraft?</h3>
          <p>Comprueba tu conexion, tu cuenta y la compatibilidad de la version con Java.</p>
        </article>
        <article class="feature">
          <h3>No se conecta Discord?</h3>
          <p>Abre Discord de escritorio, reinicia Eryon y revisa la configuracion de actividad.</p>
        </article>
        <article class="feature">
          <h3>Minecraft se cierra?</h3>
          <p>Revisa los registros, la memoria disponible y la compatibilidad de mods.</p>
        </article>
      </div>
    </section>

'''
s = s.replace(anchor, addition + anchor, 1)

s = s.replace(
'      const status = document.getElementById("statusMessage");\n      const label = document.getElementById("downloadLabel");',
'      const status = document.getElementById("statusMessage");\n      const label = document.getElementById("downloadLabel");\n      const FALLBACK_VERSION = "1.0.5";'
)

s = s.replace(
'        versionLabel.textContent = "Última versión en GitHub";',
'        versionLabel.textContent = `Ultima version: ${FALLBACK_VERSION}`;\n        cardVersion.textContent = FALLBACK_VERSION;'
)

open(p,"w",encoding="utf-8").write(s)
print("done")

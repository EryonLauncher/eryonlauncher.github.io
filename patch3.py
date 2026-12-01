p="index.html"
s=open(p,encoding="utf-8").read()

# Add nav link for novedades
s=s.replace('<a href="#compatibilidad">Compatibilidad</a>','<a href="#compatibilidad">Compatibilidad</a>\n        <a href="#novedades">Novedades</a>')

# Add novedades section before FAQ
anchor='    <section id="faq">'
sec='''    <section id="novedades">
      <div class="wrap">
        <h2>Novedades</h2>
        <p class="section-lead">Cambios de la última versión publicada.</p>
        <div id="releaseNotes" class="info-box">Cargando notas de la versión…</div>
      </div>
    </section>

'''
s=s.replace(anchor, sec+anchor, 1)

# Add JS to populate release notes after load() maybe; insert in script before io
old='''      document.querySelectorAll(".reveal").forEach(el=>io.observe(el));'''
new='''      (async()=>{
        const el=document.getElementById("releaseNotes");
        try{
          const r=await fetch(api,{headers:{Accept:"application/vnd.github+json"},cache:"no-store"});
          if(!r.ok) throw new Error(r.status);
          const rel=await r.json();
          el.textContent = (rel.body||"Sin notas disponibles.").slice(0,1200);
        }catch(e){ el.textContent="No se pudieron cargar las notas."; }
      })();
      document.querySelectorAll(".reveal").forEach(el=>io.observe(el));'''
assert old in s
s=s.replace(old,new)

open(p,"w",encoding="utf-8").write(s)
print("done")

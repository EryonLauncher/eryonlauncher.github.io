p="index.html"
s=open(p,encoding="utf-8").read()

# Add lightbox modal markup before </body> handled in script; add JS at end of script before closing
# Insert modal HTML after main? Add before footer not needed; create via JS.
# Add gallery click handler in script: append before final })();
old_script_end = "      document.querySelectorAll(\".reveal\").forEach(el=>io.observe(el));\n    })();"
new_script_end = """      document.querySelectorAll(".gallery img").forEach(img=>{
        img.style.cursor="zoom-in";
        img.addEventListener("click",()=>{
          const m=document.createElement("div");
          m.style.cssText="position:fixed;inset:0;background:rgba(0,0,0,.85);display:grid;place-items:center;z-index:999;padding:20px";
          const i=document.createElement("img");
          i.src=img.src; i.alt=img.alt; i.style.cssText="max-width:95vw;max-height:95vh;border-radius:10px";
          m.appendChild(i); document.body.appendChild(m);
          m.addEventListener("click",()=>m.remove());
        });
      });
      document.querySelectorAll(".reveal").forEach(el=>io.observe(el));
    })();"""
assert old_script_end in s
s=s.replace(old_script_end,new_script_end)

# Add compatibility section before FAQ anchor
anchor='    <section id="faq">'
compat='''    <section id="compatibilidad">
      <div class="wrap">
        <h2>Compatibilidad</h2>
        <p class="section-lead">Windows 10/11 de 64 bits. Conexión a Internet para iniciar sesión y descargar archivos. Cuenta Microsoft con acceso a Minecraft Java Edition.</p>
      </div>
    </section>

'''
s=s.replace(anchor, compat+anchor, 1)

# Nav link for compat
s=s.replace('<a href="#descargas">Descargas</a>','<a href="#descargas">Descargas</a>\n        <a href="#compatibilidad">Compatibilidad</a>')

open(p,"w",encoding="utf-8").write(s)
print("done")

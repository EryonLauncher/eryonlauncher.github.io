p="index.html"
s=open(p,encoding="utf-8").read()

repls = [
 ('<div class="feature"><h3>Inicio de sesión Microsoft</h3>',
  '<div class="feature"><img src="images/login-screen.png" alt="Inicio de sesión" style="width:100%;border-radius:8px;margin-bottom:10px"><h3>Inicio de sesión Microsoft</h3>'),
 ('<div class="feature"><h3>Modo no premium</h3>',
  '<div class="feature"><img src="images/login-screen.png" alt="Modo no premium" style="width:100%;border-radius:8px;margin-bottom:10px"><h3>Modo no premium</h3>'),
 ('<div class="feature"><h3>Gestión de cuentas</h3>',
  '<div class="feature"><img src="images/account-manager.png" alt="Gestión de cuentas" style="width:100%;border-radius:8px;margin-bottom:10px"><h3>Gestión de cuentas</h3>'),
 ('<div class="feature"><h3>Selección de versiones</h3>',
  '<div class="feature"><img src="images/version-selector.png" alt="Selección de versiones" style="width:100%;border-radius:8px;margin-bottom:10px"><h3>Selección de versiones</h3>'),
 ('<div class="feature"><h3>Gestión de Java</h3>',
  '<div class="feature"><img src="images/java-settings.png" alt="Gestión de Java" style="width:100%;border-radius:8px;margin-bottom:10px"><h3>Gestión de Java</h3>'),
 ('<div class="feature"><h3>Configuración personalizada</h3>',
  '<div class="feature"><img src="images/game-config.png" alt="Configuración" style="width:100%;border-radius:8px;margin-bottom:10px"><h3>Configuración personalizada</h3>'),
 ('<div class="feature"><h3>Discord Rich Presence</h3>',
  '<div class="feature"><img src="images/discord-rp.png" alt="Discord" style="width:100%;border-radius:8px;margin-bottom:10px"><h3>Discord Rich Presence</h3>'),
 ('<div class="feature"><h3>Registros y diagnósticos</h3>',
  '<div class="feature"><img src="images/logs-diagnostics.png" alt="Registros" style="width:100%;border-radius:8px;margin-bottom:10px"><h3>Registros y diagnósticos</h3>'),
]
for a,b in repls:
    s=s.replace(a,b)
open(p,"w",encoding="utf-8").write(s)
print("done")

# -*- coding: utf-8 -*-
"""SEVERA FLOR · two-skin site generator (A: Severa dark punk · B: Editorial white)"""
import json, os, urllib.parse

WA_NUM = "573202005973"
def wa(msg): return f"https://wa.me/{WA_NUM}?text={urllib.parse.quote(msg)}"
WA_MAIN = wa("Hola Severa Flor, quiero pedir un arreglo")

def U(pid, w=1200): return f"https://images.unsplash.com/{pid}?auto=format&fit=crop&w={w}&q=80"

IMG = {
 "hero":      U("photo-1490750967868-88aa4486c946", 1800),
 "rosas":     U("photo-1526047932273-341f2a7631f9"),
 "caja":      U("photo-1469259943454-aa100abba749"),
 "girasol":   U("photo-1470509037663-253afd7f0f51"),
 "autor":     U("photo-1519378058457-4c29a0a2efac"),
 "tulipan":   U("photo-1508610048659-a06b669e3321"),
 "rosa_jardin":U("photo-1490750967868-88aa4486c946"),
 "blanco":    U("photo-1468327768560-75b778cbb551"),
 "mini":      U("photo-1561181286-d3fee7d55364"),
}

PRODUCTS = [
 ("Ramo Severo",        "24 rosas que no piden permiso. El clásico, pero con carácter.",            "189.000", "rosas"),
 ("Caja Impacto",       "Caja floral de autor: volumen, contraste y cero timidez.",                  "165.000", "caja"),
 ("Girasoles con Actitud","Sol en estado puro. Para alegrar sin preguntar.",                         "135.000", "girasol"),
 ("Bouquet de Autor",   "Diseño único, armado a mano. No existe otro igual.",                        "210.000", "autor"),
 ("Tulipanes Statement","Menos es más, cuando el más es este.",                                      "175.000", "tulipan"),
 ("Jardín en Rosa",     "Tonos fucsia y rosa en un solo golpe de vista.",                            "145.000", "rosa_jardin"),
 ("Blanco Puro",        "Elegancia silenciosa. Para acompañar, agradecer o despedir.",               "155.000", "blanco"),
 ("Mini Severa",        "Un detalle pequeño con la actitud completa.",                               "85.000",  "mini"),
]

OCASIONES = [
 ("Amor y aniversario", "Las flores hablan. Que las tuyas digan algo.", False),
 ("Cumpleaños",         "Que el detalle suene tan fuerte como la celebración.", False),
 ("Graduaciones y logros","Los triunfos se celebran con flores a la altura.", False),
 ("Nacimientos",        "Bienvenidas que se recuerdan toda la vida.", False),
 ("Eventos empresariales","Decoración floral y arreglos corporativos con identidad.", False),
 ("Condolencias",       "Acompañar también es un arte. Lo hacemos con respeto y puntualidad.", True),
]

PORQUE = [
 ("Diseño de autor",    "Nada de producción en masa: cada arreglo se compone a mano, con intención y equilibrio."),
 ("Flores frescas, seleccionadas", "Elegimos flor por flor antes de usarla. No entregamos nada que no regalaríamos."),
 ("Rapidez real",       "Pedidos por WhatsApp, respuesta ágil y entrega el mismo día en Bogotá."),
 ("Lo que ves es lo que llega", "Fotografías reales y verificación final antes del envío. Cero sorpresas."),
]

OPINIONES = [
 ("El ramo llegó igualito a la foto, y la persona que lo recibió no dejó de hablar de él en una semana.", "Laura M."),
 ("Pedí a las 10 de la mañana y a las 3 ya estaba entregado. El diseño no parecía de floristería tradicional, mucho mejor.", "Andrés P."),
 ("Necesitaba unas flores de condolencias urgentes y lo manejaron con una delicadeza total. Muy agradecida.", "Camila R."),
]

PROCESO = [
 ("Elige o inspírate",  "Mira el catálogo o cuéntanos la ocasión: te proponemos el diseño."),
 ("Escríbenos por WhatsApp", "Personaliza flores, tamaño, empaque y dedicatoria en minutos."),
 ("Paga fácil y seguro", "Transferencia, Nequi o el medio que prefieras. Te confirmamos al instante."),
 ("Recibe el mismo día", "Entregamos en Bogotá con foto de confirmación al momento de la entrega."),
]

FAQS = [
 ("¿Hacen entregas el mismo día en Bogotá?",
  "Sí. Los pedidos confirmados en la mañana se entregan el mismo día en Bogotá. Para horas exactas o zonas alejadas, escríbenos por WhatsApp y coordinamos."),
 ("¿Cómo hago mi pedido?",
  "Todo por WhatsApp: eliges el arreglo (o nos cuentas la ocasión), lo personalizamos contigo, pagas por transferencia o Nequi y coordinamos la entrega."),
 ("¿Puedo personalizar mi arreglo?",
  "Siempre. Flores, colores, tamaño, empaque y dedicatoria: cada diseño se puede ajustar a lo que quieres decir."),
 ("¿Me envían foto del arreglo antes de entregarlo?",
  "Sí. Verificamos cada arreglo antes del envío y te compartimos foto, para que sepas exactamente qué va a llegar."),
 ("¿Manejan arreglos de condolencias con urgencia?",
  "Sí. Sabemos que estos momentos no dan espera: escríbenos y priorizamos la entrega con el cuidado que la ocasión merece."),
]

LOCALIDADES = "Chapinero · Usaquén · Suba · Engativá · Teusaquillo · Salitre · Fontibón · Kennedy · Centro · Cedritos · y toda Bogotá"

SOCIALS = {
 "Instagram": "https://www.instagram.com/floreria_severa_flor/",
 "TikTok":    "https://www.tiktok.com/@floreria.severa.flor",
 "Facebook":  "https://www.facebook.com/profile.php?id=100083943632130",
 "Rappi":     "https://www.rappi.com.co/tiendas/900489693-floreriaseveraflor-mt-enc",
}

FAQ_SCHEMA = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
  {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQS]}

BIZ_SCHEMA = {
 "@context":"https://schema.org","@type":"Florist",
 "name":"Severa Flor Floristería",
 "description":"Floristería en Bogotá de diseño floral contemporáneo: ramos de rosas, bouquets de autor, cajas florales y arreglos para toda ocasión, con entrega a domicilio el mismo día.",
 "slogan":"Flores con actitud. Diseños que impactan.",
 "telephone":"+57-320-200-5973",
 "address":{"@type":"PostalAddress","addressLocality":"Bogotá","addressCountry":"CO"},
 "areaServed":{"@type":"City","name":"Bogotá"},
 "priceRange":"$$",
 "sameAs":list(SOCIALS.values()),
}

# ─────────────────────────────────────────────────────────────────
def body(theme):
    """theme: 'A' (Severa dark punk) or 'B' (Editorial white)"""
    A = theme == "A"

    prods = ""
    for name, desc, price, img in PRODUCTS:
        prods += f'''
      <article class="prod">
        <div class="ph"><img src="{IMG[img]}" alt="{name}: arreglo floral de Severa Flor, floristería en Bogotá" loading="lazy"></div>
        <div class="pi">
          <h3>{name}</h3>
          <p>{desc}</p>
          <div class="row">
            <span class="price">Desde $<b>{price}</b></span>
            <a class="mini-cta" href="{wa(f'Hola Severa Flor, quiero el {name}')}" target="_blank" rel="noopener">Lo quiero</a>
          </div>
        </div>
      </article>'''

    ocas = ""
    for t, d, sober in OCASIONES:
        cls = "oca sober" if sober else "oca"
        ocas += f'''
      <a class="{cls}" href="{wa(f'Hola Severa Flor, busco flores para {t.lower()}')}" target="_blank" rel="noopener">
        <h3>{t}</h3><p>{d}</p><span class="go">Cotizar por WhatsApp</span>
      </a>'''

    porque = "".join(f'<div class="why"><div class="wn">0{i+1}</div><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate(PORQUE))
    ops = "".join(f'<figure class="op"><blockquote>{q}</blockquote><figcaption>{n}</figcaption></figure>' for q,n in OPINIONES)
    proc = "".join(f'<div class="st"><div class="sn">{i+1}</div><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate(PROCESO))
    faqs = "".join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQS)
    socials = " ".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n,u in SOCIALS.items())

    lema_strip = ('<div class="marquee" aria-hidden="true"><div class="mq">'
                  + "FLORES CON ACTITUD &nbsp;·&nbsp; DISEÑOS QUE IMPACTAN &nbsp;·&nbsp; " * 4
                  + "</div></div>") if A else \
                 '<div class="lema-static">FLORES CON ACTITUD &nbsp;·&nbsp; DISEÑOS QUE IMPACTAN</div>'

    return f'''
<nav>
  <div class="wrap nrow">
    <a class="logo" href="#top"><span class="l1">SEVERA <i>FLOR</i></span><span class="l2">FLORISTERÍA · BOGOTÁ</span></a>
    <div class="nlinks">
      <a href="#catalogo">Catálogo</a><a href="#ocasiones">Ocasiones</a><a href="#porque">Nosotros</a><a href="#proceso">Proceso</a><a href="#faq">Preguntas</a>
      <a class="ncta" href="{WA_MAIN}" target="_blank" rel="noopener">Pedir ahora</a>
    </div>
  </div>
</nav>

<header class="hero" id="top">
  <div class="hero-img" style="background-image:url('{IMG["hero"]}')"></div>
  <div class="wrap hin">
    <p class="pre">Floristería en Bogotá · Entrega el mismo día</p>
    <h1>NO ENVÍES<br>CUALQUIER <i>RAMO.</i></h1>
    <p class="sub">Haz que lo recuerde. Diseño floral de autor con flores frescas, entregado hoy en Bogotá.</p>
    <div class="ctas">
      <a class="btn b1" href="{WA_MAIN}" target="_blank" rel="noopener">Pedir por WhatsApp</a>
      <a class="btn b2" href="#catalogo">Ver catálogo</a>
    </div>
  </div>
</header>

{lema_strip}

<section id="catalogo">
  <div class="wrap">
    <div class="shead"><p class="eye">Catálogo</p><h2>Los que <i>impactan</i></h2>
    <p class="sd">Diseños de autor con flores frescas seleccionadas. Cada uno se personaliza contigo por WhatsApp.</p></div>
    <div class="pgrid">{prods}</div>
    <p class="under">¿Quieres algo que no está aquí? <a href="{wa('Hola Severa Flor, quiero un diseño personalizado')}" target="_blank" rel="noopener">Diseñamos tu arreglo desde cero</a>.</p>
  </div>
</section>

<section id="porque" class="altsec">
  <div class="wrap">
    <div class="shead"><p class="eye">¿Por qué Severa Flor?</p><h2>Los detalles bonitos abundan.<br>Los <i>inolvidables</i> no.</h2></div>
    <div class="wgrid">{porque}</div>
  </div>
</section>

<section id="ocasiones">
  <div class="wrap">
    <div class="shead"><p class="eye">Ocasiones</p><h2>Sea lo que sea, <i>que se note</i></h2>
    <p class="sd">Amor, celebración, gratitud o despedida: cada ocasión tiene su propio lenguaje floral.</p></div>
    <div class="ogrid">{ocas}</div>
  </div>
</section>

<section class="altsec">
  <div class="wrap">
    <div class="shead"><p class="eye">Opiniones</p><h2>Lo dicen los que <i>regalaron</i></h2></div>
    <div class="opgrid">{ops}</div>
  </div>
</section>

<section id="proceso">
  <div class="wrap">
    <div class="shead"><p class="eye">Proceso de compra</p><h2>De tu idea a su puerta, <i>hoy</i></h2></div>
    <div class="stgrid">{proc}</div>
  </div>
</section>

<section class="altsec" id="cobertura">
  <div class="wrap">
    <div class="shead"><p class="eye">Cobertura</p><h2>Entregamos en toda <i>Bogotá</i></h2>
    <p class="sd">{LOCALIDADES}. Entregas el mismo día para pedidos confirmados en la mañana. También coordinamos alrededores por WhatsApp.</p></div>
    <div class="ctas" style="justify-content:flex-start"><a class="btn b1" href="{wa('Hola Severa Flor, quiero coordinar una entrega')}" target="_blank" rel="noopener">Programar mi entrega</a></div>
  </div>
</section>

<section id="faq">
  <div class="wrap">
    <div class="shead"><p class="eye">Preguntas frecuentes</p><h2>Todo claro, <i>sin espinas</i></h2></div>
    <div class="fwrap">{faqs}</div>
  </div>
</section>

<footer>
  <div class="wrap">
    <div class="fl1">SEVERA <i>FLOR</i></div>
    <div class="fl2">FLORES CON ACTITUD · DISEÑOS QUE IMPACTAN</div>
    <div class="fsoc">{socials}</div>
    <div class="fmeta">WhatsApp <a href="{WA_MAIN}">+57 320 200 5973</a> · Bogotá, Colombia</div>
    <div class="fcp">© Severa Flor Floristería · Bogotá</div>
  </div>
</footer>

<a class="waf" href="{WA_MAIN}" target="_blank" rel="noopener" aria-label="Pedir por WhatsApp"><svg viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><path d="M16 2.9C8.8 2.9 2.9 8.8 2.9 16c0 2.3.6 4.6 1.8 6.6L2.8 29l6.6-1.8c1.9 1.1 4.2 1.7 6.5 1.7 7.2 0 13.1-5.9 13.1-13.1S23.2 2.9 16 2.9zm0 23.9c-2 0-4-.5-5.7-1.6l-.4-.2-4 1.1 1.1-3.9-.3-.4c-1.1-1.8-1.7-3.8-1.7-5.9C5 9.9 9.9 5 16 5s11 4.9 11 11-4.9 10.8-11 10.8zm6-8.1c-.3-.2-1.9-1-2.2-1.1-.3-.1-.5-.2-.8.2-.2.3-.9 1.1-1.1 1.3-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.3-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.3.3-.6.1-.2.1-.4 0-.6-.1-.2-.8-1.8-1-2.5-.3-.6-.5-.5-.8-.6h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.2 1.4 3.5c.2.2 2.4 3.7 5.8 5.2.8.4 1.4.6 1.9.7.8.3 1.6.2 2.2.1.7-.1 1.9-.8 2.2-1.6.3-.8.3-1.4.2-1.6-.1-.1-.3-.2-.6-.4z"/></svg></a>
'''

# ─────────────────────────────────────────────────────────────────
CSS_SHARED = '''
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
img{max-width:100%;display:block}
.wrap{max-width:1140px;margin:0 auto;padding:0 22px}
nav{position:sticky;top:0;z-index:100;backdrop-filter:blur(10px)}
.nrow{display:flex;align-items:center;justify-content:space-between;height:72px}
.logo{text-decoration:none;line-height:1.1}
.logo .l1{display:block;font-weight:900;font-size:19px;letter-spacing:2px}
.logo .l2{display:block;font-size:9px;letter-spacing:3px}
.nlinks{display:flex;gap:22px;align-items:center}
.nlinks a{text-decoration:none;font-size:13.5px;font-weight:600;letter-spacing:.4px}
.ncta{padding:10px 20px;border-radius:100px}
.hero{position:relative;min-height:88vh;display:flex;align-items:center;overflow:hidden}
.hero-img{position:absolute;inset:0;background-size:cover;background-position:center}
.hin{position:relative;z-index:2;padding-top:70px;padding-bottom:70px}
.pre{font-size:13px;font-weight:700;letter-spacing:3px;text-transform:uppercase;margin-bottom:18px}
.hero h1{font-size:clamp(44px,8.5vw,96px);line-height:.98;margin-bottom:22px}
.sub{font-size:clamp(16px,2vw,20px);max-width:520px;margin-bottom:34px}
.ctas{display:flex;gap:14px;flex-wrap:wrap}
.btn{display:inline-block;font-weight:700;font-size:15px;padding:16px 34px;border-radius:100px;text-decoration:none;transition:.2s}
section{padding:84px 0}
.shead{max-width:760px;margin-bottom:46px}
.eye{font-size:12px;font-weight:700;letter-spacing:3.5px;text-transform:uppercase;margin-bottom:12px}
.shead h2{font-size:clamp(30px,4.4vw,52px);line-height:1.05}
.sd{margin-top:14px;font-size:16.5px;max-width:640px}
.pgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.prod{border-radius:18px;overflow:hidden;transition:.25s;display:flex;flex-direction:column}
.prod:hover{transform:translateY(-6px)}
.ph{aspect-ratio:1/1.05;overflow:hidden}
.ph img{width:100%;height:100%;object-fit:cover;transition:transform .6s}
.prod:hover .ph img{transform:scale(1.06)}
.pi{padding:18px 18px 20px;flex:1;display:flex;flex-direction:column}
.pi h3{font-size:17px;margin-bottom:6px}
.pi p{font-size:13px;flex:1;line-height:1.55}
.row{display:flex;justify-content:space-between;align-items:center;margin-top:14px;gap:10px}
.price{font-size:12.5px}
.price b{font-size:16px}
.mini-cta{font-size:12.5px;font-weight:700;text-decoration:none;padding:9px 16px;border-radius:100px;white-space:nowrap;transition:.2s}
.under{margin-top:30px;font-size:15px}
.wgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.why .wn{font-size:15px;font-weight:900;letter-spacing:1px;margin-bottom:12px}
.why h3{font-size:17.5px;margin-bottom:8px}
.why p{font-size:13.5px;line-height:1.6}
.ogrid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.oca{display:block;text-decoration:none;border-radius:18px;padding:28px 26px;transition:.25s}
.oca:hover{transform:translateY(-5px)}
.oca h3{font-size:19px;margin-bottom:8px}
.oca p{font-size:13.5px;line-height:1.6;margin-bottom:16px}
.oca .go{font-size:12.5px;font-weight:700;letter-spacing:.5px}
.opgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.op{border-radius:18px;padding:26px}
.op blockquote{font-size:14.5px;line-height:1.65;margin-bottom:16px}
.op figcaption{font-size:12.5px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase}
.stgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.st .sn{width:42px;height:42px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:17px;margin-bottom:14px}
.st h3{font-size:16.5px;margin-bottom:7px}
.st p{font-size:13.5px;line-height:1.6}
.fwrap{max-width:780px}
.faq{border-radius:14px;margin-bottom:12px;overflow:hidden}
.faq summary{cursor:pointer;padding:19px 24px;font-weight:700;font-size:15.5px;list-style:none;position:relative;padding-right:50px}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:'+';position:absolute;right:22px;top:50%;transform:translateY(-50%);font-size:22px;transition:.2s}
.faq[open] summary::after{transform:translateY(-50%) rotate(45deg)}
.faq p{padding:0 24px 20px;font-size:14.5px;line-height:1.65}
footer{padding:64px 0 40px;text-align:center}
.fl1{font-size:26px;font-weight:900;letter-spacing:3px}
.fl2{font-size:10.5px;letter-spacing:3px;margin:10px 0 24px}
.fsoc{display:flex;gap:20px;justify-content:center;flex-wrap:wrap;margin-bottom:22px}
.fsoc a{text-decoration:none;font-size:13.5px;font-weight:700;letter-spacing:1px}
.fmeta{font-size:13.5px;margin-bottom:8px}
.fmeta a{font-weight:700;text-decoration:none}
.fcp{font-size:11.5px;opacity:.55;margin-top:16px}
.waf{position:fixed;right:22px;bottom:22px;z-index:200;background:#25D366;color:#fff;width:58px;height:58px;border-radius:50%;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 22px rgba(0,0,0,.3);text-decoration:none;transition:.2s}
.waf:hover{transform:scale(1.08)}
.waf svg{width:29px;height:29px}
.marquee{overflow:hidden;white-space:nowrap;padding:16px 0}
.mq{display:inline-block;animation:mq 22s linear infinite;font-weight:900;font-size:15px;letter-spacing:4px}
@keyframes mq{from{transform:translateX(0)}to{transform:translateX(-50%)}}
.lema-static{text-align:center;padding:26px 22px;font-size:13px;letter-spacing:5px;font-weight:700}
@media(max-width:1020px){.pgrid,.wgrid,.stgrid{grid-template-columns:1fr 1fr}.ogrid,.opgrid{grid-template-columns:1fr 1fr}}
@media(max-width:640px){
  .pgrid,.wgrid,.stgrid,.ogrid,.opgrid{grid-template-columns:1fr}
  .nlinks a:not(.ncta){display:none}
  section{padding:56px 0}
  .hero{min-height:78vh}
}
'''

CSS_A = '''
:root{--pk:#FF0F7B;--lm:#A6C400;--pu:#A855F7;--bg:#0a0a0a;--bg2:#141414;--tx:#f4f4f0;--soft:#a9a9a2;--bd:rgba(255,255,255,.1)}
body{font-family:'Poppins',sans-serif;background:var(--bg);color:var(--tx);line-height:1.65;font-size:16px;-webkit-font-smoothing:antialiased}
h1,h2,h3{color:#fff}
i{font-style:normal;font-family:'Permanent Marker',cursive;color:var(--pk)}
h2 i{color:var(--lm)}
nav{background:rgba(10,10,10,.88);border-bottom:1px solid var(--bd)}
.logo .l1{color:#fff}.logo .l1 i{color:var(--lm);font-size:17px}
.logo .l2{color:var(--pk)}
.nlinks a{color:#ddd}.nlinks a:hover{color:var(--pk)}
.ncta{background:var(--pk);color:#fff!important}
.ncta:hover{background:#d10c65}
.hero-img::after{content:'';position:absolute;inset:0;background:linear-gradient(100deg,rgba(5,5,5,.93) 30%,rgba(10,5,10,.55) 70%,rgba(168,85,247,.25))}
.pre{color:var(--lm)}
.hero h1{font-weight:900;letter-spacing:-1px}
.hero h1 i{font-size:.92em}
.sub{color:#d8d8d2}
.b1{background:var(--pk);color:#fff}.b1:hover{background:#d10c65;transform:translateY(-2px)}
.b2{border:2px solid rgba(255,255,255,.45);color:#fff}.b2:hover{border-color:var(--lm);color:var(--lm)}
.marquee{background:var(--pk);color:#0a0a0a;transform:rotate(-1.2deg);margin:-12px 0 0;width:103%;margin-left:-1.5%}
.eye{color:var(--pk)}
.altsec{background:var(--bg2)}
.sd,.pi p,.why p,.oca p,.op blockquote,.st p,.faq p,.under{color:var(--soft)}
.prod{background:var(--bg2);border:1px solid var(--bd)}
.altsec .prod{background:var(--bg)}
.prod:hover{border-color:var(--pk);box-shadow:0 12px 40px rgba(255,15,123,.15)}
.price{color:var(--soft)}.price b{color:var(--lm)}
.mini-cta{background:rgba(255,15,123,.14);color:var(--pk);border:1px solid rgba(255,15,123,.4)}
.mini-cta:hover{background:var(--pk);color:#fff}
.under a{color:var(--lm)}
.why .wn{color:var(--pu)}
.oca{background:var(--bg2);border:1px solid var(--bd)}
.oca:hover{border-color:var(--lm)}
.oca .go{color:var(--pk)}
.oca.sober{background:#101014;border:1px solid rgba(255,255,255,.16)}
.oca.sober h3{color:#e8e8e8}.oca.sober .go{color:#b9b9c9}
.op{background:var(--bg);border:1px solid var(--bd);border-left:4px solid var(--pu)}
.op figcaption{color:var(--lm)}
.st .sn{background:var(--pk);color:#fff}
.faq{background:var(--bg2);border:1px solid var(--bd)}
.faq summary{color:#fff}.faq summary::after{color:var(--pk)}
footer{background:#060606;border-top:1px solid var(--bd)}
.fl1{color:#fff}.fl1 i{color:var(--pk)}
.fl2{color:var(--lm)}
.fsoc a{color:#ccc}.fsoc a:hover{color:var(--pk)}
.fmeta{color:var(--soft)}.fmeta a{color:var(--lm)}
.fcp{color:#777}
'''

CSS_B = '''
:root{--pk:#FF0F7B;--ink:#0c0c0c;--soft:#5c5c58;--bg:#ffffff;--bg2:#f7f6f3;--bd:#e8e6e1}
body{font-family:'Poppins',sans-serif;background:var(--bg);color:var(--ink);line-height:1.7;font-size:16px;-webkit-font-smoothing:antialiased}
h1,h2,h3{font-family:'Playfair Display',serif;color:var(--ink);font-weight:600}
i{font-style:italic;color:var(--pk)}
nav{background:rgba(255,255,255,.92);border-bottom:1px solid var(--bd)}
.logo .l1{color:var(--ink);font-family:'Playfair Display',serif;font-weight:700}
.logo .l2{color:var(--pk)}
.nlinks a{color:var(--ink)}.nlinks a:hover{color:var(--pk)}
.ncta{background:var(--ink);color:#fff!important}
.ncta:hover{background:#333}
.hero-img::after{content:'';position:absolute;inset:0;background:linear-gradient(100deg,rgba(255,255,255,.96) 32%,rgba(255,255,255,.62) 62%,rgba(255,255,255,.15))}
.pre{color:var(--pk)}
.hero h1{font-weight:600;letter-spacing:0}
.sub{color:var(--soft)}
.b1{background:var(--ink);color:#fff}.b1:hover{background:#333;transform:translateY(-2px)}
.b2{border:1.5px solid var(--ink);color:var(--ink)}.b2:hover{background:var(--ink);color:#fff}
.lema-static{color:var(--soft);border-bottom:1px solid var(--bd)}
.eye{color:var(--pk)}
.altsec{background:var(--bg2)}
.sd,.pi p,.why p,.oca p,.op blockquote,.st p,.faq p,.under{color:var(--soft)}
.prod{background:#fff;border:1px solid var(--bd)}
.prod:hover{box-shadow:0 16px 44px rgba(12,12,12,.09)}
.pi h3{font-size:18px}
.price{color:var(--soft)}.price b{color:var(--ink)}
.mini-cta{background:var(--ink);color:#fff}
.mini-cta:hover{background:var(--pk)}
.under a{color:var(--pk)}
.why .wn{color:var(--pk)}
.oca{background:#fff;border:1px solid var(--bd)}
.oca:hover{box-shadow:0 14px 38px rgba(12,12,12,.08)}
.oca .go{color:var(--pk)}
.oca.sober{background:var(--bg2)}
.op{background:#fff;border:1px solid var(--bd);border-left:3px solid var(--pk)}
.op blockquote{font-family:'Playfair Display',serif;font-style:italic;font-size:15.5px}
.op figcaption{color:var(--ink)}
.st .sn{background:var(--ink);color:#fff}
.faq{background:#fff;border:1px solid var(--bd)}
.faq summary{color:var(--ink)}.faq summary::after{color:var(--pk)}
footer{background:var(--ink)}
.fl1{color:#fff;font-family:'Playfair Display',serif}.fl1 i{color:var(--pk)}
.fl2{color:#cfcfc9}
.fsoc a{color:#ddd}.fsoc a:hover{color:var(--pk)}
.fmeta{color:#a9a9a2}.fmeta a{color:#fff}
.fcp{color:#888}
'''

def render(theme, fname, page_title, desc):
    A = theme == "A"
    fonts = ("https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&family=Permanent+Marker&display=swap" if A else
             "https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500&display=swap")
    css = CSS_SHARED + (CSS_A if A else CSS_B)
    schemas = "".join(f'\n<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in [BIZ_SCHEMA, FAQ_SCHEMA])
    html = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{page_title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:title" content="{page_title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{IMG["hero"]}">
<meta property="og:locale" content="es_CO">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{fonts}" rel="stylesheet">
<style>{css}</style>{schemas}
<!-- GA4: descomentar y poner el ID real al publicar
<script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}};gtag('js',new Date());gtag('config','G-XXXXXXXXXX');</script>
-->
</head>
<body>
{body(theme)}
</body>
</html>'''
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), fname)
    open(out, "w", encoding="utf-8").write(html)
    print("built", fname, len(html)//1024, "KB")

TITLE = "Severa Flor · Floristería en Bogotá | Flores a Domicilio con Actitud"
DESC = "Floristería en Bogotá con diseño floral de autor: ramos de rosas, bouquets, cajas florales y arreglos para toda ocasión. Flores a domicilio el mismo día. Pide por WhatsApp."

render("A", "severa.html", TITLE, DESC)
render("B", "editorial.html", TITLE, DESC)
print("OK")

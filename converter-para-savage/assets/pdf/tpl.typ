#import "marcas.typ": ERAS // {nome da entrada: texto do marcador}; vazio se o cenário não usa marcadores
#let H = ("SairaC", "SairaE")
#let S = ("BarlowC", "BarlowD")
#set text(font: ("Barlow", "BarlowE"), size: 9.4pt, lang: "pt", region: "br", fill: rgb("#1b1e24"), hyphenate: true)
#set par(leading: .52em, spacing: .62em, justify: false)
#let ix(n) = [#metadata(n)<ix>]
#let hid(l, t) = place(hide(heading(level: l, outlined: true, bookmarked: true, t)))
#let G = rgb("#59606e")
#let ls(..a) = text(font: S, ..a)
#let band(A, t, s, o: true) = {
  if o { hid(2, t) }
  block(width: 100%, fill: A, inset: (x: 14pt, y: 10pt), radius: (top-right: 14pt, bottom-left: 14pt), {
    set text(fill: white); set par(leading: .3em, spacing: 8pt)
    text(font: H, size: 25pt, weight: 800, hyphenate: false, t)
    if s != "" { parbreak(); text(size: 11pt, s) }
  })
}
#let gold = rgb("#D9A441")
#let est = ("Novato": "#4F7D3A", "Experiente": "#1F6F9E", "Veterano": "#7B4FA3", "Heroico": "#B4620A", "Lendário": "#A3222B")
#let pil(r) = box(fill: rgb(est.at(r)), radius: 2pt, inset: (x: 4pt, y: 2.2pt), baseline: .6pt, ls(size: 7.8pt, weight: 700, fill: white, r))
#let exi(q) = if q != "" { { set text(hyphenate: false); ls(size: 9pt, weight: 500, fill: G, "Requisito: " + q) } }
#let er(n, c: none) = { let v = ERAS.at(n, default: none); if v != none { h(4pt, weak: true); box(stroke: .5pt + (if c != none { c } else { rgb("#C9962F") }), radius: 2pt, inset: (x: 2.6pt, y: 1.6pt), baseline: 1.2pt, ls(size: 7.6pt, weight: 700, fill: if c != none { c } else { rgb("#8a5f0c") }, v)) } }
#let nm(A, n, s: 12.5pt) = text(font: H, size: s, weight: 700, fill: A.darken(12%), hyphenate: false, n)
#let hd(A, l, z: 9.8pt) = ls(size: z, weight: 700, fill: A.darken(15%), l)
#let a(g, b, s: false, r: false, im: none) = ((g: g, b: b, s: s, r: r, im: im),)
#let sect(A, t, s: "") = a(16, s: true, block(width: 100%, stroke: (bottom: 2pt + A), inset: (bottom: 4pt), { set par(spacing: 4pt); text(font: H, size: 16pt, weight: 700, fill: A, t); if s != "" { parbreak(); text(size: 8.8pt, style: "italic", fill: G, s) } }))
#let rp(A, l, t) = if l == "" { par(t) } else if t == "" { hd(A, l, z: 10.5pt) } else { par(hanging-indent: 8pt)[#hd(A, l) #h(2pt) #t] }
#let rich(A, L) = for (l, t) in L { rp(A, l, t); parbreak() }
#let richa(A, L, g: 5.8) = L.map(((l, t)) => a(if t == "" { 8 } else { g }, rp(A, l, t), s: t == "")).flatten()
#let rule(A, n, L, ti: true) = (if ti { a(16, { hid(3, n); ix(n); nm(A, n, s: 16pt); er(n) }, s: true) } else { a(0, { ix(n); v(-1pt) }, s: true) }) + richa(A, L)
#let rx(A, L) = { if L.at(0) != "" { par(L.at(0)) }; for (l, t) in L.slice(1) { par(hanging-indent: 8pt)[#hd(A, l) #h(2pt) #t] } }
#let edge(A, n, r, d, rk: "", rq: "") = a(9.5, { ix(n); set par(spacing: 4.4pt); nm(A, n); if rk != "" { h(4pt); pil(rk) }; er(n); if rq != "" { parbreak(); exi(rq) }; if r != "" { parbreak(); ls(size: 9pt, weight: 500, fill: G, r) }; parbreak(); d })
#let stat(A, l, v_) = box(fill: A.lighten(88%), radius: 2pt, inset: (x: 5pt, y: 3pt))[#ls(size: 8.8pt, weight: 600, fill: A.darken(20%), l) #ls(size: 10.5pt, weight: 700, v_)]
#let gear(A, i, n, m, d, gr: "", rk: "", rq: "") = a(8.5, {
  ix(n)
  let b = { set par(spacing: 3.6pt); nm(A, n, s: 11pt); if rk != "" { h(4pt); pil(rk) }; er(n); parbreak(); ls(size: 9pt, weight: 500, fill: G, m + if gr != "" { " · " + gr }); if rq != "" { parbreak(); exi(rq) }; parbreak(); d }
  if i == none { b } else { grid(columns: (1.05cm, 1fr), gutter: 7pt, box(clip: true, radius: 3pt, image(i, width: 1.05cm)), b) }
})
#let alc = ("Luz": rgb("#2b78c5"), "Sombrio": rgb("#a11d2b"), "Universal": rgb("#6b5b95"), "Tecnologia": rgb("#a8600a"))
#let power(A, i, n, r, al, pp, rg, du, bs, d, U) = a(11.5, {
  ix(n)
  let c = alc.at(al, default: A)
  grid(columns: (if i == none { 0cm } else { 1.15cm }, 1fr), gutter: if i == none { 0pt } else { 7pt }, align: horizon, if i != none { box(clip: true, radius: 3pt, image(i, width: 1.15cm)) }, {
    set par(spacing: 3.6pt); nm(c, n); h(4pt); pil(r); er(n); parbreak()
    ls(size: 9pt, weight: 500, fill: G, al + " · " + pp + " PP · " + rg + " · " + du)
  })
  v(-1pt); set par(spacing: 3.5pt)
  par[#d #if bs != "Poder próprio" { ls(size: 8.8pt, fill: rgb("#59606e"), "Base: " + bs + ".") }]
  for (l, t) in U { par(hanging-indent: 8pt)[#ls(size: 9.2pt, weight: 700, fill: c, l) #h(2pt) #t] }
})
#let mon(A, i, n, s, wc, dg, at, sk, pa, pr, to, H_) = {
  let q(l, t) = a(4.3, par(hanging-indent: 8pt)[#hd(A, l, z: 9.6pt) #h(2pt) #t])
  a(19, s: true, { hid(3, n); ix(n)
    block(width: 100%, fill: A, inset: (x: 8pt, y: 5pt), radius: (top-right: 10pt), grid(columns: (1fr, auto), align: horizon, text(font: H, size: 14.5pt, weight: 700, fill: white, hyphenate: false, n), ls(size: 9pt, weight: 600, fill: white, { er(n, c: white); h(4pt) } + (if wc { "Carta Selvagem · " } else { "" }) + "Perigo " + str(dg))))
  })
  if i != none { a(6, r: true, s: true, im: i, none) }
  a(6, r: true, s: true, {
    set par(spacing: 6pt)
    par(text(style: "italic", s)); par({ stat(A, "Movimentação", pa); h(4pt); stat(A, "Aparar", pr); h(4pt); stat(A, "Resistência", to) })
  })
  a(6, s: true, par[#hd(A, "Atributos", z: 9.6pt) #h(2pt) #at])
  a(4.3, par[#hd(A, "Perícias", z: 9.6pt) #h(2pt) #sk])
  for (l, t) in H_ { q(l, t) }
}
#let big(A, cols, hd, R) = {
  let f(fill, cells) = { set text(size: 8.4pt); set par(leading: .42em); table(columns: cols, stroke: none, inset: (x: 4pt, y: 3.6pt), align: horizon + left, fill: fill, ..cells) }
  a(0, r: true, s: true, f(A, hd.map(x => ls(size: 9.2pt, weight: 700, fill: white, x)))) + R.enumerate().map(((k, c)) => a(0, r: true, f(if calc.odd(k) { A.lighten(91%) }, c))).flatten()
}
#let card(L, k) = L.enumerate().map(((i, x)) => x + (c: if i == 0 { k } else { "" }))

#let textb(A, L) = richa(A, L)

#let curi(A, z, n, d) = { set par(spacing: 3.6pt, leading: .5em); set text(size: z, font: ("Barlow", "BarlowE")); par(text(font: H, size: z * 1.18, weight: 700, fill: A, n)); par(d) }
#let curbox(A, w, h, K) = block(width: w, height: h * 1pt, clip: true, fill: A.lighten(91%), radius: (top-right: 14pt, bottom-left: 14pt), {
  if K.hd { block(width: 100%, height: 27pt, fill: A, inset: (x: 12pt), below: 0pt, align(horizon, text(font: H, size: 14.5pt, weight: 800, fill: white, "Você sabia?"))) }
  let f(L) = block(width: 100%, height: 100%, { v(1fr); for (i, x) in L.enumerate() { if i > 0 { v(1fr); line(length: 100%, stroke: .5pt + A.lighten(60%)); v(1fr) }; block(above: 0pt, below: 0pt, curi(A, K.z * 1pt, ..x)) }; v(1fr) })
  block(width: 100%, height: h * 1pt - if K.hd { 27pt } else { 0pt }, above: 0pt, inset: (x: 12pt, y: 4pt), if K.c.len() == 1 { f(K.c.at(0)) } else { grid(columns: (1fr, 1fr), rows: 100%, column-gutter: 20pt, ..K.c.map(f)) })
})

#let capa(titulo, sub, autor, aviso, img: none) = page(margin: 0pt, fill: rgb("#0d1420"), background: if img != none { image(img, width: 100%, height: 100%, fit: "cover") }, {
  set text(fill: white)
  place(bottom, block(width: 100%, height: 10.5cm, fill: gradient.linear(rgb(0, 0, 0, 0), rgb(0, 0, 0, 235), angle: 90deg)))
  place(bottom + center, dy: -1.3cm, { set par(spacing: 13pt); text(font: H, size: 58pt, weight: 800, hyphenate: false, upper(titulo)); parbreak(); ls(size: 20pt, weight: 500, tracking: 5pt, upper(sub)); parbreak(); v(8pt); ls(size: 14pt, weight: 600, tracking: 2pt, upper(autor)); parbreak(); text(size: 9.5pt, aviso) })
})
#let abre(A, n, t, s, img: none) = {
  set page(margin: 0pt, columns: 1, header: none, footer: none, fill: A.darken(35%), background: if img != none { image(img, width: 100%, height: 100%, fit: "cover") })
  pagebreak(weak: true); hid(1, t)
  place(top + left, dx: 1.7cm, dy: 1.6cm, ls(size: 13pt, weight: 600, fill: white, tracking: 3pt, "LIVRO " + str(n)))
  place(bottom, block(width: 100%, inset: (x: 1.7cm, top: 3cm, bottom: 1.7cm), fill: gradient.linear(rgb(0, 0, 0, 0), rgb(0, 0, 0, 200), angle: 90deg), { set text(fill: white); set par(leading: .3em, spacing: 14pt); text(font: H, size: 56pt, weight: 800, hyphenate: false, upper(t)); parbreak(); line(length: 4cm, stroke: 3pt + white); text(size: 15pt, s) }))
}

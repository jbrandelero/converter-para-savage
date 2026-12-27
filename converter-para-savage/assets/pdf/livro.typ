#import "tpl.typ": *
#import "corpo.typ": books, INFO
#let CUR = json("cur.json")
#let CW = 243.07pt
#let PW = 507.4pt
#let modo = sys.inputs.at("modo", default: "medir")
#let wid(s) = if s.tb { PW } else { CW }
#let rod(A, t) = context {
  let p = counter(page).get().first(); set text(font: S, size: 9.5pt, fill: rgb("#5a6070"), weight: 500)
  let a = box(fill: A, inset: (x: 7pt, y: 3.5pt), radius: 2pt, text(fill: white, weight: 700, str(p)))
  let u = text(size: 7.5pt, INFO.aviso)
  if calc.even(p) [#a #h(6pt) #INFO.titulo #h(1fr) #u] else [#u #h(1fr) #t #h(6pt) #a]
}
#set document(title: INFO.titulo, author: INFO.autor)
#set text(font: ("Barlow", "BarlowE"), size: 9.4pt, lang: "pt", region: "br", fill: rgb("#1b1e24"), hyphenate: true, costs: (hyphenation: 160%, runt: 500%))
#set par(leading: .52em, spacing: .62em, justify: false, linebreaks: "optimized")
#set page(paper: "a4")
#show heading: set text(font: H)
#show regex("(Requisito|REQUISITO):"): set text(weight: 700)
#capa(INFO.titulo, INFO.sub, INFO.autor, INFO.aviso, img: INFO.capa)
#[
  #set page(margin: (x: 1.6cm, y: 1.8cm))
  #band(rgb("#0d1420"), "Sumário", "", o: false)
  #show outline.entry.where(level: 1): it => { v(9pt, weak: true); link(it.element.location(), block(fill: rgb("#0d1420"), inset: (x: 7pt, y: 4.4pt), width: 100%, radius: 2pt, text(font: H, size: 12.5pt, weight: 700, fill: white, [#it.body() #h(1fr) #it.page()]))) }
  #show outline.entry.where(level: 2): it => link(it.element.location(), block(above: 2.6pt, below: 0pt, [#it.body() #box(width: 1fr, repeat(text(fill: rgb("#a9afba"), " . "))) #it.page()]))
  #columns(2, gutter: .75cm, outline(title: none, depth: 2, indent: 0pt, target: heading.where(level: 1).or(heading.where(level: 2))))
  #v(1fr)
  #block(width: 100%, fill: rgb("#eef1f5"), inset: 12pt, radius: (top-right: 14pt, bottom-left: 14pt), { set text(size: 8.6pt); nm(rgb("#0E7C86"), "Créditos e Uso", s: 14pt); for c in INFO.creditos { par(c) } })
]
#if modo == "medir" { context for (i, k) in books.enumerate() { for (j, s) in k.S.enumerate() {
  let R = s.at.map(x => if x.im != none { let m = measure(image(x.im)); (0, x.g, x.s, x.r, m.width / m.height, x.c) } else { (measure(block(width: wid(s), x.b)).height.pt(), x.g, x.s, x.r, 0, x.c) })
  [#metadata((i, j, s.tb, measure(block(width: PW, s.b)).height.pt(), R))<med>]
} } } else {
  let P = json("plano.json")
  for (i, k) in books.enumerate() {
    k.p
    set page(margin: (x: 1.55cm, top: 1.9cm, bottom: 1.7cm), columns: 1, fill: none, background: none, header: none, footer: rod(k.A, k.t))
    for pg in P.at(i) {
      pagebreak(weak: true)
      block(width: 100%, height: 100%, for (t, j, n, x, y, h) in pg {
        place(top + left, dx: x * 1pt, dy: y * 1pt,
          if t == "b" { block(width: PW, k.S.at(j).b) }
          else if t.starts-with("art") { let c = CUR.at(str(i) + "-" + t + "-" + str(j) + "-" + str(calc.round(y)) + "-" + str(calc.round(x)), default: none); if c != none { curbox(k.A, if t == "arte" { PW } else { CW }, h, c) } }
          else { let s = k.S.at(j); let z = s.at.at(n)
            block(width: wid(s), if z.im != none { align(center, box(clip: true, radius: 5pt, image(z.im, height: h * 1pt))) } else { z.b }) })
      })
    }
  }
  [
    #set page(margin: (x: 1.5cm, y: 1.7cm), columns: 4, footer: rod(rgb("#0d1420"), "Índice"), fill: none, background: none)
    #set columns(gutter: .45cm)
    #pagebreak(weak: true)
    #place(top, scope: "parent", float: true, clearance: 10pt, { hid(1, "Índice"); band(rgb("#0d1420"), "Índice", "", o: false) })
    #set text(size: 7.6pt, font: S); #set par(leading: .4em, spacing: 2pt, hanging-indent: 6pt)
    #context {
      let seen = (:)
      for m in query(<ix>) { let p = str(counter(page).at(m.location()).first()); let l = seen.at(m.value, default: ()); if p not in l { l.push(p) }; seen.insert(m.value, l) }
      let f = s => { let o = lower(s); for (a, b) in (("á", "a"), ("à", "a"), ("â", "a"), ("ã", "a"), ("é", "e"), ("ê", "e"), ("í", "i"), ("ó", "o"), ("ô", "o"), ("õ", "o"), ("ú", "u"), ("ü", "u"), ("ç", "c")) { o = o.replace(a, b) }; o }
      let cur = ""
      for (k, v_) in seen.pairs().sorted(key: x => f(x.at(0))) {
        let c = upper(f(k).first())
        if c != cur { cur = c; block(above: 7pt, below: 3pt, sticky: true, text(font: H, size: 13pt, weight: 800, c)) }
        par[#k, #v_.join(", ")]
      }
    }
  ]
}

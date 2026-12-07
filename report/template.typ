#let report(
  title: [],
  author: [],
  affiliation: [],
  abstract: [],
  body,
) = [

  #set page(
    paper: "a4",
    margin: 2.3cm,
    columns: 1,
    numbering: "1",
  )

  #set par(
    justify: true,
    leading: 0.40em,
    spacing: 1.00em,
    first-line-indent: 0.0em,
  )

  #set text(
    font: "Times New Roman",
    size: 12pt,
    lang: "en",
    region: "GB",
  )

  #set heading(
    numbering: "1.1",
  )

  #set math.equation(numbering: "(1)")

  #show heading.where(level: 1): set text(size: 14pt, weight: "bold")
  #show heading.where(level: 2): set text(size: 12pt, weight: "bold")
  #show heading.where(level: 3): set text(size: 12pt, style: "italic", weight: "regular")

  #[
    #set par(justify: false)
    #text(
      size: 18pt,
      weight: "bold",
    )[#title]
  ]

  #v(0.1em)

  #text(12pt)[#author]

  #text(12pt)[_#affiliation;_]

  #block(
    width: 100%,
    above: 1.2em,
    below: 1.2em,
    inset: (x: 1cm, y: 0cm),
  )[
    *Abstract*. #abstract
  ]

  #body
]

# Thesis source

`main.tex` is a thesis-style draft based on the supplied NIT Durgapur
Mechanical Engineering format. It includes the project details, student
and guide names, literature review of the two supplied papers, the
available ideal-gas calculations, and an explicit record of the
limitations of the OpenFOAM pilot.

## Compile

From this directory, with a LaTeX distribution that includes `natbib` and
the `agsm` bibliography style, run:

```sh
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

The source creates placeholders for missing flow-field figures. Add
verified result images under `report/figures/` using these exact names:

- `mach-contour.png`
- `pressure-contour.png`
- `velocity-contour.png`
- `tke-contour.png`

Do not use the short, mesh-quality-failing pilot as a validated result.
Update the draft's academic session, acknowledgements, signatures,
certificate wording, and any institute-specific formatting requirements
with the guide before submission.

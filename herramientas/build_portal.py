"""Genera index.html del portal CampusIA (campusia-hub.github.io).

Fuentes (en datos/):
  asignaturas.json     copia del registro de campusia-hub/aprendia (una entrada por app)
  tutor_ia.json        ejemplos de asignaturas con tutor de IA que se muestran en la portada
  descripciones.json   subtítulo de cada app en es/en/pt, tomado del catálogo fborrasumh/ia

Uso:  python3 herramientas/build_portal.py
"""
import json
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
DATOS = RAIZ / "datos"
HERR = RAIZ / "herramientas"

COLORES = {"Ciencias de la Salud": "#BD2A34", "Agroalimentaria": "#439040", "Ciencias": "#1D6A9C",
           "Ciencias Sociales y Jurídicas": "#6A4C93", "Ingeniería y Arquitectura": "#8A5A12"}


def cita_nombre(nombre):
    """«Fernando Borrás Rocher» -> «Borrás Rocher, F.» (dos apellidos si hay tres o más palabras)."""
    p = nombre.split()
    if len(p) < 2:
        return nombre
    corte = len(p) - 2 if len(p) >= 3 else 1
    return f"{' '.join(p[corte:])}, {' '.join(x[0] + '.' for x in p[:corte])}"


def catalogo():
    reg = json.loads((DATOS / "asignaturas.json").read_text(encoding="utf-8"))
    desc = json.loads((DATOS / "descripciones.json").read_text(encoding="utf-8"))
    tutor = json.loads((DATOS / "tutor_ia.json").read_text(encoding="utf-8"))
    ids = {e["id"] for e in reg["apps"]}
    apps = []
    for e in reg["apps"] + [x for x in tutor["extra"] if x["id"] not in ids]:
        d = desc.get(e["id"]) or e.get("desc", {})
        apps.append({
            "id": e["id"], "nombre": e["nombre"], "url": e["url"], "repo": e["repo"], "doi": e.get("doi") or "",
            "uni": e["universidad"], "tit": e.get("titulacion") or "", "asig": e.get("asignatura") or "",
            "codigo": e.get("codigo") or "", "ambito": e["ambito"], "rama": e["rama"], "color": COLORES[e["rama"]],
            "galeria": e.get("galeria", "curada"),
            "desc": {k: d.get(k) or d.get("es", "") for k in ("es", "en", "pt")},
            "autores": [{"n": a["nombre"], "cita": cita_nombre(a["nombre"]), "orcid": a.get("orcid", "")}
                        for a in e.get("autores", [])],
        })
    faltan = {x["id"] for g in tutor["grupos"] for x in g["apps"]} - {a["id"] for a in apps}
    assert not faltan, f"ejemplos que no están en el catálogo: {faltan}"
    return reg, apps, tutor["grupos"]


def main():
    reg, apps, grupos = catalogo()
    html = (HERR / "plantilla.html").read_text(encoding="utf-8")
    html = html.replace("{{CSS}}", (HERR / "base.css").read_text(encoding="utf-8"))
    html = html.replace("{{CLAVE}}", (HERR / "clave.html").read_text(encoding="utf-8"))
    html = html.replace("{{APPS}}", json.dumps(apps, ensure_ascii=False, indent=1))
    html = html.replace("{{TUTOR}}", json.dumps(grupos, ensure_ascii=False))
    html = html.replace("{{UNIS}}", json.dumps(reg["universidades"], ensure_ascii=False))
    html = html.replace("{{ACTUALIZADO}}", reg.get("actualizado", ""))
    assert "{{" not in html, "quedan marcadores sin sustituir"
    (RAIZ / "index.html").write_text(html, encoding="utf-8")
    print(f"index.html: {len(apps)} apps, {len(html)//1024} KB")


if __name__ == "__main__":
    main()

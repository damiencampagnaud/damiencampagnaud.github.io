# Recopie les cartels des voisins de vitrine (recherche/fiches/*.json) dans le bloc COMPAGNONS de contenu.js.
# python3 recherche/fiches/fusionne.py   (depuis le dossier du site ; peut être relancé sans risque)
import json, pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent.parent; C = R / "voyage-des-continents/contenu.js"
s = C.read_text(); a = s.index("const COMPAGNONS = {"); b = s.index("\n};", a)
q = lambda t: json.dumps(t, ensure_ascii=False); lignes = []
for f in sorted(pathlib.Path(__file__).parent.glob("*.json")):
    j = json.loads(f.read_text())
    if j.get("milieu"): print("Milieu proposé pour", f.stem, ":", j["milieu"])      # à relire et à recopier à la main dans GISEMENTS
    lignes.append(f"  /* {f.stem} */")
    for k, v in j.get("voisins", {}).items():
        for champ in ("nom", "sci", "age", "taille", "txt"):
            assert v.get(champ), (f.name, k, champ)
            assert "!" not in v[champ] and "—" not in v[champ] and not re.search(r"\d\.\d", v[champ]) and not re.search(r"(^|\s)-\d", v[champ]), (f.name, k, v[champ])
        assert re.fullmatch(r"[a-z_0-9]+", k), k
        lignes.append(f"  {k}: {{ nom: {q(v['nom'])}, sci: {q(v['sci'])}, age: {q(v['age'])}, taille: {q(v['taille'])},\n    txt: {q(v['txt'])} }},")
C.write_text(s[:a] + "const COMPAGNONS = {\n" + "\n".join(lignes) + s[b:])
print(sum(l.startswith("  ") and ":" in l and not l.startswith("  /*") and not l.startswith("    ") for l in lignes), "voisins écrits")

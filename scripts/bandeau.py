"""23/12/2026 (Anthony : « bandeau bonnes fêtes de fin d'année »).
Bandeau saisonnier en haut des pages publiques de mycreativesite.fr (pas les modèles, démos, espace client ni admin).
Il se masque tout seul après FIN (script en ligne). Pour l'enlever pour de bon : ACTIF = False puis relancer build_seo.py."""
import os, re, glob
ACTIF = True
FIN = "2027-01-04"   # masqué à partir de cette date
DEB, END = "<!--bandeau-->", "<!--/bandeau-->"
HTML = (DEB + '<div id="bandeau-fetes" style="background:#1D3A8A;color:#fff;text-align:center;'
        'font:500 14px/1.4 system-ui,-apple-system,sans-serif;padding:9px 16px">'
        "Bonnes fêtes de fin d'année et belle année 2027"
        '</div><script>if(new Date()>=new Date("' + FIN + '"))document.getElementById("bandeau-fetes").remove()</script>' + END)
EXCLUS = ("modeles/", "demos/", "admin/", "espace/", "node_modules/", ".git/", "assets/")

def apply(html):
    html = re.sub(re.escape(DEB) + ".*?" + re.escape(END), "", html, flags=re.S)
    if ACTIF and "<body" in html and "a été déplacée" not in html:
        html = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + HTML, html, count=1)
    return html

def apply_all(root="."):
    n = 0
    for f in glob.glob(os.path.join(root, "**", "*.html"), recursive=True):
        rel = os.path.relpath(f, root).replace(os.sep, "/")
        if rel.startswith(EXCLUS): continue
        s = open(f, encoding="utf-8").read(); t = apply(s)
        if t != s: open(f, "w", encoding="utf-8").write(t); n += 1
    return n

if __name__ == "__main__":
    print("bandeau :", apply_all(), "pages")

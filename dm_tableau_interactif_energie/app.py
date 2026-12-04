"""Dashboard — Consommation d'électricité et de gaz par territoire (version simplifiée)

Structure inspirée de « Consommation annuelle d'électricité et de gaz par département »
(Agence ORE, data.gouv.fr). Données RECONSTITUÉES (voir README).
Lancement : streamlit run app.py

Un graphique = une question :
  - Évolution dans le temps      -> lignes (une par énergie)
  - Consommation par département -> barres horizontales (classement)
  - Répartition par secteur      -> barres horizontales
  - Variation par département    -> barres horizontales divergentes autour de 0
"""
import os
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.io as pio
import streamlit as st

st.set_page_config(page_title="Consommation d'énergie par territoire", layout="wide")

# ---------- Couleurs : un sens = une couleur (règle 24) ----------
INK = "#1F2933"      # texte
PAPER = "#F0F2F5"    # fond gris très léger
MUTED = "#6B7780"    # texte secondaire
NEUTRAL = "#FF4B4B"  # rouge Streamlit : cohérent avec la sidebar
ZERO = "#1F2933"     # ligne de zéro
# Couleurs réservées aux secteurs (palette Okabe-Ito, lisible en cas de daltonisme).
# Elles ne servent à rien d'autre dans le document.
COL_SECTEUR = {"Résidentiel": "#0072B2", "Tertiaire": "#E69F00",
               "Industrie": "#009E73", "Agriculture": "#CC79A7"}

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Source+Sans+3:wght@400;600&display=swap');
.stApp {{ background: {PAPER}; }}
.block-container {{ padding-top: 1.5rem !important; padding-bottom: 1rem !important; }}
.stMarkdown p, .stMarkdown div, label p {{ font-family: 'Source Sans 3', sans-serif; color: {INK}; }}
#MainMenu, footer, [data-testid="stToolbar"] {{ visibility: hidden; }}
.kicker {{ font-weight: 600; letter-spacing: 3px; text-transform: uppercase; font-size: .78rem;
           color: {NEUTRAL}; margin-bottom: .4rem; }}
.headline {{ font-family: 'Fraunces', serif; font-weight: 600; font-size: 2.8rem; line-height: 1.08;
             margin: 0 0 .8rem 0; max-width: 24ch; }}
.lede {{ font-size: 1.1rem; line-height: 1.55; color: #46535D; max-width: 70ch; margin-bottom: 1rem; }}
.problematique {{ border: 1px solid {INK}; background: white; padding: 1.1rem 1.4rem; max-width: 90ch; margin-bottom: 1rem; }}
.problematique .label {{ font-weight: 600; letter-spacing: 2px; text-transform: uppercase; font-size: .75rem; color: {NEUTRAL}; }}
.problematique .question {{ font-family: 'Fraunces', serif; font-weight: 600; font-size: 1.35rem; line-height: 1.35; margin: .3rem 0 .7rem 0; }}
.problematique ol {{ margin: 0; padding-left: 1.2rem; font-size: .98rem; color: #46535D; }}
.conclusion {{ background: white; border-left: 4px solid {NEUTRAL}; padding: .9rem 1.3rem; max-width: 90ch; font-size: 1.05rem; line-height: 1.55; }}
.banner {{ background: #EBF0F4; border-left: 4px solid #4B5A66; padding: .6rem 1rem; font-size: .95rem;
           max-width: 90ch; margin-bottom: 1.6rem; }}
.statrow {{ display: flex; gap: 3rem; border-top: 1px solid {INK}; padding-top: .9rem; margin-bottom: 1.5rem; flex-wrap: wrap; }}
.stat-num {{ font-family: 'Fraunces', serif; font-weight: 600; font-size: 2.2rem; line-height: 1; }}
.stat-delta {{ font-size: 1rem; color: {NEUTRAL}; margin-top: .25rem; }}
.stat-label {{ font-size: .78rem; letter-spacing: 1px; text-transform: uppercase; color: {MUTED}; margin-top: .25rem; }}
.section {{ font-family: 'Fraunces', serif; font-weight: 600; font-size: 1.5rem; line-height: 1.25;
            margin: 2.4rem 0 .3rem 0; border-top: 1px solid {INK}; padding-top: .8rem; }}
.reading {{ font-size: 1rem; color: #46535D; margin-bottom: .6rem; max-width: 80ch; }}
.note {{ font-size: .85rem; color: {MUTED}; border-top: 1px solid #D5DADE; padding-top: .8rem; margin-top: 2.5rem; }}
</style>""", unsafe_allow_html=True)

# Gabarit commun : fond identique, pas de grille superflue, séparateurs français
pio.templates["simple"] = go.layout.Template(layout=dict(
    paper_bgcolor=PAPER, plot_bgcolor=PAPER,
    font=dict(family="Source Sans 3, sans-serif", color=INK, size=14),
    xaxis=dict(showgrid=False, linecolor="#B8C0C6"),
    yaxis=dict(showgrid=False, linecolor="#B8C0C6"),
    separators=", ",  # virgule décimale, espace pour les milliers
    hoverlabel=dict(bgcolor="white", font_color=INK)))
pio.templates.default = "simple"
PLOT_CFG = {"displayModeBar": False}


# ---------- Mise en forme des nombres à la française ----------
def fr(x, d=1):
    return f"{x:,.{d}f}".replace(",", "\u202f").replace(".", ",").replace("-", "−")


def pct(x):
    return f"{x:+,.1f}\u202f%".replace(",", "\u202f").replace(".", ",").replace("-", "−")


# ---------- Données réelles (Agence ORE) ----------
SECTEURS = ["Résidentiel", "Tertiaire", "Industrie", "Agriculture"]
_SECTEUR_MAP = {"RESIDENTIEL": "Résidentiel", "TERTIAIRE": "Tertiaire",
                "INDUSTRIE": "Industrie", "AGRICULTURE": "Agriculture"}
CSV_PATH = os.path.join(os.path.dirname(__file__), "DEP_conso_2011_ajd.csv")


@st.cache_data
def load_data():
    raw = pd.read_csv(CSV_PATH, encoding="utf-8", encoding_errors="replace", sep=",", low_memory=False)
    # Repérer les colonnes par mot-clé (robuste aux variantes d'accent)
    col_dep = next(c for c in raw.columns if "partement" in c and "Nom" in c)
    col_reg = next(c for c in raw.columns if "gion" in c and "Nom" in c)
    col_conso = next(c for c in raw.columns if c.startswith("Conso totale") and "MWh" in c
                     and "usage" not in c and "thermosensible" not in c)
    raw = raw.rename(columns={
        col_dep: "departement",
        col_reg: "region",
        "FILIERE": "filiere",
        "annee": "annee",
        "CODE GRAND SECTEUR": "secteur_raw",
        col_conso: "conso_mwh",
    })
    # Détecter dynamiquement la valeur "électricité" (robuste aux mojibake)
    elec_val = next((f for f in raw["filiere"].dropna().unique() if "lec" in f), None)
    # Garder uniquement les secteurs connus et les deux filières
    raw = raw[raw["secteur_raw"].isin(_SECTEUR_MAP) & raw["filiere"].isin([elec_val, "Gaz"])]
    raw["secteur"] = raw["secteur_raw"].map(_SECTEUR_MAP)
    raw["conso_gwh"] = pd.to_numeric(raw["conso_mwh"], errors="coerce").fillna(0) / 1000
    # Agréger par (année, département, région, secteur, filière)
    agg = (raw.groupby(["annee", "departement", "region", "secteur", "filiere"], as_index=False)
              ["conso_gwh"].sum())
    # Pivoter pour avoir elec_gwh et gaz_gwh sur la même ligne
    elec = agg[agg["filiere"] == elec_val].drop(columns="filiere").rename(columns={"conso_gwh": "elec_gwh"})
    gaz = agg[agg["filiere"] == "Gaz"].drop(columns="filiere").rename(columns={"conso_gwh": "gaz_gwh"})
    df = elec.merge(gaz, on=["annee", "departement", "region", "secteur"], how="outer").fillna(0)
    df["annee"] = df["annee"].astype(int)
    return df


df = load_data()

# ---------- Filtres ----------
st.sidebar.markdown("**Filtres**")
an_min, an_max = int(df.annee.min()), int(df.annee.max())
p0, p1 = st.sidebar.slider("Période (évolution et variation)", an_min, an_max, (an_min, an_max))
if p0 < p1:
    annee = st.sidebar.slider("Année affichée (classement et secteurs)", p0, p1, p1)
else:
    annee = p0
_conso_region = df.groupby("region")["elec_gwh"].sum().sort_values()
_top10_regions = set(list(_conso_region.head(5).index) + list(_conso_region.tail(5).index))
_all_regions_sorted = sorted(df.region.unique())

st.sidebar.markdown("**Régions**")
selected_regions = [r for r in _all_regions_sorted
                    if st.sidebar.checkbox(r, value=(r in _top10_regions), key=f"r_{r}")]
st.sidebar.markdown("**Secteur**")
secteurs = [s for s in SECTEURS if st.sidebar.checkbox(s, value=True, key=f"s_{s}")]

d = df[df.annee.between(p0, p1) & df.region.isin(selected_regions) & df.secteur.isin(secteurs)]
if d.empty:
    st.warning("Aucune donnée avec ces filtres.")
    st.stop()


def total(col, an):
    return d[d.annee == an][col].sum()


def variation(col):
    return (total(col, p1) / total(col, p0) - 1) * 100 if p0 != p1 else None


# ---------- En-tête ----------
v_e, v_g = variation("elec_gwh"), variation("gaz_gwh")


def delta(v):
    return f"{pct(v)} depuis {p0}" if v is not None else "&nbsp;"


st.markdown(f"""
<div class="kicker">Problématique</div>
<div class="headline">La consommation d'énergie baisse-t-elle partout au même rythme ?</div>
<div class="lede">Quatre graphiques pour répondre : l'évolution dans le temps, le classement des territoires, la répartition par secteur et la variation par territoire.</div>
<div class="banner"><b>Source : Agence ORE / data.gouv.fr.</b> Données réelles de consommation annuelle d'électricité et de gaz par département (2011–2025), tous opérateurs confondus.</div>
<div class="statrow">
  <div><div class="stat-num">{fr(total('elec_gwh', p1) / 1000)} TWh</div>
       <div class="stat-delta">{delta(v_e)}</div><div class="stat-label">Consommation totale d'électricité en {p1}</div></div>
  <div><div class="stat-num">{fr(total('gaz_gwh', p1) / 1000)} TWh</div>
       <div class="stat-delta">{delta(v_g)}</div><div class="stat-label">Consommation totale de gaz en {p1}</div></div>
</div>
<div style="font-size:.8rem;color:{MUTED};margin-bottom:1.2rem">TWh = térawattheure = 1 milliard de kWh. C'est l'unité utilisée pour mesurer la consommation énergétique à l'échelle nationale.</div>""", unsafe_allow_html=True)


# ---------- Évolution dans le temps : une ligne par énergie, deux graphiques ----------
def courbe(col):
    s = d.groupby("annee")[col].sum() / 1000  # GWh -> TWh
    annees, vals = list(s.index), list(s.values)
    etiquettes = [fr(v) if i in (0, len(vals) - 1) else None for i, v in enumerate(vals)]
    n_pts = len(vals)
    textpos = ["bottom center" if i == 0 else ("top right" if i == n_pts - 1 else "top center")
               for i in range(n_pts)]
    fig = go.Figure(go.Scatter(
        x=annees, y=vals, mode="lines+markers+text", text=etiquettes, textposition=textpos,
        line=dict(color=NEUTRAL, width=3), marker=dict(size=7), cliponaxis=False,
        hovertemplate="%{x} : %{y:.1f} TWh<extra></extra>"))
    # annotation du creux si ce n'est pas une extrémité de la période
    i_min = int(np.argmin(vals))
    if 0 < i_min < len(vals) - 1:
        fig.add_annotation(x=annees[i_min], y=vals[i_min], text=f"Creux : {annees[i_min]}",
                           showarrow=True, arrowhead=0, ax=0, ay=40, font=dict(color=MUTED))
    fig.update_layout(
        height=380, margin=dict(t=30, b=40, l=70, r=60),
        paper_bgcolor=PAPER, plot_bgcolor=PAPER,
        font=dict(color=INK),
        xaxis=dict(range=[p0 - 0.5, p1 + 0.5], dtick=2, tickformat="d", title=None, color=INK, linecolor="#B8C0C6"),
        yaxis=dict(range=[0, max(vals) * 1.2], title=dict(text="TWh", standoff=12),
                   showgrid=True, gridcolor="#E3E7EA", color=INK, linecolor="#B8C0C6"))
    return fig


titre1 = (f"Évolution de la consommation d'électricité et de gaz, {p0}–{p1}" if p0 != p1
          else "Évolution de la consommation d'électricité et de gaz")
st.markdown(f'<div class="section">{titre1}</div>', unsafe_allow_html=True)
if p0 == p1:
    st.info("Choisissez une période de plus d'un an pour voir l'évolution.")
else:
    st.markdown(f'<div class="reading">Électricité {pct(v_e)} et gaz {pct(v_g)} entre {p0} et {p1}. '
                'Chaque énergie a son propre graphique, car leurs volumes sont très différents (pas de double axe). '
                "L'axe vertical part de 0.</div>", unsafe_allow_html=True)
    a, b = st.columns(2)
    a.markdown("**Électricité**")
    a.plotly_chart(courbe("elec_gwh"), width="stretch", config=PLOT_CFG, theme=None)
    b.markdown("**Gaz**")
    b.plotly_chart(courbe("gaz_gwh"), width="stretch", config=PLOT_CFG, theme=None)


# ---------- Classement et secteurs : barres horizontales à partir de 0 ----------
def barres(labels, values, colors, texts, xtitle, height, l=10, xmax=None):
    fig = go.Figure(go.Bar(x=values, y=labels, orientation="h", marker_color=colors,
                           text=texts, textposition="outside", cliponaxis=False,
                           hovertemplate="%{y} : %{text}<extra></extra>"))
    _xmax = xmax if xmax is not None else max(values) * 1.2
    fig.update_layout(height=height, margin=dict(t=10, b=60, l=l, r=40),
                      paper_bgcolor=PAPER, plot_bgcolor=PAPER,
                      font=dict(color=INK),
                      xaxis=dict(range=[0, _xmax], title=dict(text=xtitle, standoff=12),
                                 color=INK, linecolor="#B8C0C6"),
                      yaxis=dict(autorange="reversed", title=None, color=INK, linecolor="#B8C0C6"))
    return fig


da = d[d.annee == annee]
c1, c2 = st.columns(2)

with c1:
    rank = (da.groupby("region")["elec_gwh"].sum() / 1000).sort_values(ascending=False)
    st.markdown(f'<div class="section">Consommation d\'électricité par région en {annee}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="reading">{rank.index[0]} est en tête ({fr(rank.iloc[0])} TWh), parmi les {len(rank)} régions sélectionnées. Le classement reflète surtout la population et l\'industrie locale.</div>', unsafe_allow_html=True)
    st.plotly_chart(barres(rank.index, rank.values, NEUTRAL, [fr(v) for v in rank.values], "TWh", 440, l=170),
                    width="stretch", config=PLOT_CFG, theme=None)

with c2:
    mix = da.groupby("secteur")["elec_gwh"].sum().sort_values(ascending=False)
    part = mix / mix.sum() * 100
    st.markdown(f'<div class="section">Répartition de l\'électricité par secteur en {annee}</div>',
                unsafe_allow_html=True)
    st.markdown(f'<div class="reading">{part.index[0]} représente {fr(part.iloc[0], 0)} % de l\'électricité consommée en {annee}.</div>',
                unsafe_allow_html=True)
    st.plotly_chart(barres(part.index, part.values, [COL_SECTEUR[s] for s in part.index],
                           [f"{fr(v, 0)} %" for v in part.values], "Part de l'électricité (%)", 440, l=110, xmax=100),
                    width="stretch", config=PLOT_CFG, theme=None)

# ---------- Variation par région : divergent autour de 0 ----------
if p0 < p1:
    e0 = d[d.annee == p0].groupby("region")["elec_gwh"].sum()
    e1 = d[d.annee == p1].groupby("region")["elec_gwh"].sum()
    commun = e0.index.intersection(e1.index)
    e0, e1 = e0[commun], e1[commun]
    e0 = e0[e0 > 0]
    e1 = e1[e0.index]
    evo = ((e1 / e0 - 1) * 100).dropna().sort_values()
    # Régions sélectionnées mais sans données sur p0 ou p1
    sans_donnees = [r for r in selected_regions if r not in evo.index]
    n_baisse = int((evo < 0).sum())
    pl = "s" if n_baisse > 1 else ""
    st.markdown(f'<div class="section">Variation de la consommation d\'électricité par région, {p0}–{p1}</div>',
                unsafe_allow_html=True)
    nd_msg = (f" ({len(sans_donnees)} région{'s' if len(sans_donnees)>1 else ''} sans données : "
              f"{', '.join(sans_donnees)}.)" if sans_donnees else "")
    v_min, v_max = evo.iloc[0], evo.iloc[-1]
    r_min, r_max = evo.index[0], evo.index[-1]
    st.markdown(f'<div class="reading">Parmi les {len(selected_regions)} régions sélectionnées, '
                f'{n_baisse} région{pl} consomme{"nt" if n_baisse > 1 else ""} moins d\'électricité en {p1} qu\'en {p0}. '
                f'Variation minimale : {r_min} ({pct(v_min)}). '
                f'Variation maximale : {r_max} ({pct(v_max)}).{nd_msg} '
                'Une barre à gauche de la ligne noire = une baisse.</div>', unsafe_allow_html=True)
    lo, hi = min(evo.min(), 0), max(evo.max(), 0)
    marge = (hi - lo) * 0.18
    # Barres avec données
    all_labels = list(evo.index) + sans_donnees
    all_values = list(evo.values) + [0.0] * len(sans_donnees)
    all_colors = [NEUTRAL] * len(evo) + ["#B8C0C6"] * len(sans_donnees)
    all_texts = [pct(v) for v in evo.values] + ["N/D"] * len(sans_donnees)
    fig = go.Figure(go.Bar(x=all_values, y=all_labels, orientation="h", marker_color=all_colors,
                           text=all_texts, textposition="outside", cliponaxis=False,
                           hovertemplate="%{y} : %{text}<extra></extra>"))
    fig.add_vline(x=0, line_color=ZERO, line_width=2.5)
    fig.update_layout(height=max(380, len(all_labels) * 32 + 80), margin=dict(t=10, b=60, l=170, r=40),
                      paper_bgcolor=PAPER, plot_bgcolor=PAPER,
                      font=dict(color=INK),
                      xaxis=dict(range=[lo - marge if lo < 0 else -marge * 0.3,
                                        max(hi + marge, 100) if hi > 0 else marge * 0.6],
                                 title=dict(text=f"Variation de la consommation entre {p0} et {p1} (%)", standoff=12),
                                 ticksuffix=" %", color=INK, linecolor="#B8C0C6"),
                      yaxis=dict(autorange="reversed", title=None, color=INK, linecolor="#B8C0C6"))
    st.plotly_chart(fig, width="stretch", config=PLOT_CFG, theme=None)

    # ---------- Réponse à la problématique (calculée sur les données affichées) ----------

# ---------- Source ----------
st.markdown('<div class="note">Source : Agence ORE, <i>Consommation annuelle d\'électricité et de gaz par département</i>, data.gouv.fr. '
            '1 TWh = 1 000 GWh. Consommation totale agrégée par département, région et secteur.</div>', unsafe_allow_html=True)

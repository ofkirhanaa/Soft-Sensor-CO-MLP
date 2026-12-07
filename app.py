import streamlit as st
import pandas as pd
import json,joblib
from config import *
from modeles import predire
from main import run
from alertes import REFERENCES, moyennes_horaires
st.set_page_config(page_title='Soft Sensor CO',layout='wide')
# Sélecteur de thème de l'interface.
st.session_state.setdefault('theme_sombre', True)
col_titre, col_theme = st.columns([5, 1])
with col_theme:
    if st.button('☀️ Mode clair' if st.session_state.theme_sombre else '🌙 Mode sombre', key='theme_toggle'):
        st.session_state.theme_sombre = not st.session_state.theme_sombre
        st.rerun()
sombre = st.session_state.theme_sombre
fond, texte, surface, bord = ('#0b1624', '#f4f8ff', '#13263a', '#28445e') if sombre else ('#f1f6fb', '#10263c', '#ffffff', '#c9dbea')
accent = '#38d6ef' if sombre else '#087da4'
st.markdown(f"""<style>
.stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {{background: {fond} !important; color: {texte} !important; color-scheme: {'dark' if sombre else 'light'};}}
[data-testid="stMainBlockContainer"] {{padding-top: 2rem; max-width: 1500px;}}
[data-testid="stMain"] :is(h1,h2,h3,h4,p,label,small), [data-testid="stMetricValue"], [data-testid="stMetricLabel"] {{color: {texte};}}
[data-testid="stMain"] h1 {{letter-spacing: -1px;}}
[data-testid="stMain"] h2, [data-testid="stMain"] h3 {{border-left: 3px solid {accent}; padding-left: 12px;}}
[data-testid="stMetric"] {{background: {surface}; border: 1px solid {bord}; border-radius: 16px; padding: 20px; min-height: 120px;}}
[data-testid="stMetricValue"] {{font-weight: 700;}}
[data-testid="stButton"] button, [data-testid="stDownloadButton"] button {{background: {surface}; color: {texte}; border: 1px solid {bord}; border-radius: 10px; min-height: 42px;}}
[data-testid="stButton"] button:hover {{border-color: {accent}; color: {accent};}}
[data-testid="stExpander"] details, [data-testid="stNumberInput"] input, [data-testid="stExpander"] summary {{background: {surface}; color: {texte}; border-color: {bord}; border-radius: 10px;}}
[data-testid="stDataFrame"], [data-testid="stVegaLiteChart"] {{border: 1px solid {bord}; border-radius: 14px; overflow: hidden;}}
[data-testid="stAlert"] p {{color: inherit;}}
</style>""", unsafe_allow_html=True)
with col_titre:
    st.caption('SMART SENSORS  ·  AIR QUALITY')
    st.title('Soft Sensor CO | MLP')
st.caption('Estimation de la concentration de monoxyde de carbone (mg/m³) à partir de mesures indirectes. Prototype académique, non destiné à la sécurité.')
f=BASE/'resultats'
if not (f/'modele.joblib').exists():
    with st.spinner('Entraînement du MLP…'): run()
b=joblib.load(f/'modele.joblib'); d=pd.read_csv(f/'comparaison.csv'); s=json.loads((f/'metriques.json').read_text())
st.caption(f"Découpage chronologique : 50 % développement / 50 % test avant exclusion des données manquantes. Test exploitable : {s['test']} lignes.")
st.session_state.setdefault('position', 0)
st.session_state.setdefault('lecture', False)
a, c, e = st.columns(3)
if a.button('▶ Démarrer la comparaison', use_container_width=True):
    if st.session_state.position >= len(d)-1:
        st.session_state.position = 0
    st.session_state.lecture = True
if c.button('⏸ Pause', use_container_width=True):
    st.session_state.lecture = False
if e.button('↻ Réinitialiser', use_container_width=True):
    st.session_state.lecture = False
    st.session_state.position = 0

@st.fragment(run_every=1.0 if st.session_state.lecture else None)
def afficher_capteur():
    i = st.session_state.position
    r = d.iloc[i]
    st.caption(f"Échantillon {i+1}/{len(d)} | {r['DateHeure']} | Relecture historique (1 ligne/seconde)")
    st.progress((i+1)/len(d))
    st.subheader('Entrées du capteur')
    st.dataframe(pd.DataFrame({'Variable': FEATURES, 'Valeur': [r[k] for k in FEATURES]}), hide_index=True, use_container_width=True)
    prediction = float(predire(b, d.iloc[[i]][FEATURES])[0])
    st.subheader('Sortie et comparaison')
    a,c,e = st.columns(3)
    a.metric('CO estimé (mg/m³)', f'{prediction:.3f}')
    c.metric('CO mesuré (mg/m³)', f'{r[TARGET]:.3f}')
    e.metric('Erreur absolue (mg/m³)', f'{abs(r[TARGET]-prediction):.3f}')
    # Fenêtre glissante : uniquement les échantillons déjà parcourus.
    courbe = d.iloc[max(0,i-49):i+1].copy()
    courbe['CO prédit (MLP)'] = predire(b, courbe[FEATURES])
    courbe['DateHeure'] = pd.to_datetime(courbe['DateHeure'])
    courbe = courbe.rename(columns={TARGET:'CO réel mesuré (dataset)'})
    st.line_chart(courbe, x='DateHeure', y=['CO prédit (MLP)', 'CO réel mesuré (dataset)'], color=['#38bdf8','#f59e0b'])
    st.subheader('Dépassements des références de qualité de l’air')
    st.caption('Indicateurs expérimentaux sur données historiques — références OMS : 1 h, 8 h et 24 h. Ne constitue pas une alarme de sécurité.')
    historique = d.iloc[:i+1]
    dates = pd.to_datetime(historique['DateHeure'])
    estime = moyennes_horaires(dates, predire(b, historique[FEATURES]))
    mesure = moyennes_horaires(dates, historique[TARGET])
    instant = dates.iloc[-1]
    depassements = []
    for h, seuil in REFERENCES.items():
        x, y = estime.loc[instant, h], mesure.loc[instant, h]
        etat = 'Données insuffisantes' if pd.isna(x) else ('Dépassement estimé' if x > seuil else 'Pas de dépassement estimé')
        if pd.notna(x) and x > seuil:
            depassements.append(f'{h} h')
    if depassements:
        st.warning('Dépassement estimé de référence : ' + ', '.join(depassements))
    else:
        st.info('Aucun dépassement estimé sur les fenêtres disponibles. Cela ne garantit pas un air sûr.')
    st.caption('Une fenêtre incomplète (heures manquantes) ne permet pas de conclure. Les moyennes utilisent les heures historiques, pas les secondes de simulation.')
    st.caption('Supervision expérimentale : '+('anomalie suspectée' if r['Alarme'] else 'aucune anomalie signalée'))
    if st.session_state.lecture:
        if i < len(d)-1:
            st.session_state.position += 1
        else:
            st.session_state.lecture = False
            st.rerun()

afficher_capteur()
st.subheader('Performance globale sur le test')
st.dataframe(pd.DataFrame([s['MLP'],s['lineaire']],index=['MLP','Linéaire']).round(3))
st.write('Verdict selon les critères proposés :',s['verdict'])
with st.expander('Comparaison de toutes les valeurs du test'):
    st.dataframe(d[['DateHeure',TARGET,'CO estime','Erreur']]); st.download_button('Exporter CSV',d.to_csv(index=False),'comparaison.csv')
with st.expander('Saisir manuellement les entrées'):
    r = d.iloc[min(st.session_state.position, len(d)-1)]
    vals={k:st.number_input(k,value=float(r[k]),key=k) for k in FEATURES}
    if st.button('Estimer le CO'):
        st.metric('CO estimé (mg/m³)',f"{predire(b,pd.DataFrame([vals]))[0]:.3f}")
        st.caption('Pas de valeur de référence disponible pour une saisie libre.')

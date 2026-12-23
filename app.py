
import streamlit as st

st.set_page_config(
    page_title="AMAK WORLD",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 AMAK WORLD")
st.subheader("Le réseau créé à Yaoundé pour le monde entier")

st.divider()

st.header("Bienvenue sur AMAK WORLD 👋")

nom = st.text_input("Quel est ton nom ?")

if nom:
    st.success(f"Bienvenue {nom} !")

st.subheader("Créer une publication")

publication = st.text_area("Que souhaites-tu partager avec le monde ?")

if st.button("Publier"):
    if publication.strip():
        st.write("👤", nom if nom else "Membre AMAK WORLD")
        st.info(publication)
    else:
        st.warning("Écris quelque chose avant de publier.")

st.divider()
st.caption("© 2026 AMAK WORLD - Tous droits réservés")

Code
Problèmes
Amak-world-
/
app.py 
dans
principal

Modifier

Aperçu
Mode d'indentation

Espaces
Taille du retrait

2
Mode de retour à la ligne

Pas de retour à la ligne
Editing app.py file contents
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35

import streamlit as st

st.set_page_config(
    page_title="AMAK WORLD",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 AMAK WORLD")
st.subheader("Le réseau créé à Yaoundé pour le monde entier")

st.markdown("---")

st.header("Bienvenue sur AMAK WORLD 👋")

nom = st.text_input("Quel est ton nom ?")

if nom:
    st.success(f"Bienvenue {nom} !")

st.subheader("Créer une publication")

publication = st.text_area("Que souhaites-tu partager avec le monde ?")

if st.button("Publier"):
    if publication.strip():
        st.write("👤", nom if nom else "Membre AMAK WORLD")
        st.info(publication)
    else:
        st.warning("Écris quelque chose avant de publier.")

st.markdown("---")
st.caption("© 2026 AMAK WORLD - Tous droits réservés")

Utilisez cette touche Control + Shift + mpour activer ou désactiver le focus. Vous pouvez également l'utiliser pour passer à l'élément interactif suivant sur la page.tabesctab

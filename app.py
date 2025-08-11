
import streamlit as st
import pandas as pd

# -----------------------------
# CONFIGURATION DE LA PAGE
# -----------------------------
st.set_page_config(page_title="Audit Société de Sécurité", layout="wide")

st.title("🔍 Plateforme d'Audit - Société de Sécurité")
st.markdown("Interface de test basée sur le **Livre VI du CSI** et la détection de travail dissimulé.")

# -----------------------------
# MENU PRINCIPAL
# -----------------------------
menu = st.sidebar.radio(
    "Navigation",
    ["🏠 Accueil",
     "📄 Documents légaux",
     "👥 Ressources Humaines",
     "🤝 Sous-traitance",
     "💰 Finance & Comptabilité",
     "📊 Synthèse Audit"]
)

# -----------------------------
# 1 - ACCUEIL
# -----------------------------
if menu == "🏠 Accueil":
    st.header("Bienvenue sur la plateforme d'audit")
    st.write("""
    Cette application permet d'importer les documents d'une société de sécurité privée et de détecter les manquements :
    - Validité et conformité réglementaire (Livre VI du CSI)
    - Travail dissimulé via sous-traitance
    - Incohérences entre factures, plannings, bulletins de paie et DPAE
    """)
    st.info("➡ Choisissez un onglet dans le menu à gauche pour commencer l'audit.")

# -----------------------------
# 2 - DOCUMENTS LÉGAUX
# -----------------------------
elif menu == "📄 Documents légaux":
    st.subheader("📄 Import des documents réglementaires")
    fichiers_legaux = st.file_uploader(
        "Importer : Agrément dirigeant, Autorisation d'exercer, Liasse fiscale, Attestation de vigilance URSSAF, Assurance pro, Mentions légales site internet",
        type=["pdf", "jpg", "png"],
        accept_multiple_files=True
    )
    if fichiers_legaux:
        st.success(f"{len(fichiers_legaux)} documents importés.")
        st.write("📌 Ces documents seront analysés pour détecter les manquements réglementaires.")

# -----------------------------
# 3 - RESSOURCES HUMAINES
# -----------------------------
elif menu == "👥 Ressources Humaines":
    st.subheader("👥 Vérification RH")
    fichiers_rh = st.file_uploader(
        "Importer : Registre unique du personnel, Cartes professionnelles CNAPS, DPAE, Bulletins de paie, Plannings",
        type=["pdf", "csv", "xlsx"],
        accept_multiple_files=True
    )
    if fichiers_rh:
        st.success(f"{len(fichiers_rh)} documents RH importés.")
        st.write("📌 Analyse prévue : validité cartes CNAPS, déclarations tardives, incohérences heures payées vs plannings.")

# -----------------------------
# 4 - SOUS-TRAITANCE
# -----------------------------
elif menu == "🤝 Sous-traitance":
    st.subheader("🤝 Contrôle sous-traitance")
    fichiers_st = st.file_uploader(
        "Importer : Liste sous-traitants, contrats, attestations URSSAF sous-traitants, factures de sous-traitants",
        type=["pdf", "csv", "xlsx"],
        accept_multiple_files=True
    )
    if fichiers_st:
        st.success(f"{len(fichiers_st)} documents sous-traitance importés.")
        st.write("📌 Analyse prévue : concordance factures / contrats, vigilance URSSAF, heures facturées vs plannings.")

# -----------------------------
# 5 - FINANCE
# -----------------------------
elif menu == "💰 Finance & Comptabilité":
    st.subheader("💰 Analyse financière")
    fichiers_finance = st.file_uploader(
        "Importer : Grand livre, relevés bancaires 6 mois, factures clients, DSN",
        type=["pdf", "csv", "xlsx"],
        accept_multiple_files=True
    )
    if fichiers_finance:
        st.success(f"{len(fichiers_finance)} documents financiers importés.")
        st.write("📌 Analyse prévue : heures facturées vs heures payées, masse salariale, CA par client.")

# -----------------------------
# 6 - SYNTHÈSE AUDIT
# -----------------------------
elif menu == "📊 Synthèse Audit":
    st.subheader("📊 Résultats préliminaires")
    st.warning("🔄 L'analyse automatique sera implémentée dans la prochaine version avec IA.")
    st.write("""
    Résumé attendu :
    - Documents manquants ou expirés
    - Incohérences RH
    - Anomalies sous-traitance
    - Risques financiers / travail dissimulé
    """)

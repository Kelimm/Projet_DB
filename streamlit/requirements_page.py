import requests
import streamlit as st

BASE_URL = "http://127.0.0.1:5000"


def get_request(url):
    try:
        res = requests.get(url)
        if res.status_code == 200:
            data = res.json()
            if data:
                if isinstance(data, dict):
                    st.json(data)
                else:
                    st.dataframe(data, use_container_width=True)
            else:
                st.info("Aucune donnée pour le moment.")
        else:
            st.error("Erreur lors de la récupération des données")
    except Exception as e:
        st.error(f"Erreur connexion API : {str(e)}")


def requirements():
    st.header("Gestion des exigences (CRUD & Requêtes)")

    sub_menu = st.tabs(
        [
            "CRUD (Q1)",
            "Ajouter une exigence",
            "Tests par exigence (Q2)",
            "Nombre de tests par exigence (Q3)",
            "Détail des tests passés (Q4)",
            "État de validation global (Q5)",
            "Exigences > 3 tests (Q8)",
            "Exigences sans échec (Q15)",
            "Exigences triées par tests OK (Q16)",
            "Exigences triées par date (Q21)",
            "Classement global (Q22)",
        ]
    )

    with sub_menu[0]:
        st.subheader("Gestion CRUD")
        try:
            res = requests.get(f"{BASE_URL}/requirements")
            if res.status_code == 200:
                data = res.json()
                if data:
                    st.dataframe(data, use_container_width=True)
                    with st.expander("Gérer une exigence selon son ID"):
                        req_id_input = st.number_input(
                            "ID", min_value=1, step=1, key="crud_id"
                        )

                        col1, col2 = st.columns(2)

                        if col1.button("Rechercher (GET)"):
                            r = requests.get(
                                f"{BASE_URL}/requirements/{req_id_input}"
                            )
                            if r.status_code == 200:
                                st.json(r.json())
                            else:
                                st.error("Exigence introuvable")

                        if col2.button("Supprimer (DELETE)"):
                            r = requests.delete(
                                f"{BASE_URL}/requirements/{req_id_input}"
                            )
                            if r.status_code == 200:
                                st.success("Exigence supprimée avec succès")
                                st.rerun()
                            else:
                                st.error("Exigence introuvable")
                    st.markdown("---")
                                            
                    with st.form("form_update_requirement"):
                        st.write("Modifier l'exigence (PUT)")
                        new_name = st.text_input("Nouveau nom de l'exigence")
                        new_desc = st.text_area("Nouvelle description")
                        submit_update = st.form_submit_button("Mettre à jour")

                        if submit_update:
                            if new_name and new_desc:
                                payload = {
                                    "requirement_name": new_name,
                                    "requirement_description": new_desc,
                                }
                                r_put = requests.put(
                                    f"{BASE_URL}/requirements/{req_id_input}",
                                    json=payload,
                                )
                                if r_put.status_code == 200:
                                    st.success("Exigence mise à jour avec succès !")
                                    st.rerun()
                                else:
                                    st.error(
                                        f"Erreur : {r_put.json().get('error', 'Inconnue')}"
                                    )
                            else:
                                st.warning("Veuillez remplir tous les champs pour la mise à jour.")
                else:
                    st.info("Aucune exigence.")
            else:
                st.error("Erreur lors de la récupération des exigences")
        except Exception as e:
            st.error(f"Erreur connexion API : {str(e)}")

    with sub_menu[1]:
        st.subheader("Créer une nouvelle exigence")
        with st.form("form_create_req"):
            name = st.text_input("Nom de l'exigence")
            desc = st.text_area("Description")
            submit_btn = st.form_submit_button("Valider")
            if submit_btn:
                if name and desc:
                    payload = {
                        "requirement_name": name,
                        "requirement_description": desc,
                    }
                    try:
                        res = requests.post(
                            f"{BASE_URL}/requirements", json=payload
                        )
                        if res.status_code == 201:
                            st.success(
                                f"Exigence '{res.json().get('requirement_name')}' créée avec succès ! (ID: {res.json().get('id_requirement')})"
                            )
                        else:
                            st.error(f"Erreur : {res.json().get('error')}")
                    except Exception as e:
                        st.error(f"Erreur connexion API : {str(e)}")
                else:
                    st.warning("Veuillez remplir tous les champs")

    with sub_menu[2]:
        st.subheader("Test couvrant une exigence (Q2)")
        req_id = st.number_input("ID", min_value=1, step=1, key="q2_id")
        if st.button("Afficher les tests"):
            get_request(f"{BASE_URL}/requirements/{req_id}/tests")

    with sub_menu[3]:
        st.subheader("Nombre de tests par exigence (Q3)")
        get_request(f"{BASE_URL}/requirements/tests-count")

    with sub_menu[4]:
        st.subheader("Détails des tests passés (Q4)")
        get_request(f"{BASE_URL}/requirements/passed-tests")


    with sub_menu[5]:
        st.subheader("Etat des exigences (Q5)")
        get_request(f"{BASE_URL}/requirements/state")

    
    with sub_menu[6]:
        st.subheader("Nombre d'exigences couvertes par plus de 3 tests (Q8)")
        get_request(f"{BASE_URL}/requirements/nb-test-more-than-3")

    with sub_menu[7]:
        st.subheader("Exigences n'ayant jamais eu de test en échec (Q15)")
        get_request(f"{BASE_URL}/requirements/no-fail")

    with sub_menu[8]:
        st.subheader("Exigences triées par nombre de tests OK (Q16)")
        get_request(f"{BASE_URL}/requirements/sorted-by-ok-tests")

    with sub_menu[9]:
        st.subheader(
            "Exigences triées par la date de leur dernier test passé (Q21)"
        )
        get_request(f"{BASE_URL}/requirements/sorted-by-last-test-date")

    with sub_menu[10]:
        st.subheader("Classement et synthèse globale des exigences (Q22)")
        get_request(f"{BASE_URL}/requirements/summary")
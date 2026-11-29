import requests
import json

BASE_URL = "http://127.0.0.1:5000/"

def test_crud(nom, url, payload_post, payload_put, target_id=None):
    """Teste les opérations CRUD (POST, PUT, GET par ID) pour une table donnée.

    Entrées :
        - nom (str) : Nom de la table/ressource (ex: "tests")
        - url (str) : Route de l'API correspondante (ex: "tests")
        - payload_post (dict) : Données JSON à envoyer pour la création (POST)
        - payload_put (dict) : Données JSON à envoyer pour la modification (PUT)
        - target_id (int, optional) : ID cible pour tester le PUT et le GET par ID
    """

    print(f"TEST CRUD : {nom} URL : {url}")
    # POST 
    try : 
        res = requests.post(f"{BASE_URL}{url}", json=payload_post)
        if res.status_code == 201:
            data = res.json()
            key = list(data.keys())[0]
            print(f"[POST] Succes '{key}: {data[key]}'")

        else :
            print(f"[POST] Echec status : {res.status_code}") 

    except Exception as e:
        print(f"[POST] Erreur : {str(e)}")
        
    # PUT
    try :
        res = requests.put(f"{BASE_URL}{url}/{target_id}", json=payload_put)
        if res.status_code == 200 :
            print(f"[PUT] Succes table {nom} id {target_id} modifié")
        else :
            print(f"[PUT] Echec status : {res.status_code}")
    except Exception as e:
        print(f"[PUT] Erreur : {str(e)}")

    # GET ID
    try :
        res = requests.get(f"{BASE_URL}{url}/{target_id}")
        if res.status_code == 200 :
            data = res.json()
            print(f"[GET ID] Succes")
            print(f"DATA :\n    {json.dumps(data, indent=4)}", )
        else :
            print(f"[GET ID] Echec status : {res.status_code}")
    except Exception as e:
        print(f"[GET ID] Erreur : {str(e)}")

    # GET 
    try :
        res = requests.get(f"{BASE_URL}{url}")
        if res.status_code == 200 :
            data = res.json()
            print(f"[GET] Succes")
            print(f"DATA :\n    {json.dumps(data, indent=4)}")
        else :
            print(f"[GET] Echec status : {res.status_code}")
    except Exception as e:
        print(f"[GET] Erreur : {str(e)}")

    # DELETE
    try :
        res = requests.delete(f"{BASE_URL}{url}/{target_id}")
        if res.status_code == 200 :
            print(f"[DELETE] Item {target_id} supprimé")
        else :
            print(f"[DELETE] Echec status : {res.status_code}")
    except Exception as e:
        print(f"[DELETE] Erreur : {str(e)}")

CONFIG_TESTS = {
    "tests": {
        "nom": "Test",
        "url": "tests",
        "post": {"test_name": "TST_AUTO", "test_description": "Desc", "initial_condition": "Init", "id_plan": 1},
        "put": {"test_name": "TST_MODIF", "test_description": "Desc Modif", "initial_condition": "Init Modif", "id_plan": 1},
        "id": 2
    },
    "requirements": {
        "nom": "Requirement",
        "url": "requirements",
        "post": {"requirement_name": "REQ-AUTO", "requirement_description": "Desc auto"},
        "put": {"requirement_name": "REQ-MODIF", "requirement_description": "Desc modif"},
        "id": 1
    },
    "testers": {
        "nom": "Tester",
        "url": "testers",
        "post": {"tester_name": "Testeur Auto"},
        "put": {"tester_name": "Testeur Modifie"},
        "id": 1
    },
    "plans": {
        "nom": "Plan",
        "url": "plans",
        "post": {"plan_name": "Plan Auto"},
        "put": {"plan_name": "Plan Modifie"},
        "id": 1
    },
    "campaigns": {
        "nom": "Campaign",
        "url": "campaigns",
        "post": {"campaign_name": "Campagne Auto", "software_version": "1.0", "start_at": "2026-12-01"},
        "put": {"campaign_name": "Campagne Modif", "software_version": "1.1", "start_at": "2026-12-01"},
        "id": 1
    },
    "test-sets": {
        "nom": "Test Set",
        "url": "test-sets",
        "post": {"type_test_set": "Functional", "id_campaign": 1},
        "put": {"type_test_set": "Non_regression", "id_campaign": 1},
        "id": 1
    }
}


if __name__=="__main__":
    print(f"Tables disponibles : {', '.join(CONFIG_TESTS.keys())}")
    print(f"q pour quitté")
    table = ""
    while table != "q":
        table = input("Veuillez entrer une table:\n").lower()
        if table in CONFIG_TESTS:
            data = CONFIG_TESTS[table]
            test_crud(
                nom=data["nom"],
                url=data["url"],
                payload_post=data["post"],
                payload_put=data["put"],
                target_id=data["id"],
            )
        else :
            print(f"Erreur : la table {table} n'existe pas")
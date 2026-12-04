import requests
import json

BASE_URL = "http://127.0.0.1:5000/"

def test_crud(nom, url, payload_post, payload_put, payload_patch, target_id=None):
    """Teste les opérations CRUD (POST, PUT, GET par ID) pour une table donnée.

    Entrées :
        - nom (str) : Nom de la table/ressource (ex: "tests")
        - url (str) : Route de l'API correspondante (ex: "tests")
        - payload_post (dict) : Données JSON à envoyer pour la création (POST)
        - payload_put (dict) : Données JSON à envoyer pour la modification (PUT)
        - target_id (int, optional) : ID cible pour tester le PUT et le GET par ID (devenu obsolète)
    """

    print(f"TEST CRUD : {nom} URL : {url}")
    
    item_id = target_id
    # POST
    try :
        res = requests.post(f"{BASE_URL}{url}", json=payload_post)
        if res.status_code == 201:
            data = res.json()
            key = list(data.keys())[0]
            if target_id is None or isinstance(target_id, int):
                item_id = data[key]
            print(f"[POST] Succes '{key}: {data[key]}'")

        else :
            print(f"[POST] Echec status : {res.status_code}")

    except Exception as e:
        print(f"[POST] Erreur : {str(e)}")

    # PUT
    if payload_put:
        try :
            res = requests.put(f"{BASE_URL}{url}/{item_id}", json=payload_put)
            if res.status_code == 200 :
                print(f"[PUT] Succes table {nom} id {item_id} modifié")
            else :
                print(f"[PUT] Echec status : {res.status_code}")
        except Exception as e:
            print(f"[PUT] Erreur : {str(e)}")

    # GET ID
    try :
        res = requests.get(f"{BASE_URL}{url}/{item_id}")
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
    
    # PATCH 
    if payload_patch :
        try :
            res = requests.patch(f"{BASE_URL}{url}/{item_id}", json=payload_patch)
            if res.status_code == 200 :
                print(f"[PATCH] Succes table {nom} id {item_id} modifié")
            else :
                print(f"[PATCH] Echec status : {res.status_code}")
        except Exception as e:
            print(f"[PATCH] Erreur : {str(e)}")

    # DELETE
    try :
        res = requests.delete(f"{BASE_URL}{url}/{item_id}")
        if res.status_code == 200 :
            print(f"[DELETE] Item {item_id} supprimé")
        else :
            print(f"[DELETE] Echec status : {res.status_code}")
    except Exception as e:
        print(f"[DELETE] Erreur : {str(e)}")
    

CONFIG_TESTS = {
    "test": {
        "nom": "Test",
        "url": "tests",
        "post": {"test_name": "TST_AUTO", "test_description": "Desc", "condition_init": "Init", "id_plan": 1},
        "put": {"test_name": "TST_MODIF", "test_description": "Desc Modif", "condition_init": "Init Modif", "id_plan": 1},
        "patch": {"test_name": "TST_PATCHE"},
        "id": 2
    },
    "requirement": {
        "nom": "Requirement",
        "url": "requirements",
        "post": {"requirement_name": "REQ-AUTO", "requirement_description": "Desc auto"},
        "put": {"requirement_name": "REQ-MODIF", "requirement_description": "Desc modif"},
        "patch": {"requirement_name": "REQ-PATCHE"},
        "id": 1
    },
    "tester": {
        "nom": "Tester",
        "url": "testers",
        "post": {"tester_name": "Testeur Auto"},
        "put": {"tester_name": "Testeur Modifie"},
        "patch": {"tester_name": "Testeur Patche"},
        "id": 1
    },
    "plan": {
        "nom": "Plan",
        "url": "plans",
        "post": {"plan_name": "Plan Auto"},
        "put": {"plan_name": "Plan Modifie"},
        "patch": {"plan_name": "Plan Patche"},
        "id": 1
    },
    "campaign": {
        "nom": "Campaign",
        "url": "campaigns",
        "post": {"campaign_name": "Campagne Auto", "software_version": "1.0", "start_at": "2026-12-01"},
        "put": {"campaign_name": "Campagne Modif", "software_version": "1.1", "start_at": "2026-12-01"},
        "patch": {"campaign_name": "Campagne Patchee"},
        "id": 1
    },
    "test-set": {
        "nom": "Test Set",
        "url": "test-sets",
        "post": {"type_test_set": "Functional", "id_campaign": 1},
        "put": {"type_test_set": "Non_regression", "id_campaign": 1},
        "patch": {"type_test_set": "Functional"},
        "id": 1
    },
    "requirement-test": {
        "nom": "Requirement_test",
        "url": "requirement-tests",
        "post": {"id_test": 4, "id_requirement": 3},
        "put": None,
        "patch": None,
        "id": "4/3"
    }
}

if __name__=="__main__":
    print(f"q pour quitté")
    table = ""

    while table != "q":
        print(f"Tables disponibles : {', '.join(CONFIG_TESTS.keys())}")
        table = input("Veuillez entrer une table:\n").lower()
        if table in CONFIG_TESTS:
            data = CONFIG_TESTS[table]
            test_crud(
                nom=data["nom"],
                url=data["url"],
                payload_post=data["post"],
                payload_put=data["put"],
                payload_patch=data["patch"],
                target_id=data["id"],
            )
            print("Delete peut changer les resultats d'une ou plusieurs requetes demandé.\n")

        elif table == "q":
            break

        else :
            print(f"Erreur : la table {table} n'existe pas")
















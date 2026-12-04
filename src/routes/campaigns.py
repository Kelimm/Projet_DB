from flask import Blueprint, jsonify, request
from psycopg2 import DatabaseError
from data_base import get_db_connection

campaigns_bp = Blueprint("campaigns", __name__)

# --------------------------------------------------------------------------------------------
# REQUETES CRUD POUR CAMPAIGN :

# POST (CREATE)
@campaigns_bp.route('/campaigns', methods=['POST'])
def create_campaign():
    """
    CREATE (POST) pour la table campaign
    """
    data = request.get_json()

    if not data or "campaign_name" not in data or "software_version" not in data or "start_at" not in data:
        return jsonify({"error": "Missing data (campaign_name, software_version and start_at are required)"}), 400

    campaign_name = data.get("campaign_name")
    software_version = data.get("software_version")
    start_at = data.get("start_at")
    end_at = data.get("end_at")  # Peut être None (NULL en base)

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            INSERT INTO campaign (campaign_name, software_version, start_at, end_at)
            VALUES (%s, %s, %s, %s)
            RETURNING id_campaign, campaign_name, software_version, start_at, end_at;
            """,
            (campaign_name, software_version, start_at, end_at)
        )

        new_row = cur.fetchone()
        conn.commit()

        new_campaign = {
            "id_campaign": new_row[0],
            "campaign_name": new_row[1],
            "software_version": new_row[2],
            "start_at": str(new_row[3]),
            "end_at": str(new_row[4]) if new_row[4] else None,
        }

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(new_campaign), 201


# GET ALL
@campaigns_bp.route('/campaigns', methods=['GET'])
def get_all_campaigns():
    """
    Renvoie toutes les campagnes
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            "SELECT id_campaign, campaign_name, software_version, start_at, end_at FROM campaign;"
        )
        res = cur.fetchall()

        campaigns = []
        for r in res:
            campaigns.append({
                "id_campaign": r[0],
                "campaign_name": r[1],
                "software_version": r[2],
                "start_at": str(r[3]),
                "end_at": str(r[4]) if r[4] else None,
            })

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(campaigns), 200


# GET (by_id)
@campaigns_bp.route("/campaigns/<int:id_c>", methods=['GET'])
def campaign_by_id(id_c):
    """
    Renvoie tout pour la campagne d'id = id_c
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT id_campaign, campaign_name, software_version, start_at, end_at
            FROM campaign
            WHERE id_campaign = %s;
            """,
            (id_c,)
        )

        res = cur.fetchone()

        if not res:
            return jsonify({"error": "Campaign not found"}), 404

        campaign = {
            "id_campaign": res[0],
            "campaign_name": res[1],
            "software_version": res[2],
            "start_at": str(res[3]),
            "end_at": str(res[4]) if res[4] else None,
        }

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(campaign), 200


# UPDATE (PUT)
@campaigns_bp.route('/campaigns/<int:id_c>', methods=['PUT'])
def update_campaign(id_c):
    """
    UPDATE (PUT) pour la table campaign
    """
    data = request.get_json()

    if not data or "campaign_name" not in data or "software_version" not in data or "start_at" not in data:
        return jsonify({"error": "Missing data (campaign_name, software_version and start_at are required)"}), 400

    campaign_name = data.get("campaign_name")
    software_version = data.get("software_version")
    start_at = data.get("start_at")
    end_at = data.get("end_at")

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            UPDATE campaign
            SET campaign_name = %s, software_version = %s, start_at = %s, end_at = %s
            WHERE id_campaign = %s
            RETURNING id_campaign, campaign_name, software_version, start_at, end_at;
            """,
            (campaign_name, software_version, start_at, end_at, id_c)
        )

        updated_row = cur.fetchone()

        if not updated_row:
            return jsonify({"error": "Campaign not found"}), 404

        conn.commit()

        updated_campaign = {
            "id_campaign": updated_row[0],
            "campaign_name": updated_row[1],
            "software_version": updated_row[2],
            "start_at": str(updated_row[3]),
            "end_at": str(updated_row[4]) if updated_row[4] else None,
        }

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(updated_campaign), 200

#PATCH
@campaigns_bp.route("/campaigns/<int:id_c>",methods=["PATCH"])
def patch_campaign(id_c):
    """
    PATCH
    """
    data = request.get_json()
    conn = get_db_connection()
    cur = conn.cursor()
    try:
        for key, item in data.items():
            cur.execute(
            f"""
            UPDATE Campaign
                SET {key}  = %s
                WHERE id_campaign = %s;
            """,
            (item, id_c)
            )
            conn.commit()

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify("reussi"), 200

# DELETE
@campaigns_bp.route("/campaigns/<int:id_c>", methods=["DELETE"])
def delete_campaign(id_c):
    """
    DELETE pour la table campaign
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            DELETE FROM campaign
            WHERE id_campaign = %s
            RETURNING id_campaign;
            """,
            (id_c,)
        )

        deleted_row = cur.fetchone()

        if not deleted_row:
            return jsonify({"error": "Campaign not found"}), 404

        conn.commit()

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify({"message": f"Campaign {id_c} deleted successfully"}), 200

#--------------------------------------------------------------------------------------------
@campaigns_bp.route("/requests/<int:id_c>/6", methods=['GET'])
@campaigns_bp.route("/campaigns/<int:id_c>/stages-failed", methods=['GET'])
def campaign_failed_stages(id_c):
    """
    REQUETE QUESTION 6
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
            SELECT sp.id_stage_passage, s.stage_name, sp.state_stage, sp.commentary
            FROM stage_passage sp
            JOIN test_passage tp ON sp.id_test_passage = tp.id_test_passage
            JOIN test_set ts ON tp.id_test_set = ts.id_test_set
            JOIN stage s ON sp.id_stage = s.id_stage
            WHERE ts.id_campaign = %s
            AND sp.state_stage = 'KO';
            """, (id_c,))
        res = cur.fetchall()

        campaign_failed_stages = []
        for r in res:
            campaign_failed_stages.append({
                "id_stage_passage": r[0],
                "stage_name": r[1],
                "state_stage": r[2],
                "commentary": r[3]
            })

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(campaign_failed_stages), 200

@campaigns_bp.route("/requests/<int:id_c>/10", methods=['GET'])
@campaigns_bp.route("/campaigns/nr/<int:id_c>", methods=['GET'])
def campaigns_non_regression_tests(id_c):
    """
    REQUETE QUESTION 10
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
        SELECT id_test,
            test_state,
            test_passage_at
        FROM test_passage
        WHERE id_test_set IN (SELECT id_test_set
                      FROM test_set
                      WHERE id_campaign = %s
                      AND type_test_set = 'Non_regression');

            """, (id_c,))
        
        test_non_r = cur.fetchall()
        list_nr = []
        for r in test_non_r:
            list_nr.append(
                {
                    "id_test": r[0],
                    "test_state": r[1],
                    "test_passage_at": str(r[2]) if r[2] else None,
                }
            )

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(list_nr), 200

@campaigns_bp.route("/requests/<int:id_c>/12", methods=['GET'])
@campaigns_bp.route("/campaigns/<int:id_c>/count-tester", methods=['GET'])
def campaigns_count_tester(id_c):
    """
    QUESTION 12
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
        SELECT count(DISTINCT tp.id_tester) as nombre_de_tester_ayant_participe
        FROM test_passage tp
        JOIN test_set ts ON ts.id_test_set = tp.id_test_set
        WHERE ts.id_campaign = %s;
        """, (id_c,))
        res = cur.fetchone()[0]

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500
        
    finally:
        cur.close()
        conn.close()

    return jsonify({"nombre_de_tester_participant":res}), 200

@campaigns_bp.route("/requests/<int:id_c>/9", methods=['GET'])
@campaigns_bp.route("/campaigns/<int:id_c>/test-books", methods=['GET'])
def campaign_test_book(id_c):
    """
    REQUETE QUESTION 9 : Afficher le cahier de test associé à une campagne
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
            SELECT c.id_campaign,
                   c.campaign_name,
                   ts.id_test_set,
                   ts.type_test_set,
                   t.id_test,
                   t.test_name,
                   t.test_description,
                   t.condition_init,
                   tp.id_test_passage,
                   tp.test_state,
                   tp.test_passage_at,
                   s.id_stage,
                   s.stage_name,
                   s.stage_description,
                   s.expectation,
                   sp.state_stage,
                   sp.commentary
            FROM Campaign AS c,
                 Test_set AS ts,
                 Test_passage AS tp,
                 Test AS t,
                 Stage AS s,
                 Stage_passage AS sp
            WHERE c.id_campaign = ts.id_campaign
              AND ts.id_test_set = tp.id_test_set
              AND tp.id_test = t.id_test
              AND t.id_test = s.id_test
              AND s.id_stage = sp.id_stage
              AND sp.id_test_passage = tp.id_test_passage
              AND c.id_campaign = %s;
            """, (id_c,))
        
        res = cur.fetchall()
        test_book = []
        for r in res:
            test_book.append(
                {
                    "id_campaign": r[0],
                    "campaign_name": r[1],
                    "id_test_set": r[2],
                    "type_test_set": r[3],
                    "id_test": r[4],
                    "test_name": r[5],
                    "test_description": r[6],
                    "initial_condition": r[7],
                    "id_test_passage": r[8],
                    "test_state": r[9],
                    "test_passage_at": str(r[10]) if r[10] else None,
                    "id_stage": r[11],
                    "stage_name": r[12],
                    "stage_description": r[13],
                    "expectation": r[14],
                    "state_stage": r[15],
                    "commentary": r[16],
                }
            )

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(test_book), 200

@campaigns_bp.route("/requests/14", methods=['GET'])
@campaigns_bp.route("/campaigns/info", methods=['GET'])
def campaigns_information():
    """
    QUESTION 14
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute("""

SELECT c.id_campaign, c.campaign_name, c.start_at, c.end_at, 
       ts.id_test_set, ts.type_test_set, 
       t.id_test, t.test_name, tp.test_state
FROM Campaign AS c, Test_set AS ts, Test_passage AS tp, Test AS t
WHERE c.id_campaign = ts.id_campaign
  AND ts.id_test_set = tp.id_test_set
  AND tp.id_test = t.id_test;
        """)
        res = cur.fetchall()
        info_list = []
        for r in res:
            info_list.append(
                {
                    "id_campaign": r[0],
                    "campaign_name": str(r[1]),
                    "start_at": str(r[2]),
                    "end_at": str(r[3]) if r[3] else None,
                    "id_test_set": r[4],
                    "type_test_set": r[5],
                    "id_test": r[6],
                    "test_name": r[7],
                    "test_state": r[8]
                }
            )
        
    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500
        
    finally:
        cur.close()
        conn.close()

    return jsonify(info_list), 200

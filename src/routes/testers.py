from flask import Blueprint, jsonify, request
from psycopg2 import DatabaseError
from data_base import get_db_connection

testers_bp = Blueprint("testers", __name__)

# --------------------------------------------------------------------------------------------
# REQUETES CRUD POUR TESTER :

# POST (CREATE)
@testers_bp.route('/testers', methods=['POST'])
def create_tester():
    """
    CREATE (POST) pour la table tester
    """
    data = request.get_json()

    if not data or "tester_name" not in data:
        return jsonify({"error": "Missing data (tester_name is required)"}), 400

    tester_name = data.get("tester_name")

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            INSERT INTO tester (tester_name)
            VALUES (%s)
            RETURNING id_tester, tester_name;
            """,
            (tester_name,)
        )

        new_row = cur.fetchone()
        conn.commit()

        new_tester = {
            "id_tester": new_row[0],
            "tester_name": new_row[1],
        }

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(new_tester), 201


# GET ALL
@testers_bp.route('/testers', methods=['GET'])
def get_all_testers():
    """
    Renvoie tous les testeurs
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute("SELECT id_tester, tester_name FROM tester;")
        res = cur.fetchall()

        testers = []
        for r in res:
            testers.append({
                "id_tester": r[0],
                "tester_name": r[1],
            })

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(testers), 200


# GET (by_id)
@testers_bp.route("/testers/<int:id_tester>", methods=['GET'])
def tester_by_id(id_tester):
    """
    Renvoie tout pour le testeur d'id = id_tester
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT id_tester, tester_name
            FROM tester
            WHERE id_tester = %s;
            """,
            (id_tester,)
        )

        res = cur.fetchone()

        if not res:
            return jsonify({"error": "Tester not found"}), 404

        tester = {
            "id_tester": res[0],
            "tester_name": res[1],
        }

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(tester), 200


# UPDATE (PUT)
@testers_bp.route('/testers/<int:id_tester>', methods=['PUT'])
def update_tester(id_tester):
    """
    UPDATE (PUT) pour la table tester
    """
    data = request.get_json()

    if not data or "tester_name" not in data:
        return jsonify({"error": "Missing data (tester_name is required)"}), 400

    tester_name = data.get("tester_name")

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            UPDATE tester
            SET tester_name = %s
            WHERE id_tester = %s
            RETURNING id_tester, tester_name;
            """,
            (tester_name, id_tester)
        )

        updated_row = cur.fetchone()

        if not updated_row:
            return jsonify({"error": "Tester not found"}), 404

        conn.commit()

        updated_tester = {
            "id_tester": updated_row[0],
            "tester_name": updated_row[1],
        }

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(updated_tester), 200

#PATCH
@testers_bp.route("/testers/<int:id_t>",methods=["PATCH"])
def patch_testers(id_t):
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
            UPDATE Tester
                SET {key}  = %s
                WHERE id_tester = %s;
            """,
            (item, id_t)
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
@testers_bp.route("/testers/<int:id_tester>", methods=["DELETE"])
def delete_tester(id_tester):
    """
    DELETE pour la table tester
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            DELETE FROM tester
            WHERE id_tester = %s
            RETURNING id_tester;
            """,
            (id_tester,)
        )

        deleted_row = cur.fetchone()

        if not deleted_row:
            return jsonify({"error": "Tester not found"}), 404

        conn.commit()

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify({"message": f"Tester {id_tester} deleted successfully"}), 200

#--------------------------------------------------------------------------------------------------

@testers_bp.route("/requests/13", methods=['GET'])
@testers_bp.route("/testers/tests-count", methods=['GET'])
def testers_tests_count():
    """
    QUESTION 13
    """
 
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
        SELECT tp.id_tester, t.tester_name, count(id_test) as number_of_tests_performed
        FROM test_passage tp
        JOIN tester t ON t.id_tester = tp.id_tester

        GROUP BY tp.id_tester, t.tester_name
        """)
        res = cur.fetchall()

        tester_list = []
        for r  in res:
            tester_list.append({
                "id_tester": r[0],
                "tester_name": r[1],
                "number_of_tests_performed": r[2]
            })
        
    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500
        
    finally:
        cur.close()
        conn.close()

    return jsonify(tester_list), 200

@testers_bp.route("/requests/18", methods=['GET'])
@testers_bp.route("/testers/never-failed", methods=["GET"])
def tester_never_fail():
    """
    REQUETE QUESTION 18 : Testeurs n'ayant jamais eu de test en échec ('KO')
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
            SELECT DISTINCT te.*
            FROM Tester AS te
            LEFT JOIN Test_passage AS tp
                   ON te.id_tester = tp.id_tester
                  AND tp.test_state = 'KO'
            WHERE tp.id_test_passage IS NULL;
        """)

        res = cur.fetchall()
        no_fail = [] 

        for r in res:
            no_fail.append({
                "id_tester": r[0],
                "tester_name": r[1]
                })
    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(no_fail), 200

@testers_bp.route("/requests/19", methods=['GET'])
@testers_bp.route("/testers/above-average-tests", methods=['GET'])
def get_testers_above_average_tests():
    """
    QUESTION 19
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
                SELECT t.id_tester, t.tester_name, count(id_test) as number_of_tests_performed
                FROM test_passage tp
                JOIN tester t ON t.id_tester = tp.id_tester
                GROUP BY t.id_tester, t.tester_name
                HAVING count(id_test) > (
                    SELECT AVG(number_of_tests_performed) as average
                    FROM (
                    SELECT tp.id_tester, t.tester_name, count(id_test) as number_of_tests_performed
                    FROM test_passage tp
                    JOIN tester t ON t.id_tester = tp.id_tester
                    GROUP BY tp.id_tester, t.tester_name
                    ) 
                );
                """
        )

        res = cur.fetchall()

        list_testers = []

        for r in res:
            list_testers.append({
                "id_tester": r[0],
                "tester_name": r[1],
                "number_of_tests_performed": r[2]
            })

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(list_testers), 200

    

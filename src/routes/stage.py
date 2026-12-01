from flask import Blueprint, jsonify, request
from psycopg2 import DatabaseError
from data_base import get_db_connection

stages_bp = Blueprint("stages", __name__)

# --------------------------------------------------------------------------------------------
# REQUETES CRUD POUR STAGE :

# POST (CREATE)
@stages_bp.route('/stages', methods=['POST'])
def create_stage():
    """
    CREATE (POST) pour la table stage
    """
    data = request.get_json()

    if not data or "stage_name" not in data or "expectation" not in data or "id_test" not in data:
        return jsonify({"error": "Missing data (stage_name, expectation and id_test are required)"}), 400

    stage_name = data.get("stage_name")
    stage_desc = data.get("stage_description")
    expectation = data.get("expectation")
    id_test = data.get("id_test")

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            INSERT INTO stage (stage_name, stage_description, expectation, id_test)
            VALUES (%s, %s, %s, %s)
            RETURNING id_stage, stage_name, stage_description, expectation, id_test;
            """,
            (stage_name, stage_desc, expectation, id_test)
        )

        new_row = cur.fetchone()
        conn.commit()

        new_stage = {
            "id_stage": new_row[0],
            "stage_name": new_row[1],
            "stage_description": new_row[2],
            "expectation": new_row[3],
            "id_test": new_row[4],
        }

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(new_stage), 201


# GET ALL
@stages_bp.route('/stages', methods=['GET'])
def get_all_stages():
    """
    Renvoie toutes les étapes (stage)
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            "SELECT id_stage, stage_name, stage_description, expectation, id_test FROM stage;"
        )
        res = cur.fetchall()

        stages = []
        for r in res:
            stages.append({
                "id_stage": r[0],
                "stage_name": r[1],
                "stage_description": r[2],
                "expectation": r[3],
                "id_test": r[4],
            })

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(stages), 200


# GET (by_id)
@stages_bp.route("/stages/<int:id_s>", methods=['GET'])
def stage_by_id(id_s):
    """
    Renvoie tout pour l'étape d'id = id_s
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT id_stage, stage_name, stage_description, expectation, id_test
            FROM stage
            WHERE id_stage = %s;
            """,
            (id_s,)
        )

        res = cur.fetchone()

        if not res:
            return jsonify({"error": "Stage not found"}), 404

        stage = {
            "id_stage": res[0],
            "stage_name": res[1],
            "stage_description": res[2],
            "expectation": res[3],
            "id_test": res[4],
        }

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(stage), 200


# UPDATE (PUT)
@stages_bp.route('/stages/<int:id_s>', methods=['PUT'])
def update_stage(id_s):
    """
    UPDATE (PUT) pour la table stage
    """
    data = request.get_json()

    if not data or "stage_name" not in data or "expectation" not in data or "id_test" not in data:
        return jsonify({"error": "Missing data (stage_name, expectation and id_test are required)"}), 400

    stage_name = data.get("stage_name")
    stage_desc = data.get("stage_description")
    expectation = data.get("expectation")
    id_test = data.get("id_test")

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            UPDATE stage
            SET stage_name = %s, stage_description = %s, expectation = %s, id_test = %s
            WHERE id_stage = %s
            RETURNING id_stage, stage_name, stage_description, expectation, id_test;
            """,
            (stage_name, stage_desc, expectation, id_test, id_s)
        )

        updated_row = cur.fetchone()

        if not updated_row:
            return jsonify({"error": "Stage not found"}), 404

        conn.commit()

        updated_stage = {
            "id_stage": updated_row[0],
            "stage_name": updated_row[1],
            "stage_description": updated_row[2],
            "expectation": updated_row[3],
            "id_test": updated_row[4],
        }

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(updated_stage), 200

#PATCH
@stages_bp.route("/stages/<int:id_s>",methods=["PATCH"])
def patch_stage(id_s):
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
            UPDATE Stage
                SET {key}  = %s
                WHERE id_stage = %s;
            """,
            (item, id_s)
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
@stages_bp.route("/stages/<int:id_s>", methods=["DELETE"])
def delete_stage(id_s):
    """
    DELETE pour la table stage
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            DELETE FROM stage
            WHERE id_stage = %s
            RETURNING id_stage;
            """,
            (id_s,)
        )

        deleted_row = cur.fetchone()

        if not deleted_row:
            return jsonify({"error": "Stage not found"}), 404

        conn.commit()

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify({"message": f"Stage {id_s} deleted successfully"}), 200

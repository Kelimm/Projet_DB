from flask import Blueprint, jsonify, request
from psycopg2 import DatabaseError
from data_base import get_db_connection

stage_passages_bp = Blueprint("stage_passages", __name__)

# --------------------------------------------------------------------------------------------
# REQUETES CRUD POUR STAGE_PASSAGE :

# POST (CREATE)
@stage_passages_bp.route('/stage-passages', methods=['POST'])
def create_stage_passage():
    """
    CREATE (POST) pour la table stage_passage
    """
    data = request.get_json()

    if not data or "id_stage" not in data or "id_test_passage" not in data:
        return jsonify({"error": "Missing data (id_stage and id_test_passage are required)"}), 400

    state_stage = data.get("state_stage", "WAITING")
    commentary = data.get("commentary")
    id_stage = data.get("id_stage")
    id_test_passage = data.get("id_test_passage")

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            INSERT INTO stage_passage (state_stage, commentary, id_stage, id_test_passage)
            VALUES (%s, %s, %s, %s)
            RETURNING id_stage_passage, state_stage, commentary, id_stage, id_test_passage;
            """,
            (state_stage, commentary, id_stage, id_test_passage)
        )

        new_row = cur.fetchone()
        conn.commit()

        new_stage_passage = {
            "id_stage_passage": new_row[0],
            "state_stage": new_row[1],
            "commentary": new_row[2],
            "id_stage": new_row[3],
            "id_test_passage": new_row[4],
        }

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(new_stage_passage), 201


# GET ALL
@stage_passages_bp.route('/stage-passages', methods=['GET'])
def get_all_stage_passages():
    """
    Renvoie tous les passages d'étapes (stage_passage)
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT id_stage_passage, state_stage, commentary, id_stage, id_test_passage
            FROM stage_passage;
            """
        )
        res = cur.fetchall()

        stage_passages = []
        for r in res:
            stage_passages.append({
                "id_stage_passage": r[0],
                "state_stage": r[1],
                "commentary": r[2],
                "id_stage": r[3],
                "id_test_passage": r[4],
            })

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(stage_passages), 200


# GET (by_id)
@stage_passages_bp.route("/stage-passages/<int:id_sp>", methods=['GET'])
def stage_passage_by_id(id_sp):
    """
    Renvoie tout pour le passage d'étape d'id = id_sp
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            SELECT id_stage_passage, state_stage, commentary, id_stage, id_test_passage
            FROM stage_passage
            WHERE id_stage_passage = %s;
            """,
            (id_sp,)
        )

        res = cur.fetchone()

        if not res:
            return jsonify({"error": "Stage passage not found"}), 404

        stage_passage = {
            "id_stage_passage": res[0],
            "state_stage": res[1],
            "commentary": res[2],
            "id_stage": res[3],
            "id_test_passage": res[4],
        }

    except DatabaseError as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(stage_passage), 200


# UPDATE (PUT)
@stage_passages_bp.route('/stage-passages/<int:id_sp>', methods=['PUT'])
def update_stage_passage(id_sp):
    """
    UPDATE (PUT) pour la table stage_passage
    """
    data = request.get_json()

    if not data or "state_stage" not in data or "id_stage" not in data or "id_test_passage" not in data:
        return jsonify({"error": "Missing data (state_stage, id_stage and id_test_passage are required)"}), 400

    state_stage = data.get("state_stage")
    commentary = data.get("commentary")
    id_stage = data.get("id_stage")
    id_test_passage = data.get("id_test_passage")

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            UPDATE stage_passage
            SET state_stage = %s, commentary = %s, id_stage = %s, id_test_passage = %s
            WHERE id_stage_passage = %s
            RETURNING id_stage_passage, state_stage, commentary, id_stage, id_test_passage;
            """,
            (state_stage, commentary, id_stage, id_test_passage, id_sp)
        )

        updated_row = cur.fetchone()

        if not updated_row:
            return jsonify({"error": "Stage passage not found"}), 404

        conn.commit()

        updated_stage_passage = {
            "id_stage_passage": updated_row[0],
            "state_stage": updated_row[1],
            "commentary": updated_row[2],
            "id_stage": updated_row[3],
            "id_test_passage": updated_row[4],
        }

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify(updated_stage_passage), 200

#PATCH
@stage_passages_bp.route("/stage-passage/<int:id_sp>",methods=["PATCH"])
def patch_passage_test(id_sp):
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
            UPDATE Stage_passage
                SET {key}  = %s
                WHERE id_stage_passage = %s;
            """,
            (item, id_sp)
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
@stage_passages_bp.route("/stage-passages/<int:id_sp>", methods=["DELETE"])
def delete_stage_passage(id_sp):
    """
    DELETE pour la table stage_passage
    """
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            DELETE FROM stage_passage
            WHERE id_stage_passage = %s
            RETURNING id_stage_passage;
            """,
            (id_sp,)
        )

        deleted_row = cur.fetchone()

        if not deleted_row:
            return jsonify({"error": "Stage passage not found"}), 404

        conn.commit()

    except DatabaseError as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

    return jsonify({"message": f"Stage passage {id_sp} deleted successfully"}), 200

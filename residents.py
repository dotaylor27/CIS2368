from flask import Blueprint, request, jsonify
from db import get_db_connection

resident_bp = Blueprint('resident_bp', __name__)

@resident_bp.route('/residents', methods=['GET'])
def get_residents():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT * FROM resident')
    residents = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(residents)

@resident_bp.route('/residents', methods=['POST'])
def add_resident():
    data = request.get_json()
    required_fields = ['firstname', 'lastname', 'age', 'room']
    if not data or not all(field in data for field in required_fields):
        return jsonify({'message': 'firstname, lastname, age, and room are required'}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO resident (firstname, lastname, age, room) VALUES (%s, %s, %s, %s)',
        (data['firstname'], data['lastname'], data['age'], data['room'])
    )
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({'message': 'Resident added'}), 201

@resident_bp.route('/residents/<int:id>', methods=['PUT'])
def update_resident(id):
    data = request.get_json()
    required_fields = ['firstname', 'lastname', 'age', 'room']
    if not data or not all(field in data for field in required_fields):
        return jsonify({'message': 'firstname, lastname, age, and room are required'}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'UPDATE resident SET firstname=%s, lastname=%s, age=%s, room=%s WHERE id=%s',
        (data['firstname'], data['lastname'], data['age'], data['room'], id)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({'message': 'Resident updated'})

@resident_bp.route('/residents/<int:id>', methods=['DELETE'])
def delete_resident(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM resident WHERE id=%s', (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({'message': 'Resident deleted'})
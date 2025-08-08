from flask import Blueprint, request, jsonify
from db import get_db_connection

room_bp = Blueprint('room_bp', __name__)

@room_bp.route('/rooms', methods=['GET'])
def get_rooms():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT * FROM room')
    rooms = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(rooms)

@room_bp.route('/rooms', methods=['POST'])
def add_room():
    data = request.get_json()
    required_fields = ['capacity', 'number', 'floor']
    if not data or not all(field in data for field in required_fields):
        return jsonify({'message': 'capacity, number, and floor are required'}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO room (capacity, number, floor) VALUES (%s, %s, %s)',
        (data['capacity'], data['number'], data['floor'])
    )
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({'message': 'Room added'}), 201

@room_bp.route('/rooms/<int:id>', methods=['PUT'])
def update_room(id):
    data = request.get_json()
    required_fields = ['capacity', 'number', 'floor']
    if not data or not all(field in data for field in required_fields):
        return jsonify({'message': 'capacity, number, and floor are required'}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'UPDATE room SET capacity=%s, number=%s, floor=%s WHERE id=%s',
        (data['capacity'], data['number'], data['floor'], id)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({'message': 'Room updated'})

@room_bp.route('/rooms/<int:id>', methods=['DELETE'])
def delete_room(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM room WHERE id=%s', (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({'message': 'Room deleted'})
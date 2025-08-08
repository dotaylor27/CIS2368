from flask import Blueprint, request, jsonify
from db import get_db_connection

floor_bp = Blueprint('floor_bp', __name__)

@floor_bp.route('/floors', methods=['GET'])
def get_floors():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT * FROM floor')
    floors = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(floors)

@floor_bp.route('/floors', methods=['POST'])
def add_floor():
    data = request.get_json()
    if not data or 'number' not in data:
        return jsonify({'message': 'Number is required'}), 400
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO floor (number) VALUES (%s)', (data['number'],))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({'message': 'Floor added'}), 201

@floor_bp.route('/floors/<int:id>', methods=['PUT'])
def update_floor(id):
    data = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('UPDATE floor SET level = %s, name = %s WHERE id = %s', (data['level'], data['name'], id))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Floor updated'})

@floor_bp.route('/floors/<int:id>', methods=['DELETE'])
def delete_floor(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM floor WHERE id = %s', (id,))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Floor deleted'})
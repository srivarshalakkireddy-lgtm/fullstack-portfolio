"""
Portfolio Backend API
Flask application with MongoDB for managing projects, clients, contacts, and newsletters
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_pymongo import PyMongo
from bson.objectid import ObjectId
from dotenv import load_dotenv
import os
from datetime import datetime

load_dotenv()

app = Flask(__name__)
CORS(app)

# Configuration
app.config['MONGO_URI'] = os.getenv('MONGO_URI')
mongo = PyMongo(app)

print("Flask app initialized")
print(f"MongoDB URI configured: {app.config['MONGO_URI'][:30]}...")

# PROJECTS ROUTES

@app.route('/api/projects', methods=['GET'])
def get_projects():
    """Get all projects"""
    try:
        projects = list(mongo.db.projects.find().sort('_id', -1))
        for project in projects:
            project['_id'] = str(project['_id'])
        return jsonify(projects), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/projects', methods=['POST'])
def create_project():
    """Create a new project"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data.get('name') or not data.get('description') or not data.get('imageUrl'):
            return jsonify({'error': 'All fields are required'}), 400
        
        project = {
            'name': data['name'],
            'description': data['description'],
            'imageUrl': data['imageUrl'],
            'createdAt': datetime.utcnow()
        }
        
        result = mongo.db.projects.insert_one(project)
        project['_id'] = str(result.inserted_id)
        
        return jsonify(project), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/projects/<id>', methods=['DELETE'])
def delete_project(id):
    """Delete a project by ID"""
    try:
        result = mongo.db.projects.delete_one({'_id': ObjectId(id)})
        if result.deleted_count == 0:
            return jsonify({'error': 'Project not found'}), 404
        return jsonify({'message': 'Project deleted successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# CLIENTS ROUTES

@app.route('/api/clients', methods=['GET'])
def get_clients():
    """Get all clients"""
    try:
        clients = list(mongo.db.clients.find().sort('_id', -1))
        for client in clients:
            client['_id'] = str(client['_id'])
        return jsonify(clients), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/clients', methods=['POST'])
def create_client():
    """Create a new client"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required = ['name', 'designation', 'description', 'imageUrl']
        if not all(data.get(field) for field in required):
            return jsonify({'error': 'All fields are required'}), 400
        
        client = {
            'name': data['name'],
            'designation': data['designation'],
            'description': data['description'],
            'imageUrl': data['imageUrl'],
            'createdAt': datetime.utcnow()
        }
        
        result = mongo.db.clients.insert_one(client)
        client['_id'] = str(result.inserted_id)
        
        return jsonify(client), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/clients/<id>', methods=['DELETE'])
def delete_client(id):
    """Delete a client by ID"""
    try:
        result = mongo.db.clients.delete_one({'_id': ObjectId(id)})
        if result.deleted_count == 0:
            return jsonify({'error': 'Client not found'}), 404
        return jsonify({'message': 'Client deleted successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# CONTACTS ROUTES

@app.route('/api/contacts', methods=['GET'])
def get_contacts():
    """Get all contact submissions"""
    try:
        contacts = list(mongo.db.contacts.find().sort('_id', -1))
        for contact in contacts:
            contact['_id'] = str(contact['_id'])
        return jsonify(contacts), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/contacts', methods=['POST'])
def create_contact():
    """Create a new contact submission"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required = ['fullName', 'email', 'mobileNumber', 'city']
        if not all(data.get(field) for field in required):
            return jsonify({'error': 'All fields are required'}), 400
        
        contact = {
            'fullName': data['fullName'],
            'email': data['email'],
            'mobileNumber': data['mobileNumber'],
            'city': data['city'],
            'createdAt': datetime.utcnow()
        }
        
        result = mongo.db.contacts.insert_one(contact)
        contact['_id'] = str(result.inserted_id)
        
        return jsonify(contact), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/contacts/<id>', methods=['DELETE'])
def delete_contact(id):
    """Delete a contact submission by ID"""
    try:
        result = mongo.db.contacts.delete_one({'_id': ObjectId(id)})
        if result.deleted_count == 0:
            return jsonify({'error': 'Contact not found'}), 404
        return jsonify({'message': 'Contact deleted successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# NEWSLETTERS ROUTES

@app.route('/api/newsletters', methods=['GET'])
def get_newsletters():
    """Get all newsletter subscribers"""
    try:
        emails = list(mongo.db.newsletters.find().sort('_id', -1))
        for email in emails:
            email['_id'] = str(email['_id'])
        return jsonify(emails), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/newsletters', methods=['POST'])
def create_newsletter():
    """Subscribe to newsletter"""
    try:
        data = request.get_json()
        
        # Validate email
        if not data.get('email'):
            return jsonify({'error': 'Email is required'}), 400
        
        # Check if already subscribed
        existing = mongo.db.newsletters.find_one({'email': data['email']})
        if existing:
            return jsonify({'error': 'Email already subscribed'}), 400
        
        newsletter = {
            'email': data['email'],
            'subscribedAt': datetime.utcnow()
        }
        
        result = mongo.db.newsletters.insert_one(newsletter)
        newsletter['_id'] = str(result.inserted_id)
        
        return jsonify(newsletter), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/newsletters/<id>', methods=['DELETE'])
def delete_newsletter(id):
    """Unsubscribe from newsletter"""
    try:
        result = mongo.db.newsletters.delete_one({'_id': ObjectId(id)})
        if result.deleted_count == 0:
            return jsonify({'error': 'Subscriber not found'}), 404
        return jsonify({'message': 'Unsubscribed successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# HEALTH CHECK & ERROR HANDLERS

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    try:
        mongo.db.projects.find_one()
        return jsonify({'status': 'Server is running', 'database': 'connected'}), 200
    except:
        return jsonify({'status': 'Server is running', 'database': 'disconnected'}), 200


@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500


# RUN SERVER

if __name__ == '__main__':
    port = int(os.getenv('PORT', 10000))
    print(f"\n{'='*50}")
    print(f"Starting Flask Server on port {port}")
    print(f"{'='*50}\n")
    app.run(debug=True, host='0.0.0.0', port=port)

from flask import Flask
from flask_restful import Api
from routes import ApplicationResource, ApplicationDetailResource, ApplicationListResource, DashboardResource

app = Flask(__name__)
api = Api(app)

# Register routes
api.add_resource(ApplicationResource, '/api/applications')
api.add_resource(ApplicationDetailResource, '/api/applications/<int:application_id>')
api.add_resource(ApplicationListResource, '/api/applications/list')
api.add_resource(DashboardResource, '/api/dashboard')

@app.errorhandler(404)
def not_found(error):
    return {'success': False, 'error': 'Endpoint not found'}, 404

@app.errorhandler(500)
def internal_error(error):
    return {'success': False, 'error': 'Internal server error'}, 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

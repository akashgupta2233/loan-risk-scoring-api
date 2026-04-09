from flask_restful import Resource, reqparse
from models import Applicant, LoanResult
from services import ValidationService, LoanService

class ApplicationResource(Resource):
    def post(self):
        try:
            parser = reqparse.RequestParser()
            parser.add_argument('name', type=str, required=True)
            parser.add_argument('age', type=int, required=True)
            parser.add_argument('income', type=float, required=True)
            parser.add_argument('employment_status', type=str, required=True)
            parser.add_argument('credit_score', type=int, required=True)
            parser.add_argument('existing_emis', type=float, required=True)
            
            data = parser.parse_args()
            
            # Validate input
            is_valid, errors = ValidationService.validate_application(data)
            if not is_valid:
                return {'success': False, 'errors': errors}, 400
            
            # Save applicant
            applicant = Applicant(
                data['name'], data['age'], data['income'],
                data['employment_status'], data['credit_score'], data['existing_emis']
            )
            applicant_id = applicant.save()
            
            # Calculate eligibility and risk
            result = LoanService.calculate_eligibility_and_risk(data)
            
            # Save loan result
            loan_result = LoanResult(
                applicant_id, result['is_eligible'],
                result['risk_score'], result['risk_category']
            )
            loan_result.save()
            
            return {
                'success': True,
                'data': {
                    'applicant_id': applicant_id,
                    'is_eligible': result['is_eligible'],
                    'risk_score': result['risk_score'],
                    'risk_category': result['risk_category'],
                    'dti_ratio': result['dti_ratio']
                }
            }, 201
            
        except Exception as e:
            return {'success': False, 'error': str(e)}, 500

class ApplicationDetailResource(Resource):
    def get(self, application_id):
        try:
            applicant = Applicant.get_by_id(application_id)
            if not applicant:
                return {'success': False, 'error': 'Application not found'}, 404
            
            loan_result = LoanResult.get_by_applicant_id(application_id)
            
            response = {
                'success': True,
                'data': {
                    'id': applicant[0],
                    'name': applicant[1],
                    'age': applicant[2],
                    'income': float(applicant[3]),
                    'employment_status': applicant[4],
                    'credit_score': applicant[5],
                    'existing_emis': float(applicant[6]),
                    'created_at': str(applicant[7])
                }
            }
            
            if loan_result:
                response['data']['loan_result'] = {
                    'is_eligible': bool(loan_result[2]),
                    'risk_score': float(loan_result[3]),
                    'risk_category': loan_result[4]
                }
            
            return response, 200
            
        except Exception as e:
            return {'success': False, 'error': str(e)}, 500

class ApplicationListResource(Resource):
    def get(self):
        try:
            applicants = Applicant.get_all()
            
            data = []
            for app in applicants:
                loan_result = LoanResult.get_by_applicant_id(app[0])
                item = {
                    'id': app[0],
                    'name': app[1],
                    'age': app[2],
                    'income': float(app[3]),
                    'credit_score': app[5],
                    'created_at': str(app[7])
                }
                
                if loan_result:
                    item['is_eligible'] = bool(loan_result[2])
                    item['risk_score'] = float(loan_result[3])
                    item['risk_category'] = loan_result[4]
                
                data.append(item)
            
            return {'success': True, 'data': data, 'count': len(data)}, 200
            
        except Exception as e:
            return {'success': False, 'error': str(e)}, 500

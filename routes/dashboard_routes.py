from flask_restful import Resource
from database import Database

class DashboardResource(Resource):
    def get(self):
        try:
            # Get total applications
            total_query = "SELECT COUNT(*) FROM applicants"
            total_apps = Database.execute_query(total_query, fetch=True)[0][0]
            
            # Get eligible vs not eligible
            eligible_query = "SELECT is_eligible, COUNT(*) FROM loan_results GROUP BY is_eligible"
            eligible_results = Database.execute_query(eligible_query, fetch=True)
            
            eligible_count = 0
            not_eligible_count = 0
            for row in eligible_results:
                if row[0]:
                    eligible_count = row[1]
                else:
                    not_eligible_count = row[1]
            
            # Get risk category distribution
            risk_query = "SELECT risk_category, COUNT(*) FROM loan_results GROUP BY risk_category"
            risk_results = Database.execute_query(risk_query, fetch=True)
            
            risk_distribution = {}
            for row in risk_results:
                risk_distribution[row[0]] = row[1]
            
            # Get average credit score
            avg_credit_query = "SELECT AVG(CAST(credit_score AS FLOAT)) FROM applicants"
            avg_credit = Database.execute_query(avg_credit_query, fetch=True)[0][0]
            
            # Get average income
            avg_income_query = "SELECT AVG(income) FROM applicants"
            avg_income = Database.execute_query(avg_income_query, fetch=True)[0][0]
            
            # Get recent applications
            recent_query = """
            SELECT TOP 10 a.id, a.name, a.credit_score, lr.is_eligible, lr.risk_category, a.created_at
            FROM applicants a
            LEFT JOIN loan_results lr ON a.id = lr.applicant_id
            ORDER BY a.created_at DESC
            """
            recent_apps = Database.execute_query(recent_query, fetch=True)
            
            recent_list = []
            for app in recent_apps:
                recent_list.append({
                    'id': app[0],
                    'name': app[1],
                    'credit_score': app[2],
                    'is_eligible': bool(app[3]) if app[3] is not None else None,
                    'risk_category': app[4],
                    'created_at': str(app[5])
                })
            
            return {
                'success': True,
                'data': {
                    'summary': {
                        'total_applications': total_apps,
                        'eligible': eligible_count,
                        'not_eligible': not_eligible_count,
                        'approval_rate': round((eligible_count / total_apps * 100), 2) if total_apps > 0 else 0
                    },
                    'risk_distribution': risk_distribution,
                    'averages': {
                        'credit_score': round(avg_credit, 2) if avg_credit else 0,
                        'income': round(avg_income, 2) if avg_income else 0
                    },
                    'recent_applications': recent_list
                }
            }, 200
            
        except Exception as e:
            return {'success': False, 'error': str(e)}, 500

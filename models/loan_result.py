from database import Database

class LoanResult:
    def __init__(self, applicant_id, is_eligible, risk_score, risk_category):
        self.applicant_id = applicant_id
        self.is_eligible = is_eligible
        self.risk_score = risk_score
        self.risk_category = risk_category
    
    def save(self):
        query = """
        INSERT INTO loan_results (applicant_id, is_eligible, risk_score, risk_category)
        VALUES (?, ?, ?, ?)
        """
        Database.execute_query(query, (self.applicant_id, self.is_eligible, 
                                      self.risk_score, self.risk_category))
    
    @staticmethod
    def get_by_applicant_id(applicant_id):
        query = "SELECT * FROM loan_results WHERE applicant_id = ?"
        result = Database.execute_query(query, (applicant_id,), fetch=True)
        return result[0] if result else None
    
    @staticmethod
    def get_all():
        query = """
        SELECT lr.*, a.name, a.age, a.income, a.credit_score
        FROM loan_results lr
        JOIN applicants a ON lr.applicant_id = a.id
        ORDER BY lr.created_at DESC
        """
        return Database.execute_query(query, fetch=True)

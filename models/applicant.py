from database import Database

class Applicant:
    def __init__(self, name, age, income, employment_status, credit_score, existing_emis):
        self.name = name
        self.age = age
        self.income = income
        self.employment_status = employment_status
        self.credit_score = credit_score
        self.existing_emis = existing_emis
    
    def save(self):
        query = """
        INSERT INTO applicants (name, age, income, employment_status, credit_score, existing_emis)
        OUTPUT INSERTED.id
        VALUES (?, ?, ?, ?, ?, ?)
        """
        conn = Database.get_connection()
        cursor = conn.cursor()
        cursor.execute(query, (self.name, self.age, self.income, 
                              self.employment_status, self.credit_score, self.existing_emis))
        applicant_id = cursor.fetchone()[0]
        conn.commit()
        conn.close()
        return applicant_id
    
    @staticmethod
    def get_by_id(applicant_id):
        query = "SELECT * FROM applicants WHERE id = ?"
        result = Database.execute_query(query, (applicant_id,), fetch=True)
        return result[0] if result else None
    
    @staticmethod
    def get_all():
        query = "SELECT * FROM applicants ORDER BY created_at DESC"
        return Database.execute_query(query, fetch=True)

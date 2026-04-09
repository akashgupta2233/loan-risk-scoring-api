from database import Database

def create_tables():
    # Create applicants table
    applicants_table = """
    IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='applicants' AND xtype='U')
    CREATE TABLE applicants (
        id INT IDENTITY(1,1) PRIMARY KEY,
        name NVARCHAR(100) NOT NULL,
        age INT NOT NULL,
        income DECIMAL(15,2) NOT NULL,
        employment_status NVARCHAR(50) NOT NULL,
        credit_score INT NOT NULL,
        existing_emis DECIMAL(15,2) NOT NULL,
        created_at DATETIME DEFAULT GETDATE()
    )
    """
    
    # Create loan_results table
    loan_results_table = """
    IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='loan_results' AND xtype='U')
    CREATE TABLE loan_results (
        id INT IDENTITY(1,1) PRIMARY KEY,
        applicant_id INT NOT NULL,
        is_eligible BIT NOT NULL,
        risk_score DECIMAL(5,2) NOT NULL,
        risk_category NVARCHAR(20) NOT NULL,
        created_at DATETIME DEFAULT GETDATE(),
        FOREIGN KEY (applicant_id) REFERENCES applicants(id)
    )
    """
    
    try:
        Database.execute_query(applicants_table)
        print("✓ Applicants table created/verified")
        
        Database.execute_query(loan_results_table)
        print("✓ Loan results table created/verified")
        
        print("\nDatabase setup completed successfully!")
    except Exception as e:
        print(f"Error creating tables: {str(e)}")

if __name__ == "__main__":
    create_tables()

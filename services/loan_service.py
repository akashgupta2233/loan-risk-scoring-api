class LoanService:
    @staticmethod
    def calculate_eligibility_and_risk(applicant_data):
        age = applicant_data['age']
        income = applicant_data['income']
        employment_status = applicant_data['employment_status'].lower()
        credit_score = applicant_data['credit_score']
        existing_emis = applicant_data['existing_emis']
        
        # Calculate debt-to-income ratio
        dti_ratio = (existing_emis / income) * 100 if income > 0 else 100
        
        # Eligibility rules
        is_eligible = True
        
        if age < 21 or age > 65:
            is_eligible = False
        
        if credit_score < 650:
            is_eligible = False
        
        if employment_status == 'unemployed':
            is_eligible = False
        
        if income < 25000:
            is_eligible = False
        
        if dti_ratio > 50:
            is_eligible = False
        
        # Calculate risk score (0-100, lower is better)
        risk_score = 0
        
        # Credit score component (40% weight)
        if credit_score >= 750:
            risk_score += 10
        elif credit_score >= 700:
            risk_score += 20
        elif credit_score >= 650:
            risk_score += 30
        else:
            risk_score += 40
        
        # Income component (25% weight)
        if income >= 100000:
            risk_score += 5
        elif income >= 50000:
            risk_score += 12
        elif income >= 25000:
            risk_score += 20
        else:
            risk_score += 25
        
        # DTI ratio component (20% weight)
        if dti_ratio <= 20:
            risk_score += 5
        elif dti_ratio <= 35:
            risk_score += 10
        elif dti_ratio <= 50:
            risk_score += 15
        else:
            risk_score += 20
        
        # Age component (10% weight)
        if 30 <= age <= 50:
            risk_score += 3
        elif 25 <= age <= 55:
            risk_score += 6
        else:
            risk_score += 10
        
        # Employment status component (5% weight)
        if employment_status == 'employed':
            risk_score += 2
        elif employment_status == 'self-employed':
            risk_score += 4
        else:
            risk_score += 5
        
        # Determine risk category
        if risk_score <= 30:
            risk_category = 'Low'
        elif risk_score <= 60:
            risk_category = 'Medium'
        else:
            risk_category = 'High'
        
        return {
            'is_eligible': is_eligible,
            'risk_score': round(risk_score, 2),
            'risk_category': risk_category,
            'dti_ratio': round(dti_ratio, 2)
        }

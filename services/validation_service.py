class ValidationService:
    @staticmethod
    def validate_application(data):
        errors = []
        
        # Check required fields
        required_fields = ['name', 'age', 'income', 'employment_status', 'credit_score', 'existing_emis']
        for field in required_fields:
            if field not in data or data[field] is None or data[field] == '':
                errors.append(f"{field} is required")
        
        if errors:
            return False, errors
        
        # Validate data types and ranges
        try:
            age = int(data['age'])
            if age < 18 or age > 100:
                errors.append("age must be between 18 and 100")
        except (ValueError, TypeError):
            errors.append("age must be a valid integer")
        
        try:
            income = float(data['income'])
            if income < 0:
                errors.append("income must be positive")
        except (ValueError, TypeError):
            errors.append("income must be a valid number")
        
        try:
            credit_score = int(data['credit_score'])
            if credit_score < 300 or credit_score > 900:
                errors.append("credit_score must be between 300 and 900")
        except (ValueError, TypeError):
            errors.append("credit_score must be a valid integer")
        
        try:
            existing_emis = float(data['existing_emis'])
            if existing_emis < 0:
                errors.append("existing_emis must be positive")
        except (ValueError, TypeError):
            errors.append("existing_emis must be a valid number")
        
        # Validate employment status
        valid_statuses = ['employed', 'self-employed', 'unemployed', 'retired']
        if data['employment_status'].lower() not in valid_statuses:
            errors.append(f"employment_status must be one of: {', '.join(valid_statuses)}")
        
        if errors:
            return False, errors
        
        return True, []

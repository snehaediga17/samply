# smelly_code.py

class Calculator:  # God Class (too many responsibilities)
    def process_large_dataset(self, data):  # Long Method
        result = 0
        for i in range(len(data)):
            if i % 2 == 0:
                result += data[i] * 2  # Magic Number
            else:
                result += data[i] * 3  # Magic Number
        # Duplicated logic
        for i in range(len(data)):
            if i % 2 == 0:
                result += data[i] * 2
            else:
                result += data[i] * 3
        return result

    def validate_email(self, email):  # Duplicated validation logic
        if "@" not in email or "." not in email:
            return False
        return True

    def validate_phone(self, phone):  # Duplicated validation logic
        if len(phone) < 10 or not phone.isdigit():
            return False
        return True

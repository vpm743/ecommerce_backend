def validate_email(email: str) -> bool:
    if '@' not in email:
        return False
    if '.' not in email:
            return False
    return True

   
def create_user(name:str , email: str , role: str = "customer") -> dict:
     if not name:
        raise ValueError("Name is required")
     if not validate_email(email):
        raise ValueError("Invalid email")
     user = {
          "name": name,
          "email":email,
          "role": role
        
     }
     return user
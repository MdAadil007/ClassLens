from database.config import supabase
import bcrypt



def hash_pass(pwd):
    return bcrypt.hashpw(pwd.encode(),bcrypt.gensalt()).decode()

def check_pass(pwd,actual):
     return bcrypt.checkpw(pwd.encode(),actual.encode())

def student_check(username):
    # check for unique student if student already exists return true
    response = supabase.table("students").select("username").eq("username",username).execute()
    return len(response.data)>0

def teacher_check(username):
    # check for unique teacher if teacher already exists return true
    response = supabase.table("teachers").select("username").eq("username",username).execute()
    return len(response.data)>0

def create_student(username,password,name):
    data = {"username":username ,"password":hash_pass(password),"name":name}
    response = supabase.table("students").insert(data).execute()
    return response.data


def student_login(username,pwd):
    response = supabase.table("students").select("student_id, username, password, name").eq("username",username).execute()
    if(response.data):
         student = response.data[0]
         if(check_pass(pwd,student['password'])):
              student.pop("password")
              return student
    return None     

def teacher_login(username,pwd):
    response = supabase.table("teachers").select("teacher_id, username, password, name").eq("username",username).execute()
    if(response.data):
            teacher = response.data[0]
            if(check_pass(pwd,teacher["password"])):
                teacher.pop("password")
                return teacher
    return None
         
     
def create_teacher(username,password,name):
        data = {"username":username ,"password":hash_pass(password),"name":name}
        response = supabase.table("teachers").insert(data).execute()
        return response.data



     
      
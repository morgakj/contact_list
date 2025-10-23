class Attendance:
    def __init__(self):
        self.attendance_list ={}

    def register_candidate(self, name):
        if name in self.attendance_list:
            return f"{name} already exist! can not register"

        else:
            self.attendance_list[name]="absent"
            return f'{name} added successfully'
    def mark_present(self,name):
        if name not in self.attendance_list:
            return f"{name} does not exist in the attendance list please register"
        else:
            self.attendance_list[name]="present"
            return f"{name} was present"
    def mark_absent(self,name):
        if name not in self.attendance_list:
            return f"{name} not found please register"
        else:
            self.attendance_list[name]='absent'
            return f"{name} was absent"
    def checked_attendance(self):
        return self.attendance_list
    def search_register(self, name):
        if name in self.attendance_list:
            return f"{name} was register"
        else:
            return f"{name} not registered"
register =Attendance()
#print(register.__dict__)
print(register.register_candidate("justice"))
print(register.register_candidate("mary"))
print(register.register_candidate("joe"))
print(register.register_candidate("morgak"))
print(register.register_candidate("Nentaweh"))
print(register.register_candidate("jude"))
print(register.register_candidate("yusuf"))
print(register.register_candidate("justice yusuf"))
#print(register.checked_attendance())
print(register.mark_present("justice"))
print(register.mark_present("mary"))
print(register.mark_present("Nentaweh"))
print(register.mark_absent("morgak"))
print(register.mark_absent('joe'))
print(register.mark_absent("Yusuf"))
print(register.mark_present("jude"))
print(register.checked_attendance())
print(register.mark_absent("yusuf"))
print(register.search_register("yusuf"))

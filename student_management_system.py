Student = []
while True:
  print ("===== Student Manage System =====")
  print ("1- Add Student") 
  print ("2- Show Student") 
  print ("3- Search Student") 
  print ("4- Delete Student") 
  print ("5- Exit")
  choice = input("Choose: ") 
  if choice == "1":
        student_name = input("Enter Student name: ")
        students.append (student_name)
        print("Student added successfully")
  elif choice == "2":
      for student in students: 
        print(student)
  elif choice == "3":
      search_name = input("Enter student name: ")
  if search_name in students:
       print("Student found")
  else:
      print("Student not Found")  
     elif choice == "4":
   delete_name = input("Student name! ")
  if delete_name in students:
         students.remove(delete_name)
  print("Student deleted successfully ! ")
  else: 
  print("Not found")
  elif choice == "5":
    print("Good bye!")
    break
        
    
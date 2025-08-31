class To_do_list:
    def __init__(self):
        self.task=[]
    def addtask(self,des,pri):
        task1={"description":des,"priority":pri,"completed":False}
        self.task.append(task1)
        print("task added")
    def show_task(self):
        if len(self.task)==0:
           print("task not found")
        else:
            print("task found\n")
            for i , task1 in enumerate(self.task,start=1):
               status="done" if task1["completed"] else "not done"
               print(f"{i}  description {task1['description']} | priority: {task1['priority']} | status: {'status'}")            
               print()
    def edit_task(self,num,new_des,new_pri):
        if num<=0 or num>len(self.task):
            print("invalid task no. ")
        else:
            self.task[num-1]["description"]=new_des
            self.task[num-1]["priority"]=new_pri
            print("task updated.\n")
    def complete_task(self,num):
        if num<=0 or num>len(self.task):
            print("cannot be marked as completed")
        else:
            self.task[num-1]['completed']=True
            print("marked as done")

    def main(self):
        totask=To_do_list()
        while True:
         print("1. Add Task")
         print("2. View Tasks")
         print("3. Edit Task")
         print("4. Complete Task")
         print("5. Exit\n")
         choice=input("from 1-5:\t  ")
         if choice=="1":
            des=input("enter description: ")
            pri=input("enter priority: ")
            totask.addtask(des,pri) 

         elif choice=="2":
              totask.show_task()
         elif choice=="3":  
             totask.show_task()
             try:
                num=int(input("enter number to edit: "))
                new_des=input("new enter description: ")
                new_pri=input("new enter priority: ")
                totask.edit_task(num,new_des,new_pri)
             except:
                print("invaild")
         elif choice=="4":
            try:
               num=int(input("enter num to be marked completed:  "))
               totask.complete_task(num)
            except:
                print("invaild")
         elif choice=="5":
            print("EXIT FR")
            break
         else:
            print("invaild")

if __name__ == "__main__":
    todo = To_do_list()   # create one object
    todo.main()          

         
     
            
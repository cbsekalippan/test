def calculate_average(marks):
    s=sum(marks)
    return s/5

def get_grade(average):
    if average >=90:
        return 'A'
    elif average <90 and average>=80:
        return 'B'
    elif average >=70 and average < 80:
        return 'C'
    elif average >=60 and average < 70:
        return 'D'
    else:
        return 'F'
    
def display(grade,average):
    print(f"the final grade {grade}")
    print(f"the avg marks {average:.2f}")

def main():
    print("enter the marks of the 5 subjets")
    try:
        p=float(input())
        c=float(input())
        m=float(input())
        e=float(input())
        com=float(input())
        lis=[p,c,m,e,com]
        for marks in lis:
            if marks<0 and marks>100:
               print("error must be less than 100 and more than 0")

        marks=calculate_average(lis)
        average=get_grade(marks)
        display(average,marks)
    except ValueError:
        print("enter numeric value")
if __name__ == "__main__":
    main()
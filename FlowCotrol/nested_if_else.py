gpa = float(input("What was the applicant's grade point average: "))

inst_app = input("Is the student going to be educated at an approved institution? (Y/N): ")
if gpa >= 3.7:
    if inst_app == "Y":
        print("The applicant qualifies for a low APR student loan.")
    else:
        print("This applicant does not qualify since they have not being accepted into an approved institution.")
else:
    print("The applicant did not have high enough grades to qualify for an approved institution.")
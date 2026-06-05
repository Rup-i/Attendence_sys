from datetime import date
import time
import pandas as pd
import numpy as np
import datetime
from datetime import timedelta
import matplotlib.pyplot as plt
u_type='A'
while(u_type=='T' or u_type=='A'):
    print(" To enter as Admin enter A \n To enter as Teacher enter T \n To exit enter E ")
    u_type= input().upper()
    if u_type=='A':
        a=pd.read_csv(r"D:\Projects\Attendence-system\project bk 1.csv",index_col=False)
        #a.index.name='Roll no'
        print("Welcome Admin ")
    elif u_type=='E':
        print("Good Bye...")
    elif u_type=="T":
        q=pd.read_csv(r"D:\Projects\Attendence-system\project bk 1.csv")
        q=q[['Roll no','Name']]
        print("Welcome Teacher!!")
    else:
        print("Invalid entry")
        u_type='A'
        continue    
    while(u_type=="A"):
        print("Press 1: To view current records")
        print("Press 2: To add a student record")
        print("Press 3: To delete a student record")
        print("Press 4: To Exit Admin mode")
        choice=input()
        if choice=='2':
            print('Adding a row')
            print("enter values for:", a.columns.values)
            r=int(input("Roll no: "))
            n=input("Student name: ")
            g=input("Guardian name: ")
            p=input("Phone no: ")
            new_df=pd.DataFrame([[r,n,g,p]],columns=["Roll no","Name","Guardian","Contact no"])
            a=pd.concat([a,new_df])
            print ("added new student :)")
            d=a.to_csv('project bk 1.csv',index=False)
            a=pd.read_csv(r"D:\Projects\Attendence-system\project bk 1.csv",index_col=False)
            print(a)
            print("file exported")
        elif choice=='1':
            print(a)
        elif choice=='3':
            print("Deleting a row")
            print("Data available for the Roll No : ", a["Roll no"].unique())
            r=int(input("Enter the Roll no: "))
            while (r not in a["Roll no"].unique()):
                print("Invalid Roll no")
                r=int(input("Enter an existing Roll no: "))
            a = a[a["Roll no"]!= r]
            print(a)
            print("row successfully deleted :)")
            d=a.to_csv('project bk 1.csv',index=False)
            print("file exported")
        elif choice=='4':
            print("Exiting Admin Mode. Back to main Menu...")
            break
        else:
            print("not a valid choice, re try :( ")
            continue           
    while(u_type=="T"):
        
        print("Press 1: To record attendance for a date")
        print("Press 2: To edit attendence for a specific date")
        print("Press 3: To view past attendance for a specific date")
        print("Press 4: To view attendance graph datewise")
        print("Press 5: To Exit Teacher mode")
        ans=input()
        if ans=="1":
            df_att= pd.read_csv(r"D:\Projects\Attendence-system\Attendance.csv")
            print("Enter date to record attendance")
            year = int(input('Enter YYYY: '))
            month = int(input('Enter MM: '))
            day = int(input('Enter a DD: '))
            att_date = datetime.date(year, month, day)
            proceed="Y"
            while str(att_date) in df_att.Date.unique():
                proceed=input("Data exist for the given date! Wish to continue? Y/N: ").upper()
                if proceed=='Y':
                    df_att=df_att.drop(df_att[df_att.Date==str(att_date)].index)
                    break
                elif proceed=='N':
                    print("Moving to main menu")
                    break
                else:
                    print("Invalid option")
                    continue
            if (proceed=="Y"):       
                i=0
                for i in q.index:
                    print(q.iloc[i,0]," ", q.iloc[i,1])
                    r=q.iloc[i,0]
                    n=q.iloc[i,1]
                    att_stu=input("Attendence? 1/0: ")
                    while int(att_stu) not in [0,1]:
                        print("Invalid entry! Renter")
                        print(q.iloc[i,0]," ", q.iloc[i,1])
                        att_stu=input("Attendence? 1/0: ")
                    new_df=pd.DataFrame([[r,n,att_date,att_stu]],index=[r], columns=["Roll No","Name","Date","Attendance"])
                    df_att=pd.concat([df_att,new_df])
                    print ("Added Attendance for the Date")
                d=df_att.to_csv(r"D:\Projects\Attendence-system\Attendance.csv",index=False)
                print("file exported")
        elif ans=="2":
            df_att= pd.read_csv(r"D:\Projects\Attendence-system\Attendance.csv")
            print("Data available for the dates : ", df_att.Date.unique())
            print("Enter date to record attendance")
            year = int(input('Enter YYYY: '))
            month = int(input('Enter MM: '))
            day = int(input('Enter a DD: '))
            att_date = datetime.date(year, month, day)
            df_att=df_att.drop(df_att[df_att.Date==str(att_date)].index)
            i=0
            for i in q.index:
                print(q.iloc[i,0]," ", q.iloc[i,1])
                r=q.iloc[i,0]
                n=q.iloc[i,1]
                att_stu=input("Attendence? 1/0: ")
                while int(att_stu) not in [0,1]:
                    print("Invalid entry! Renter")
                    print(q.iloc[i,0]," ", q.iloc[i,1])
                    att_stu=input("Attendence? 1/0: ")
                new_df=pd.DataFrame([[r,n,att_date,att_stu]],index=[r], columns=["Roll No","Name","Date","Attendance"])
                df_att=pd.concat([df_att,new_df])
                print ("added new row :)")
            d=df_att.to_csv(r"D:\Projects\Attendence-system\Attendance.csv",index=False)
            print("file exported")
        elif ans=="3":
            df_att= pd.read_csv(r"D:\Projects\Attendence-system\Attendance.csv")
            print("Data available for the dates : ", df_att.Date.unique())
            print("Enter date to view attendance")
            year = int(input('Enter YYYY: '))
            month = int(input('Enter MM: '))
            day = int(input('Enter a DD: '))
            att_date = datetime.date(year, month, day)
            print(att_date)
            print(df_att.loc[df_att.Date==str(att_date)])
        elif ans=="4":
            df_att= pd.read_csv(r"D:\Projects\Attendence-system\Attendance.csv")
            print(df_att)
            ax = plt.axes()
            ax.set_yticks(np.arange(0,max(df_att.groupby('Date')['Attendance'].sum()+1),1))
            plot_data=df_att.groupby('Date')['Attendance'].sum()
            df_att.groupby('Date')['Attendance'].sum().plot(x="Date",y="Attendance",kind="bar",title="Student Attendance by Date" ,xlabel="Date",ylabel="No Of Students",color=["cyan","grey"])
            plt.show()
        elif ans=='5':
            print("Exiting Teacher Mode. Back to main Menu...")
            break
        else:
            print("not a valid choice, retry")
            continue

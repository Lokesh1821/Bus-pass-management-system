from django.shortcuts import render
import pymysql
# Create your views here.
def login(request):
    return render(request,'Passenger/Login.html')


def register(request):
    return render(request,'Passenger/Register.html')

def Home(request):
    return render(request,'Passenger/PassengerHome.html')

def RegAction(request):
    name=request.POST['name']
    email=request.POST['email']
    mobile=request.POST['mobile']
    age=request.POST['age']
    address=request.POST['address']
    aadhar=request.POST['aadhar']
    username=request.POST['username']
    pwd=request.POST['password']

    con=pymysql.connect(host='localhost',user='root', password='root', database='buspass', charset='utf8')
    cur=con.cursor()
    cur.execute("insert into passenger values(null,'"+name+"','"+email+"','"+mobile+"','"+address+"','"+username+"','"+pwd+"','"+age+"','"+aadhar+"')")
    con.commit()
    context={'msg':'Registraion Successful...!!'}
    return render(request,'Passenger/Register.html', context)

def LogAction(request):
    username=request.POST.get('username')
    password=request.POST.get('password')
    con=pymysql.connect(host='localhost',user='root', password='root', database='buspass', charset='utf8')
    cur=con.cursor()
    cur.execute("select * from passenger where username='"+username+"'and password='"+password+"'")
    data=cur.fetchone()
    if data is not None:
        request.session['user']=username
        request.session['userid']=data[0]
        request.session['name']=data[1]
        request.session['age']=data[7]
        request.session['aadhar']=data[8]
        return render(request,'Passenger/PassengerHome.html')
    else:
        context={'data':'Login Failed ....!!'}
        return render(request,'Passenger/Login.html',context)
def home(request):
    return render(request,'Passenger/PassengerHome.html')

def AddRoute(request):
    con=pymysql.connect(host='localhost',user='root', password='root', database='buspass', charset='utf8')
    cur=con.cursor()
    cur.execute("select * from pass_route")
    data=cur.fetchall()
    tabledata="<table><tr><th>From Location</th><th>To Location</th><th>BusPass Type</th>" \
              "<th>Pass Duration</th><th>Amount</th><th>Apply Bus Pass</th></tr>"
    for d in data:
        tabledata+="<tr><td>"+str(d[1])+"</td><td>"+str(d[2])+"</td><td>"+str(d[3])+"</td><td>"+str(d[4])+"</td>" \
                    "<td>Rs."+str(d[5])+"</td><td><a href=ApplyBuspass?id="+str(d[0])+"&amount="+str(d[5])+">Apply Bus Pass</a></td></tr>"
    tabledata+="</table>"

    context={'data':tabledata}
    return render(request,'Passenger/ViewPassDetails.html', context)

def ApplyBuspass(request):
    id=request.GET['id']
    amount=request.GET['amount']
    context={'id':id,'amount':amount}
    return render(request,'Passenger/Payment.html', context)

def PayAction(request):
    pass_id=request.POST['pass_id']
    pass_amount=request.POST['pass_amount']
    userid=request.session['userid']
    from_month=request.POST['from_month']
    to_month=request.POST['to_month']
    uid=str(userid)
    con=pymysql.connect(host='localhost',user='root', password='root', database='buspass', charset='utf8')
    cur1=con.cursor()
    cur1.execute("insert into apply_pass values(null,'"+uid+"','"+pass_id+"','"+from_month+"','"+to_month+"',now(),'waiting','waiting')")
    con.commit()
    cur=con.cursor()
    cur.execute("select * from pass_route")
    data=cur.fetchall()
    tabledata="<table><tr><th>From Location</th><th>To Location</th><th>BusPass Type</th>" \
              "<th>Pass Duration</th><th>Amount</th><th>Apply Bus Pass</th></tr>"
    for d in data:
        tabledata+="<tr><td>"+str(d[1])+"</td><td>"+str(d[2])+"</td><td>"+str(d[3])+"</td><td>"+str(d[4])+"</td>" \
                    "<td>Rs."+str(d[5])+"</td><td><a href=ApplyBuspass?id="+str(d[0])+"&amount="+str(d[5])+">Apply Bus Pass</a></td></tr>"
    tabledata+="</table>"

    context={'data':tabledata,'msg':'Applied Successful...!!'}
    return render(request,'Passenger/ViewPassDetails.html', context)


def PaidStatus(request):

    userid=request.session['userid']
    uid=str(userid)
    con=pymysql.connect(host='localhost',user='root', password='root', database='buspass', charset='utf8')
    cur=con.cursor()
    cur.execute("select * from pass_route pr, apply_pass ap where ap.pass_id=pr.id and ap.user_id='"+uid+"'")
    data=cur.fetchall()
    tabledata="<table><tr><th>From Location</th><th>To Location</th><th>BusPass Type</th>" \
              "<th>Pass Duration</th><th>Amount</th><th>From Date</th><th>To Date</th>" \
              "<th>Applied date</th><th>Apply Status</th><th>Download</th><th>Renewal</th></tr>"
    for d in data:
        s=d[12]
        if s=='waiting':
            tabledata+="<tr><td>"+str(d[1])+"</td><td>"+str(d[2])+"</td><td>"+str(d[3])+"</td><td>"+str(d[4])+"</td>" \
                    "<td>Rs."+str(d[5])+"</td><td>"+str(d[9])+"</td><td>"+str(d[10])+"</td><td>"+str(d[11])+"</td><td>"+str(d[12])+"</td><td>Not Processed</td></tr>"
        else:
             tabledata+="<tr><td>"+str(d[1])+"</td><td>"+str(d[2])+"</td><td>"+str(d[3])+"</td><td>"+str(d[4])+"</td>" \
                    "<td>Rs."+str(d[5])+"</td><td>"+str(d[9])+"</td><td>"+str(d[10])+"</td><td>"+str(d[11])+"</td><td>"+str(d[12])+"</td><td><a href=Download?id="+str(d[6])+">Download</a></td><td><a href=Renewal?id="+str(d[6])+">Renewal</a></td></tr>"


    tabledata+="</table>"

    context={'data':tabledata}
    return render(request,'Passenger/ViewPaymentStatus.html', context)

def Download(request):
    r_id=request.GET['id']
    userid=request.session['userid']
    uid=str(userid)
    con=pymysql.connect(host='localhost',user='root', password='root', database='buspass', charset='utf8')
    cur=con.cursor()
    cur.execute("select * from pass_route pr, apply_pass ap where ap.pass_id=pr.id and ap.user_id='"+uid+"' and ap.id='"+r_id+"'")
    d=cur.fetchone()
    if d is not None:
        from_loc=d[1]
        to_loc=d[2]
        btype=d[3]
        pduration=d[4]
        amount=d[5]
        f_date=d[9]
        t_date=d[10]
        context={'from_loc':from_loc,'to_loc':to_loc,'btype':btype,'pduration':pduration,'amount':amount,'f_date':f_date,'t_date':t_date}
        return render(request,'Passenger/DownloadPage.html', context)



def Renewal(request):
    rid=request.GET['id']
    context={'c_id':rid}
    return render(request,'Passenger/RenewalPage.html', context)
def RenewalAction(request):
    userid=request.session['userid']
    uid=str(userid)

    r_id=request.POST['r_id']
    from_month=request.POST['from_month']
    to_month=request.POST['to_month']
    con=pymysql.connect(host='localhost',user='root', password='root', database='buspass', charset='utf8')
    cur=con.cursor()
    cur.execute("update apply_pass set from_month='"+from_month+"',to_month='"+to_month+"',renewal='Requested' where id='"+r_id+"'")
    con.commit()
    cur1=con.cursor()
    cur1.execute("select * from pass_route pr, apply_pass ap where ap.pass_id=pr.id and ap.user_id='"+uid+"'")
    data=cur1.fetchall()
    tabledata="<table><tr><th>From Location</th><th>To Location</th><th>BusPass Type</th>" \
              "<th>Pass Duration</th><th>Amount</th><th>From Date</th><th>To Date</th>" \
              "<th>Applied date</th><th>Apply Status</th><th>Download</th><th>Renewal</th></tr>"
    for d in data:
        s=d[12]
        if s=='waiting':
            tabledata+="<tr><td>"+str(d[1])+"</td><td>"+str(d[2])+"</td><td>"+str(d[3])+"</td><td>"+str(d[4])+"</td>" \
                    "<td>Rs."+str(d[5])+"</td><td>"+str(d[9])+"</td><td>"+str(d[10])+"</td><td>"+str(d[11])+"</td><td>"+str(d[12])+"</td><td>Not Accepted</td></tr>"
        else:
             tabledata+="<tr><td>"+str(d[1])+"</td><td>"+str(d[2])+"</td><td>"+str(d[3])+"</td><td>"+str(d[4])+"</td>" \
                    "<td>Rs."+str(d[5])+"</td><td>"+str(d[9])+"</td><td>"+str(d[10])+"</td><td>"+str(d[11])+"</td><td>"+str(d[12])+"</td><td><a href=Download?id="+str(d[6])+">Download</a></td><td><a href=Renewal?id="+str(d[6])+">Renewal</a></td></tr>"


        tabledata+="</table>"

    context={'data':tabledata,'msg':'Renueal Request Sent Successful..!!'}
    return render(request,'Passenger/ViewPaymentStatus.html', context)

def ViewRenewal(request):
    userid=request.session['userid']
    uid=str(userid)

    con=pymysql.connect(host='localhost',user='root', password='root', database='buspass', charset='utf8')
    cur=con.cursor()
    cur1=con.cursor()
    cur1.execute("select * from pass_route pr, apply_pass ap where ap.pass_id=pr.id and ap.user_id='"+uid+"'")
    data=cur1.fetchall()
    tabledata="<table><tr><th>From Location</th><th>To Location</th><th>BusPass Type</th>" \
              "<th>Pass Duration</th><th>Amount</th><th>From Date</th><th>To Date</th>" \
              "<th>Applied date</th><th>Status</th><th>Download</th><th>Renewal Status</th></tr>"
    for d in data:
        s=d[12]
        if s=='Accepted':
            tabledata+="<tr><td>"+str(d[1])+"</td><td>"+str(d[2])+"</td><td>"+str(d[3])+"</td><td>"+str(d[4])+"</td>" \
                    "<td>Rs."+str(d[5])+"</td><td>"+str(d[9])+"</td><td>"+str(d[10])+"</td><td>"+str(d[11])+"</td><td>Active</td><td><a href=Download?id="+str(d[6])+">Download</a></td><td>"+str(d[13])+"</td></tr>"

        tabledata+="</table>"
    context={'data':tabledata}
    return render(request,'Passenger/ViewRenewal.html', context)

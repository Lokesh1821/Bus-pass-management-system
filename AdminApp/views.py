from django.shortcuts import render
import pymysql
# Create your views here.
def index(request):
    return render(request,'index.html')

def login(request):
     return render(request,'AdminApp/Login.html')

def AdminHome(request):
     return render(request,'AdminApp/AdminHome.html')    


def LogAction(request):
    uname=request.POST['username']
    pwd=request.POST['password']

    if uname=='Admin' and pwd =='Admin':
        return render(request,'AdminApp/AdminHome.html')
    else:
        return render(request,'AdminApp/Login.html')

def AddRoute(request):
    return render(request,'AdminApp/AddRoute.html')

def AddPassAction(request):
    from_location=request.POST['from_location']
    to_location=request.POST['to_location']
    pass_type=request.POST['pass_type']
    pass_duration=request.POST['pass_duration']
    amount=request.POST['amount']


    con=pymysql.connect(host='localhost',user='root', password='root', database='buspass', charset='utf8')
    cur=con.cursor()
    cur.execute("insert into pass_route values(null,'"+from_location+"','"+to_location+"','"+pass_type+"','"+pass_duration+"','"+amount+"')")
    con.commit()
    context={'msg':'Buss Pass Route Added Successfully...!!'}
    return render(request,'AdminApp/AddRoute.html', context)

def ViewAppliedUser(request):

    con=pymysql.connect(host='localhost',user='root', password='root', database='buspass', charset='utf8')
    cur=con.cursor()
    cur.execute("select * from pass_route pr, apply_pass ap, passenger p where ap.pass_id=pr.id and p.id=ap.user_id")
    data=cur.fetchall()
    tabledata="<table><tr><th>Passenger Name</th><th>Passenger Mobile</th><th>From Location</th><th>To Location</th><th>BusPass Type</th>" \
              "<th>Pass Duration</th><th>Amount</th><th>From Date</th><th>To Date</th><th>Applied date</th><th>Status</th></tr>"
    for d in data:
        status=d[12]
        print(status)
        if status=='waiting':

            tabledata+="<tr><td>"+str(d[15])+"</td><td>"+str(d[17])+"</td><td>"+str(d[1])+"</td><td>"+str(d[2])+"</td><td>"+str(d[3])+"</td><td>"+str(d[4])+"</td>" \
                    "<td>Rs."+str(d[5])+"</td><td>"+str(d[9])+"</td><td>"+str(d[10])+"</td><td>"+str(d[11])+"</td><td><a href='AcceptRequest?id="+str(d[6])+"'>Accept</a></td></tr>"
        else:
            tabledata+="<tr><td>"+str(d[15])+"</td><td>"+str(d[17])+"</td><td>"+str(d[1])+"</td><td>"+str(d[2])+"</td><td>"+str(d[3])+"</td><td>"+str(d[4])+"</td>" \
                    "<td>Rs."+str(d[5])+"</td><td>"+str(d[9])+"</td><td>"+str(d[10])+"</td><td>"+str(d[11])+"</td><td>"+str(d[12])+"</td></tr>"

    tabledata+="</table>"

    context={'data':tabledata}
    return render(request,'AdminApp/ViewAppliedUser.html', context)

def AcceptRequest(request):
    aid=request.GET['id']
    con=pymysql.connect(host='localhost',user='root', password='root', database='buspass', charset='utf8')
    cur1=con.cursor()
    cur1.execute("update apply_pass set status='Accepted' where id='"+aid+"'")
    con.commit()
    cur=con.cursor()
    cur.execute("select * from pass_route pr, apply_pass ap, passenger p where ap.pass_id=pr.id and p.id=ap.user_id")
    data=cur.fetchall()
    tabledata="<table><tr><th>Passenger Name</th><th>Passenger Mobile</th><th>From Location</th><th>To Location</th><th>BusPass Type</th>" \
              "<th>Pass Duration</th><th>Amount</th><th>From Date</th><th>To Date</th><th>Applied date</th><th>Status</th></tr>"
    for d in data:
        status=d[10]
        if status=='waiting':

          tabledata+="<tr><td>"+str(d[15])+"</td><td>"+str(d[17])+"</td><td>"+str(d[1])+"</td><td>"+str(d[2])+"</td><td>"+str(d[3])+"</td><td>"+str(d[4])+"</td>" \
                    "<td>Rs."+str(d[5])+"</td><td>"+str(d[9])+"</td><td>"+str(d[10])+"</td><td>"+str(d[11])+"</td><td><a href='AcceptRequest?id="+str(d[6])+"'>Accept</a></td></tr>"
        else:
            tabledata+="<tr><td>"+str(d[15])+"</td><td>"+str(d[17])+"</td><td>"+str(d[1])+"</td><td>"+str(d[2])+"</td><td>"+str(d[3])+"</td><td>"+str(d[4])+"</td>" \
                    "<td>Rs."+str(d[5])+"</td><td>"+str(d[9])+"</td><td>"+str(d[10])+"</td><td>"+str(d[11])+"</td><td>"+str(d[12])+"</td></tr>"

    tabledata+="</table>"

    context={'data':tabledata}
    return render(request,'AdminApp/ViewAppliedUser.html', context)

def Renewal(request):
    con=pymysql.connect(host='localhost',user='root', password='root', database='buspass', charset='utf8')
    cur=con.cursor()
    cur.execute("select * from pass_route pr, apply_pass ap, passenger p where ap.pass_id=pr.id and p.id=ap.user_id")
    data=cur.fetchall()
    tabledata="<table><tr><th>Passenger Name</th><th>Passenger Mobile</th><th>From Location</th><th>To Location</th><th>BusPass Type</th>" \
              "<th>Pass Duration</th><th>Amount</th><th>From Date</th><th>To Date</th><th>Applied date</th><th>Status</th></tr>"
    for d in data:
        status=d[13]
        if status=='Requested':

            tabledata+="<tr><td>"+str(d[15])+"</td><td>"+str(d[17])+"</td><td>"+str(d[1])+"</td><td>"+str(d[2])+"</td><td>"+str(d[3])+"</td><td>"+str(d[4])+"</td>" \
                    "<td>Rs."+str(d[5])+"</td><td>"+str(d[9])+"</td><td>"+str(d[10])+"</td><td>"+str(d[11])+"</td><td><a href='AcceptRenew?id="+str(d[6])+"'>Accept</a></td></tr>"
        else:
            tabledata+="<tr><td>"+str(d[15])+"</td><td>"+str(d[17])+"</td><td>"+str(d[1])+"</td><td>"+str(d[2])+"</td><td>"+str(d[3])+"</td><td>"+str(d[4])+"</td>" \
                    "<td>Rs."+str(d[5])+"</td><td>"+str(d[9])+"</td><td>"+str(d[10])+"</td><td>"+str(d[11])+"</td><td>"+str(d[13])+"</td></tr>"

    tabledata+="</table>"

    context={'data':tabledata}
    return render(request,'AdminApp/ViewRenewalUser.html', context)

def AcceptRenew(request):
    aid=request.GET['id']
    con=pymysql.connect(host='localhost',user='root', password='root', database='buspass', charset='utf8')
    cur1=con.cursor()
    cur1.execute("update apply_pass set renewal='Accepted' where id='"+aid+"'")
    con.commit()
    cur=con.cursor()
    cur.execute("select * from pass_route pr, apply_pass ap, passenger p where ap.pass_id=pr.id and p.id=ap.user_id")
    data=cur.fetchall()
    tabledata="<table><tr><th>Passenger Name</th><th>Passenger Mobile</th><th>From Location</th><th>To Location</th><th>BusPass Type</th>" \
              "<th>Pass Duration</th><th>Amount</th><th>From Date</th><th>To Date</th><th>Applied date</th><th>Status</th></tr>"
    for d in data:

        tabledata+="<tr><td>"+str(d[15])+"</td><td>"+str(d[17])+"</td><td>"+str(d[1])+"</td><td>"+str(d[2])+"</td><td>"+str(d[3])+"</td><td>"+str(d[4])+"</td>" \
                    "<td>Rs."+str(d[5])+"</td><td>"+str(d[9])+"</td><td>"+str(d[10])+"</td><td>"+str(d[11])+"</td><td>"+str(d[13])+"</td></tr>"

    tabledata+="</table>"
    context={'data':tabledata}
    return render(request,'AdminApp/ViewRenewalUser.html', context)

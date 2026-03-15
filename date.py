import datetime
# b_date = "2007 - 10 -22"
# date = datetime.datetime.strptime(b_date, "%Y - %m - %d")
#print(date)
# b_date = datetime.date(2007, 10, 22)
#yesterday = datetime.date.today() - datetime.timedelta(days=1)
#print(yesterday)
# print (datetime.datetime.now())
# print(datetime.MAXYEAR)
# print(datetime.MINYEAR)
# print(dir(datetime))

jobs = [
       { 'title': 'movie director', 'exp_date': '2024- 12-31'},
    { 'title': 'software developer', 'exp_date': '2025- 06-30'},
    { 'title': 'data analyst', 'exp_date': '2025- 01-31'},
]

for job in jobs:
    print(job ['title'])
    exp_date = datetime.datetime.strptime(job['exp_date'], "%Y - %m- %d")
    print(exp_date)

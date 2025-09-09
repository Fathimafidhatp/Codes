import datetime
#  * to get date(y-m-d) - time
print(datetime.datetime.now())
#  * to get date without time
print(datetime.date.today())



#first changing into object yes
#to get in this format (date - month - year)
yes =datetime.datetime.now()

print(yes.strftime("%d-%m-%Y")) # can use any symbol/-any.
#Y = 2024 & y = 24

print(datetime.date.today().year) #for only year
print(datetime.date.today().day)  #for only date


#printing another date
print(datetime.datetime(2023,7,12))

#finding diff btwn dates
born = datetime.datetime(2004,11,22)
now = datetime.datetime(2024,9,3)

diff = now - born
print(diff)
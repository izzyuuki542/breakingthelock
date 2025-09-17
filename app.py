def mc():
    order = input('Key in your Mc order! ')
    price = input('How much did you pay for it? ')
    order = order.lower()
    cost = 0
    coffee_count = order.count('coffee')
    coffee_cost = coffee_count*1.50
    burger_count = order.count('burger')
    burger_cost = burger_count*2.50
    cost = burger_cost + coffee_cost
    if float(cost) < float(price):
        print('SCAM!!')
    elif float(cost) > float(price):
        print('DEAL!!')
    else:
        print('perfection')

mc()







print(' 1 Formula a. Force = mass * acceleration ... |(F = ma )')
print(' 2 Formula b. weight = mass * acceleration due to gravity ... |(W = mg )')
print(' 3 Formula c. Distance = speed / time ... |(D = s/t )')
print(' 4 Formula d. Capacitance = charge/ Voltage ... ( C = Q / v  )')
print(' 5 Formula e. Voltage = current * time ... |(V = it ) ')
selected_formula = input('\nChoose the formula u will want to use\n Enter a formula between a-e: ')
if selected_formula == 'a':
    mass = float(input('enter the mass:'))
    acceleration = float(input('enter your acceleration:'))
    print('Force = ' + str(mass * acceleration) + 'N')
elif selected_formula == 'b':
    mass = float(input('enter the mass:'))
    print('weight = ' + str(mass * 9.8) + 'kg')
elif selected_formula == 'c':
    speed = float(input('enter your speed:'))
    time = float(input('enter time:'))
    print('Distance =' + str(speed/time) + 'm')
elif selected_formula == 'd':
    Charge = float(input('enter charge:'))
    voltage = float(input('enter voltage:'))
    print('Capacitance =' + str(Charge/voltage) +'ohms')
elif selected_formula == 'e':
    current = float(input('enter current:'))
    time = float(input('enter time:'))
    print('Voltage =' + str(current * time) + 'v')
else:
    print('invalid formula... \nplease input a formula from a to e')

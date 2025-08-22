** start of main.py **

def time_to_int(time):
    return [int(x) for x in time.split(':')]


def add_time(start, duration, day =False):
    time = start[:-2].rstrip()
    time = time_to_int(time)
    form = start[-2:]
    if form == 'AM':
        form = True
    else: form = False
    

    add_time = time_to_int(duration)

    hours =add_time[0] + time[0]

    minutes = time[1] + add_time[1]
    if minutes >=60:
        hours += 1
        minutes -= 60

    
    if minutes < 10:
        minutes = '0' + str(minutes)

    # if not form:
    #     hours += 12

    counter = 0
    
    
    if hours >= 24:
        counter = hours // 24
        hours -= counter*24
    if hours + time[0] > 12 and not form:
        counter += 1
    if hours > 12:
        form =  not form
        hours -= 12

    if hours == 12 or hours == 0:
        form = not form
        hours = 12
    
    if form: form = 'AM'
    else: form = 'PM'
    new_time = f'{hours}:{minutes} {form}'  
    print(hours)
    if day:
        table=['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']
        day = day.lower()
        index = table.index(day)
        day_id = index + counter
        if day_id > 6:
            day_id %= 7
        
        new_time += ", "+table[day_id].capitalize()
    if counter:
        if counter ==1:
            return new_time + ' (next day)'
        return new_time + f' ({counter} days later)'

    




    return new_time

print(add_time('11:55 AM', '3:12')  )

** end of main.py **


# multiple of 4 , should be multiple of 100 and not 400
list_year = [int(x) for x in input("Enter list of years: ").split()]


def leapyear(year):
    leap_year = []
    not_leap_year = []
    for yr in year:
        if (yr % 4 == 0 and yr % 100 != 0 ) or yr % 400 == 0:
            leap_year.append(yr)
        else:
            not_leap_year.append(yr)
    print(f"List of leap years are: {leap_year} /n List of non leap years are: {not_leap_year}")

leapyear(list_year)

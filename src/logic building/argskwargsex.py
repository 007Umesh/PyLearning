def describe(name, *skills, **details):
    print(name)
    for skill in skills:
        print(skill)
    for key,value in details.items():
        print(f"{key}: {value}")

describe("Umesh","Python", "Selenium", city="Bengaluru", exp=3)
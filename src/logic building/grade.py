# condition statement and looping

score = int(input("Enter a score : ").strip())

if score >100 or score <0:
    print("Enter correct score:")
elif 90 <= score <= 100:
    print("A")
elif 80 <= score < 90:
    print("B")
elif 70 <= score < 80:
    print("C")
elif 60 <= score < 70:
    print("D")
else:
    print("F")

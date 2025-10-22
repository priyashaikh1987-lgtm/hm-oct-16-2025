birth1 = "march 13 2013"
birth2 = "december 24 2018"
birth3 = "march 11 1988"
birth4 = "september 12 1986"
birth5 = "october 21 2025"

date = input("Enter your birthday (e.g. march 13 2013): ").strip().lower()

if date == birth1:
    print("Hi Arhaan, your birthday is on", birth1)
elif date == birth2:
    print("Hi Amayra, your birthday is on", birth2)
elif date == birth3:
    print("Hi Priya, your birthday is on", birth3)
elif date == birth4:
    print("Hi Mosheen, your birthday is on", birth4)
elif date == birth5:
    print("Hi Noah, your birthday is on", birth5)
else:
    print("Sorry, I don't have that birthday stored.")

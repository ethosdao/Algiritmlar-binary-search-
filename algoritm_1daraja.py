print("1 dan 100 gacha bir son o'ylang!")
input("Tayyor bo'lsangiz ENTER bosing...")

low = 1
high = 100

while low <= high:
    mid = (low + high) // 2
    print(f"Siz o'ylagan son {mid} mi?")
    
    javob = input("Katta (k), kichik (ki), to'g'ri (t): ")

    if javob == "t":
        print(f"Soningiz topildi: {mid} 🎉")
        break
    elif javob == "k":
        low = mid + 1
    elif javob == "ki":
        high = mid - 1
    else:
        print("Noto'g'ri buyruq! faqat k, ki yoki t kiriting.")
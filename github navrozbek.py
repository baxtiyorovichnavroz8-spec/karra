
print("=== 1 DAN 10 GACHA KO'PAYTIRISH JADVALI ===")
for i in range(1, 11):
    for j in range(1, 11):
        print(f"{j} x {i} = {i * j:2d}", end="\t")
    print()  # Yangi qatorga o'tish

print("\n" + "=" * 45 + "\n")


n = int(input("Alohida jadval chiqarish uchun son kiriting: "))
print(f"\n=== {n} SONINING KO'PAYTIRISH JADVALI ===")
for k in range(1, 11):
    print(f"{n} x {k} = {n * k}")

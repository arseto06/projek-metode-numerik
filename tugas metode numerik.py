x = [2021, 2022, 2023]
y = [15000, 18000, 22000]

xp = 2022.5
n = len(x)

hasil = 0

for i in range(n):
    p = y[i]

    for j in range(n):
        if i != j:
            p *= (xp - x[j]) / (x[i] - x[j])

    hasil += p

print("Prediksi Harga Tiket = Rp", round(hasil))
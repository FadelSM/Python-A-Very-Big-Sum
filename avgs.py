import sys

def aVeryBigSum(ar):
    # Di Python, sum() bekerja dengan angka yang sangat besar
    # secara otomatis tanpa risiko overflow 32-bit.
    return sum(ar)

if __name__ == '__main__':
    # Membaca jumlah elemen (n)
    n = int(input().strip())

    # Membaca array dari input
    ar = list(map(int, input().rstrip().split()))

    # Menghitung hasil
    result = aVeryBigSum(ar)
    
    # Mencetak hasil
    print(result)

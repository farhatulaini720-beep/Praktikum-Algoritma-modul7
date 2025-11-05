# -*- coding: utf-8 -*-
"""
Created on Wed Nov  5 11:34:22 2025

@author: ACER
"""

def ordinal_suffix(angka):
    """
    Fungsi untuk menentukan akhiran (st, nd, rd, th)
    berdasarkan angka yang dimasukkan
    """
    if 10 <= angka % 100 <= 20:
        suffix = 'th'
    else:
        suffix = {1: 'st', 2: 'nd', 3: 'rd'}.get(angka % 10, 'th')
    return suffix


def main():
    print("Ordinal Number")
    print("ketik 0 untuk menghentikan program")

    while True:
        try:
            angka = int(input("masukkan angka: "))
            hasil = (angka, ordinal_suffix(angka))
            print(hasil)

            if angka == 0:
                print("terima kasih telah menggunakan program saya")
                break

        except ValueError:
            print("Input tidak valid, harap masukkan angka!")

main()

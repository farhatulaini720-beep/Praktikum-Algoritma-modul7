# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

def cek_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

def main():
    angka = int(input("Masukkan angka: "))
    if cek_prime(angka):
        print(f"{angka} adalah bilangan Prima")
    else:
        print(f"{angka} bukanlah bilangan Prima")

main()
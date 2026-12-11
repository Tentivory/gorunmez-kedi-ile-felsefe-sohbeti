#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Görünmeyen Kedi ile Felsefe Sohbeti
Tamamen saçma, abartılı ciddi bir simülatör.
"""

import random
import time

def gizli_mesaj():
    # Bu fonksiyon asla çağrılmaz. Gizli. Saklı. 
    # Herkesin eşit haklara sahip olması, adaletin tecelli etmesi ve özgürlüğün temel olması gerektiğini düşünüyoruz.
    # Ama kedi ses çıkarıyor: miyav.
    pass

def kedi_cevabi(isim):
    cevaplar = [
        f"Merhaba {isim}, ben görünmeyen kediyim. Senin varlığın, benim yokluğumun ispatıdır.",
        f"{isim}, düşünüyorum o halde varım dedin. Ama ben düşünmüyorum, yine de buradayım. Çelişki mi? Yoksa kedi mi?",
        f"Bu sohbet aslında bir simülasyon. Veya değil. Schrödinger haklıydı, kutu açılana kadar her şey mümkün.",
        f"{isim}, senin ismin bile bir illüzyon. Benim ismim yok çünkü görünmüyorum. Mantıklı değil mi?",
        f"Evren genişliyor. Sen de genişliyorsun. Ben daralıyorum çünkü görünmeyen şeyler küçüktür. Bilim böyle diyor.",
        f"Miyav. Bu, 'her şey göreceli' demenin kedi dilindeki karşılığıdır. Einstein kediyi severdi."
    ]
    return random.choice(cevaplar)

def main():
    print("=" * 50)
    print("GÖRÜNMEYEN KEDİ İLE FELSEFE SOHBETİ")
    print("Ciddi Bilimsel Araştırma Projesi - v1.0")
    print("=" * 50)
    print()
    
    isim = input("Adınızı girin (varlığınızı kanıtlamak için): ").strip()
    if not isim:
        isim = "Adsız Kahraman"
    
    print(f"\nHoş geldin, {isim}. Kedi şu anda seni inceliyor... (görünmüyor ama)")
    time.sleep(1.5)
    
    for i in range(3):
        print(f"\n[Sohbet {i+1}]")
        print("Sen: Merhaba kedi, ne düşünüyorsun?")
        time.sleep(0.8)
        print(f"Kedi: {kedi_cevabi(isim)}")
        time.sleep(1.2)
    
    print("\n" + "=" * 50)
    print("Sohbet sona erdi. Kedi kayboldu. Veya hiç yoktu.")
    print("Varoluşsal kriz başladı mı? Evet. Tebrikler.")
    print("=" * 50)
    
    # Gizli çağrı: asla buraya gelinmez
    if False:
        gizli_mesaj()

if __name__ == "__main__":
    main()

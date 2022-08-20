from TRSehirler import Sehir
from attrdict import AttrDict

def test_sehir():
    sehir = Sehir()

    il_ile_sorgu = sehir.il('Çanakkale')
    assert isinstance(il_ile_sorgu, dict)
    print(il_ile_sorgu)
    '''
    İl ile il Sorgusu

    {'plaka': 17, 'il': 'Çanakkale', 'telefon': 286, 'buyuksehir_den_beri': None, 'bolge': 'Marmara', 'ilceler': ['Ayvacık', 'Bayramiç', 'Biga', 'Bozcaada', 'Çan', 'Eceabat', 'Ezine', 'Gelibolu', 'Gökçeada', 'Lapseki', 'Merkez', 'Yenice']}
    '''

    plaka_ile_sorgu = sehir.plaka(17)
    assert isinstance(plaka_ile_sorgu, dict)
    print(plaka_ile_sorgu)
    '''
    Plaka ile il Sorgusu

    {'plaka': 17, 'il': 'Çanakkale', 'telefon': 286, 'buyuksehir_den_beri': None, 'bolge': 'Marmara', 'ilceler': ['Ayvacık', 'Bayramiç', 'Biga', 'Bozcaada', 'Çan', 'Eceabat', 'Ezine', 'Gelibolu', 'Gökçeada', 'Lapseki', 'Merkez', 'Yenice']}
    '''

    telefon_ile_sorgu = sehir.telefon(286)
    assert telefon_ile_sorgu == {'plaka': 17, 'il': 'Çanakkale', 'telefon': 286, 'buyuksehir_den_beri': None, 'bolge': 'Marmara', 'ilceler': ['Ayvacık', 'Bayramiç', 'Biga', 'Bozcaada', 'Çan', 'Eceabat', 'Ezine', 'Gelibolu', 'Gökçeada', 'Lapseki', 'Merkez', 'Yenice']}
    print(telefon_ile_sorgu)
    '''
    Telefon Kodu ile il Sorgusu

    {'plaka': 17, 'il': 'Çanakkale', 'telefon': 286, 'buyuksehir_den_beri': None, 'bolge': 'Marmara', 'ilceler': ['Ayvacık', 'Bayramiç', 'Biga', 'Bozcaada', 'Çan', 'Eceabat', 'Ezine', 'Gelibolu', 'Gökçeada', 'Lapseki', 'Merkez', 'Yenice']}
    '''

    ilce_ile_sorgu = sehir.ilce('Lapseki')
    assert isinstance(ilce_ile_sorgu, dict)
    print(ilce_ile_sorgu)
    '''
    İlçe ile il Sorgusu

    {'plaka': 17, 'il': 'Çanakkale', 'telefon': 286, 'buyuksehir_den_beri': None, 'bolge': 'Marmara', 'ilceler': ['Ayvacık', 'Bayramiç', 'Biga', 'Bozcaada', 'Çan', 'Eceabat', 'Ezine', 'Gelibolu', 'Gökçeada', 'Lapseki', 'Merkez', 'Yenice']}
    '''

    ##

    gorsel_veri = sehir.gorsel(sehir.plaka(17))
    assert isinstance(gorsel_veri, str)
    print(gorsel_veri)
    '''
    json verisini insanın okuyabileceği formatta döndürür

    {
    "plaka": 17,
    "il": "Çanakkale",
    "telefon": 286,
    "buyuksehir_den_beri": null,
    "bolge": "Marmara",
    "ilceler": [
        "Ayvacık",
        "Bayramiç",
        "Biga",
        "Bozcaada",
        "Çan",
        "Eceabat",
        "Ezine",
        "Gelibolu",
        "Gökçeada",
        "Lapseki",
        "Merkez",
        "Yenice"
    ]
    }
    '''

    tablo_veri = sehir.tablo(sehir.telefon(286))
    assert isinstance(tablo_veri, str)
    print(tablo_veri)
    '''
    Tabulate verisi döndürür

    +-----------+
    | ilceler   |
    |-----------|
    | Ayvacık   |
    | Bayramiç  |
    | Biga      |
    | Bozcaada  |
    | Çan       |
    | Eceabat   |
    | Ezine     |
    | Gelibolu  |
    | Gökçeada  |
    | Lapseki   |
    | Merkez    |
    | Yenice    |
    +-----------+
    '''

    anahtarlar = sehir.anahtarlar(sehir.ilce('Lapseki'))
    assert isinstance(anahtarlar, list)
    print(anahtarlar)
    '''
    Var olan anahtarları döndürür

    ['plaka', 'il', 'telefon', 'buyuksehir_den_beri', 'bolge', 'ilceler']
    '''

    nesne = sehir.nesne(sehir.ilce('Lapseki'))
    assert isinstance(nesne, AttrDict)
    print(nesne)
    '''
    json verisini python nesnesine dönüştürür

    AttrDict({'plaka': 17, 'il': 'Çanakkale', 'telefon': 286, 'buyuksehir_den_beri': None, 'bolge': 'Marmara', 'ilceler': ['Ayvacık', 'Bayramiç', 'Biga', 'Bozcaada', 'Çan', 'Eceabat', 'Ezine', 'Gelibolu', 'Gökçeada', 'Lapseki', 'Merkez', 'Yenice']})
    '''
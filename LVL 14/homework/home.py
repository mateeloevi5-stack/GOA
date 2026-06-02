

def udidesi(ricxvi1, ricxvi2):
    if ricxvi1 > ricxvi2:
        return ricxvi1
    else:
        return ricxvi2

shedegi = udidesi(45, 89)
print(f"udidesi ricxvia: {shedegi}")


print()


def teqstis_sigrdze(teqsti):
    sigrdze = len(teqsti)
    return sigrdze
shymfonia = "hello world!"
shedegi = teqstis_sigrdze(shymfonia)

print(f"text is sigrdzea: {shedegi} simbolo.")


print()


def luwia(ricxvi):
    if ricxvi % 2 == 0:
        return True
    else:
        return False
print(luwia(8))
print(luwia(11))


print()


def gaaertianebuli_teqstebi(strixoni1, strixoni2):
    gaertianebuli = strixoni1 + " " + strixoni2
    
    return gaertianebuli
pirveli = "hello"
meore = "world"
saboloo_teqsti = gaaertianebuli_teqstebi(pirveli, meore)
print(saboloo_teqsti)


print()


def fartobi(sigrdze, sigane):
    fartobi = sigrdze * sigane
    return fartobi

shedegi = fartobi(5, 3)
print(f"martkutxedis fartobia: {shedegi}")


print()


def moduli(ricxvi):
    if ricxvi < 0:
        return -ricxvi
    else:
        return ricxvi

print(moduli(-5))
print(moduli(7.4))
print(moduli(0)) 


print()


def gamoatvale_saboloo_fasi(fasi, procenti):
    fasdakleba = fasi * (procenti / 100)
    saboloo_fasi = fasi - fasdakleba
    return saboloo_fasi

shedegi = gamoatvale_saboloo_fasi(120, 15)
print(f"saboloo gadasaxdeli tanxaa: {shedegi} lari")


print()


def aris_nakiani(weli):
    if weli % 4 == 0:
        return True
    else:
        return False

print(aris_nakiani(2024))
print(aris_nakiani(2026))
print(aris_nakiani(2027))


print()


def didi_asoebi(teqsti):
    return teqsti.upper()
shedegi1 = didi_asoebi("hello world!")
print(shedegi1) 
shedegi2 = didi_asoebi("hello world")
print(shedegi2)


print()


def asaki(dabadebis_weli):
    mimdinare_weli = 2026
    asaki = mimdinare_weli - dabadebis_weli
    return asaki

chemi_asaki = asaki(1998)
print(f"adamianis asakia: {chemi_asaki} wlis")
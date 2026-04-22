class VuzolSpysku:
    def __init__(self, znachennya=0, nastupnyy=None):
        self.znachennya = znachennya
        self.nastupnyy = nastupnyy

def swap_pairs_main(vuzol_start: VuzolSpysku) -> VuzolSpysku:
    if not vuzol_start or not vuzol_start.nastupnyy:
        return vuzol_start
    
    novyy_pochatok = vuzol_start.nastupnyy
    vuzol_start.nastupnyy = swap_pairs_main(novyy_pochatok.nastupnyy)
    novyy_pochatok.nastupnyy = vuzol_start
    
    return novyy_pochatok

def swap_pairs_tail(vuzol_start: VuzolSpysku, poperedniy_element: VuzolSpysku = None, spravzhnya_golova: VuzolSpysku = None) -> VuzolSpysku:
    if not vuzol_start or not vuzol_start.nastupnyy:
        return spravzhnya_golova if spravzhnya_golova else vuzol_start
    
    liva_chastyna = vuzol_start
    prava_chastyna = vuzol_start.nastupnyy
    nastupna_dvijka = prava_chastyna.nastupnyy
    
    prava_chastyna.nastupnyy = liva_chastyna
    liva_chastyna.nastupnyy = nastupna_dvijka
    
    if poperedniy_element:
        poperedniy_element.nastupnyy = prava_chastyna
    
    if not spravzhnya_golova:
        spravzhnya_golova = prava_chastyna
        
    return swap_pairs_tail(nastupna_dvijka, liva_chastyna, spravzhnya_golova)

def stvoryty_spysok(masyv_chysel):
    pustunets = VuzolSpysku()
    potochnyy = pustunets
    for chyslo in masyv_chysel:
        potochnyy.nastupnyy = VuzolSpysku(chyslo)
        potochnyy = potochnyy.nastupnyy
    return pustunets.nastupnyy

def nadrukuvaty_spysok(vuzol_dlya_druku):
    zibrani_dani = []
    while vuzol_dlya_druku:
        zibrani_dani.append(vuzol_dlya_druku.znachennya)
        vuzol_dlya_druku = vuzol_dlya_druku.nastupnyy
    print(zibrani_dani)

persha_cherga = stvoryty_spysok([1, 2, 3, 4])
nadrukuvaty_spysok(swap_pairs_main(persha_cherga))

druga_cherga = stvoryty_spysok([1, 2, 3, 4])
nadrukuvaty_spysok(swap_pairs_tail(druga_cherga))
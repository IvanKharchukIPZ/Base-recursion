def reverse_main(tekst_dlya_obrobky: str) -> str:
    if len(tekst_dlya_obrobky) <= 1:
        return tekst_dlya_obrobky
    return reverse_main(tekst_dlya_obrobky[1:]) + tekst_dlya_obrobky[0]

def reverse_tail(tekst_dlya_obrobky: str, nakopychenyy_rezultat: str = "") -> str:
    if not tekst_dlya_obrobky:
        return nakopychenyy_rezultat
    return reverse_tail(tekst_dlya_obrobky[:-1], nakopychenyy_rezultat + tekst_dlya_obrobky[-1])

print(reverse_main("tiger"))
print(reverse_tail("tiger"))
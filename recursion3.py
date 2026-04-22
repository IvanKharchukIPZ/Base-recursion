def fib_main(krok_poslidovnosti: int) -> int:
    if krok_poslidovnosti == 0:
        return 0
    if krok_poslidovnosti == 1:
        return 1
    return fib_main(krok_poslidovnosti - 1) + fib_main(krok_poslidovnosti - 2)

def fib_tail(krok_poslidovnosti: int, potochne_znachennya: int = 0, nastupne_znachennya: int = 1) -> int:
    if krok_poslidovnosti == 0:
        return potochne_znachennya
    if krok_poslidovnosti == 1:
        return nastupne_znachennya
    return fib_tail(krok_poslidovnosti - 1, nastupne_znachennya, potochne_znachennya + nastupne_znachennya)

print(fib_main(2))
print(fib_main(3))
print(fib_main(4))

print(fib_tail(2))
print(fib_tail(3))
print(fib_tail(4))
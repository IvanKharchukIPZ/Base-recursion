def pow_main(osnova_chisla: float, pokaznyk_stupenya: int) -> float:
    if pokaznyk_stupenya == 0:
        return 1.0
    if pokaznyk_stupenya < 0:
        return 1.0 / pow_main(osnova_chisla, -pokaznyk_stupenya)
    
    if pokaznyk_stupenya % 2 == 0:
        polovyna_stupenya = pow_main(osnova_chisla, pokaznyk_stupenya // 2)
        return polovyna_stupenya * polovyna_stupenya
    else:
        return osnova_chisla * pow_main(osnova_chisla, pokaznyk_stupenya - 1)

def pow_tail(osnova_chisla: float, pokaznyk_stupenya: int, zibranyy_mnozhnyk: float = 1.0) -> float:
    if pokaznyk_stupenya == 0:
        return zibranyy_mnozhnyk
    if pokaznyk_stupenya < 0:
        return pow_tail(1.0 / osnova_chisla, -pokaznyk_stupenya, zibranyy_mnozhnyk)
    
    if pokaznyk_stupenya % 2 == 0:
        return pow_tail(osnova_chisla * osnova_chisla, pokaznyk_stupenya // 2, zibranyy_mnozhnyk)
    else:
        return pow_tail(osnova_chisla, pokaznyk_stupenya - 1, zibranyy_mnozhnyk * osnova_chisla)

print(f"{pow_main(2.00000, 10):.5f}")
print(f"{pow_main(2.10000, 3):.5f}")
print(f"{pow_main(2.00000, -2):.5f}")

print(f"{pow_tail(2.00000, 10):.5f}")
print(f"{pow_tail(2.10000, 3):.5f}")
print(f"{pow_tail(2.00000, -2):.5f}")
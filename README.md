# ♟️ Hex: Wieloosobowa Gra Planszowa

## O Projekcie
**Hex** to **wieloosobowa** implementacja klasycznej gry planszowej Hex. Projekt został zrealizowany w języku programowania **Python** i wykorzystuje bibliotekę graficzną **PyQt** do interfejsu użytkownika oraz framework **Flask** do obsługi logiki sieciowej.

---

## 🚀 Jak Zagrać

Aby uruchomić grę i rozpocząć rozgrywkę, należy użyć jednego z dwóch argumentów w wierszu poleceń:

* **`--id gameid`**: Wznawia zapisaną grę.
    * Wymaga podania **identyfikatora (`gameid`)** wcześniej zapisanej rozgrywki.
* **`--new`**: Rozpoczyna nową grę.
    * Po wybraniu tej opcji należy **postępować zgodnie z instrukcjami** wyświetlanymi przez program.

---

## 💾 System Zapisu Gry

Gra oferuje mechanizm zapisu i wznawiania:

* **Zapis Ruchów:** **Każdy ruch** wykonany w trakcie gry jest automatycznie zapisywany. Dzięki unikalnemu identyfikatorowi (`id`) można w dowolnym momencie do niego **wrócić**.
* **Usuwanie Zapisu:** Po **zakończeniu** aktualnej rozgrywki (tj. gdy zostanie wyłoniony zwycięzca), zapis tej gry jest **usuwany** z systemu.

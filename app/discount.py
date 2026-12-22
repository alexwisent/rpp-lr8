"""Расчёт итоговой суммы заказа со скидкой."""
import os

DISCOUNT_THRESHOLD = 5000  # порог скидки, руб.
DISCOUNT_PERCENT = 5  # размер скидки, %


def final_price(amount: int) -> int:
    """Возвращает сумму заказа со скидкой, округлённую вниз до рубля."""
    if amount <= 0:
        raise ValueError("Сумма заказа должна быть больше нуля")
    if amount >= DISCOUNT_THRESHOLD:
        # целочисленный расчёт: округление вниз без ошибок float
        return amount * (100 - DISCOUNT_PERCENT) // 100
    return amount

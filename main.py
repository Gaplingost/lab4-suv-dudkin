"""Расчёт стоимости доставки для обычных и акционных заказов."""

STANDARD_LIMIT = 1200
PROMO_LIMIT = 800
DELIVERY_FEE = 300


def delivery_fee(amount: int, *, promo: bool = False) -> int:
    """Вернуть плату за доставку для целой суммы заказа в рублях."""
    if amount < 0:
        raise ValueError("Сумма заказа не может быть отрицательной")
    limit = PROMO_LIMIT if promo else STANDARD_LIMIT
    return 0 if amount >= limit else DELIVERY_FEE


if __name__ == "__main__":
    print("Заказ, руб. | Обычная доставка | По акции")
    for total in (799, 800, 1199, 1200):
        print(f"{total:>11} | {delivery_fee(total):>16} | {delivery_fee(total, promo=True):>8}")

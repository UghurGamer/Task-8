import unittest
import logging
from unittest import TestCase

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename="application.log",
    filemode="w"
)

fruit_prices = {
    "orange":      10,   # put your price instead of None
    "banana":      20,
    "strawberry":  15,
    "blueberry":   30,
    "apple":       35,
    "kiwi":        40
}


def market(user,money, item):
    logging.info(f"{user} has come to the market with {money}$!")

    if item not in fruit_prices:
        logging.error(f"{user} tried to buy non-existing item: {item}.")
        return None

    price = fruit_prices[item]

    logging.info(f"{user} wants to buy {item} for {price}$.")

    if money >= price:
        logging.info(f"{user} bought {item} successfully.")
        return None
    else:
        logging.info(f"{user} cannot afford {item}. Need {price - money}$ more.")
        return None


class TestLogging(unittest.TestCase):
    def test_logging(self):
        market("User", 10, "strawberry")
        market("User", 20, "strawberry")
        market("User", 10, "ps5")

if __name__ == "__main__":
    unittest.main()
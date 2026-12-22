from src.filters import filter_flights, filter_hotels


def test_hotel_filters():
    rows = filter_hotels("goa", max_price=5000, min_stars=3)
    assert rows and all(r["stars"] >= 3 and r["price_per_night"] <= 5000 for r in rows)


def test_flight_route():
    rows = filter_flights("Kolkata", "Goa")
    assert rows and all(r["destination"] == "Goa" for r in rows)


def test_unknown_city():
    assert filter_hotels("Atlantis") == []

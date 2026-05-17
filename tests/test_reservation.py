from app.reservation.reservation import save_reservation

def test_save_reservation():

    data = {
        "name": "Wasim",
        "vehicle": "UP81AB1234"
    }

    assert save_reservation(data) == True
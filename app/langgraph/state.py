from typing import TypedDict


class ReservationState(TypedDict):
    user_message: str
    reservation_data: dict
    admin_decision: str
    file_status: str
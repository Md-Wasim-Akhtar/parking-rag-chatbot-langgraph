from app.langgraph.workflow import graph


def test_langgraph_execution():

    state = {

        "user_message": "Reserve parking",

        "reservation_data": {

            "name": "Test User",

            "vehicle": "TEST123",

            "date": "18 May 2026",

            "time": "10:00 AM"
        },

        "admin_decision": "",

        "file_status": ""
    }

    result = graph.invoke(state)

    assert result["admin_decision"] == "APPROVED"


def test_storage_status():

    state = {

        "user_message": "Reserve parking",

        "reservation_data": {

            "name": "Test User",

            "vehicle": "TEST123",

            "date": "18 May 2026",

            "time": "10:00 AM"
        },

        "admin_decision": "",

        "file_status": ""
    }

    result = graph.invoke(state)

    assert result["file_status"] == "STORED"
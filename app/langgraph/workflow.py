from langgraph.graph import StateGraph, END

from app.langgraph.state import ReservationState

from app.mcp.file_writer import write_reservation_to_file


# =====================================
# CHATBOT NODE
# =====================================

def chatbot_node(state: ReservationState):

    print("\n==============================")
    print("CHATBOT NODE EXECUTED")
    print("==============================")

    reservation = state["reservation_data"]

    print("Reservation Request Received:")

    print(reservation)

    return state


# =====================================
# ADMIN NODE
# =====================================

def admin_node(state: ReservationState):

    print("\n==============================")
    print("ADMIN NODE EXECUTED")
    print("==============================")

    # Simulated approval

    decision = "APPROVED"

    state["admin_decision"] = decision

    print("Admin Decision:", decision)

    return state


# =====================================
# STORAGE NODE
# =====================================

def storage_node(state: ReservationState):

    print("\n==============================")
    print("STORAGE NODE EXECUTED")
    print("==============================")

    if state["admin_decision"] == "APPROVED":

        reservation = state["reservation_data"]

        write_reservation_to_file(
            reservation["name"],
            reservation["vehicle"],
            reservation["date"],
            reservation["time"]
        )

        state["file_status"] = "STORED"

        print(
            "Reservation stored successfully"
        )

    else:

        state["file_status"] = "REJECTED"

        print("Reservation rejected")

    return state


# =====================================
# BUILD GRAPH
# =====================================

workflow = StateGraph(ReservationState)

workflow.add_node(
    "chatbot",
    chatbot_node
)

workflow.add_node(
    "admin",
    admin_node
)

workflow.add_node(
    "storage",
    storage_node
)

workflow.set_entry_point("chatbot")

workflow.add_edge(
    "chatbot",
    "admin"
)

workflow.add_edge(
    "admin",
    "storage"
)

workflow.add_edge(
    "storage",
    END
)

graph = workflow.compile()
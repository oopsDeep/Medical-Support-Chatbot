from src.workflow.graph import build_graph
from src.schemas.medical_history import MedicalHistory


def start_cli_chat():
    app = build_graph()

    # initial state
    state = {
        "done": False,
    }

    print("\nType your health question or describe your symptoms.")
    print("Type 'exit' or 'quit' to end.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ("exit", "quit"):
            print("Goodbye!")
            break

        state["user_message"] = user_input

        # Run one full workflow
        result = app.invoke(state)
        state = result  # Keep state across turns

        bot_reply = result.get("response", "")
        print("Bot:", bot_reply)

        if result.get("done") and "history" in result:
            print("\nStructured medical history (JSON):")
            print(result["history"].to_json())
           